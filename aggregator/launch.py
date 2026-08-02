"""Launch kit — turn a project's project-overview.yaml into a publish-ready launch.

Given a project slug, this:
  1. Loads ~/claude/<slug>/project-overview.yaml.
  2. Runs a pre-publish safety gate (visibility must be public, a public link must exist,
     required fields present). Projects default to visibility:hidden, so nothing publishes
     by accident — this only ever green-lights what the project explicitly opted in.
  3. Generates a ready-to-paste LinkedIn post draft from the metadata.
  4. Prints a launch checklist (push repo, whitelist in projects.yaml, deploy, post).

The aggregator/site/deploy steps are stubs today; the LinkedIn draft + safety gate are the
useful core and work now. Pure functions (load/check/draft) are unit-tested; the CLI is a thin
wrapper.  Usage:  python -m aggregator.launch <slug> [--out DIR]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

# teaching-portfolio/aggregator/launch.py -> parents[2] == ~/claude
CLAUDE_ROOT = Path(__file__).resolve().parents[2]
_STOPWORDS = {"the", "and", "for", "with", "library", "tooling", "tool", "app"}


def load_overview(slug: str, claude_root: Path = CLAUDE_ROOT) -> dict:
    """Read and parse ~/claude/<slug>/project-overview.yaml (raises if absent)."""
    path = claude_root / slug / "project-overview.yaml"
    if not path.exists():
        raise FileNotFoundError(f"no project-overview.yaml for '{slug}' at {path}")
    return yaml.safe_load(path.read_text())


def _public_link(overview: dict) -> str | None:
    for link in overview.get("links") or []:
        if link.get("url"):
            return link["url"]
    return None


def check_publishable(overview: dict) -> list[str]:
    """Hard blockers preventing a full public launch. Empty list == good to go."""
    issues = []
    vis = overview.get("visibility")
    if vis != "public":
        issues.append(
            f"visibility is '{vis}', not 'public' — project is not opted in to a full publish"
        )
    if not _public_link(overview):
        issues.append(
            "no link in project-overview.yaml — add a public GitHub/live URL under links:"
        )
    for field in ("title", "one_liner", "capabilities", "lessons"):
        if not overview.get(field):
            issues.append(f"missing required field for a good post: {field}")
    return issues


def _first_sentence(text: str, limit: int = 160) -> str:
    s = text.strip()
    head = s.split(". ")[0].rstrip(".")
    return head if len(head) <= limit else head[: limit - 1].rstrip() + "…"


def _hashtags(overview: dict) -> str:
    tags: list[str] = []
    for word in (overview.get("tech_category") or "").replace("/", " ").split():
        w = "".join(ch for ch in word if ch.isalnum()).lower()
        if len(w) > 3 and w not in _STOPWORDS and f"#{w}" not in tags:
            tags.append(f"#{w}")
    tags = tags[:2]
    if (overview.get("ai_role") or {}).get("role") in {"core", "helper"}:
        tags.append("#AI")
    tags.append("#buildinpublic")
    return " ".join(dict.fromkeys(tags))


def linkedin_draft(overview: dict) -> str:
    """Compose a ready-to-paste LinkedIn post from the project metadata (pure)."""
    lessons = overview.get("lessons") or []
    caps = overview.get("capabilities") or []
    hook = (
        _first_sentence(lessons[0]) if lessons else _first_sentence(overview.get("one_liner", ""))
    )

    lines = [hook, "", f"{overview['title']} — {overview.get('one_liner', '').strip()}"]
    if caps:
        lines += ["", "What it does:"]
        lines += [f"• {_first_sentence(c, 120)}" for c in caps[:3]]
    if len(lessons) > 1:
        lines += ["", _first_sentence(lessons[1])]
    url = _public_link(overview)
    if url:
        lines += ["", f"🔗 {url}"]
    lines += ["", _hashtags(overview)]
    return "\n".join(lines)


def launch_checklist(slug: str, overview: dict) -> str:
    url = _public_link(overview) or "<add a public URL to project-overview.yaml>"
    steps = [
        "secrets scan clean (run /secrets-scan)",
        f"public repo pushed: {url}",
        "flip project-overview.yaml status -> live",
        f"add '{slug}' to teaching-portfolio/projects.yaml (tier 1 or 2)",
        "regenerate aggregator + deploy growth site   (once the growth site exists)",
        "post the LinkedIn draft above",
    ]
    body = "\n".join(f"  [ ] {s}" for s in steps)
    return f"LAUNCH CHECKLIST — {slug}\n{body}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate a launch kit for a project.")
    ap.add_argument("slug", help="project slug (a ~/claude/<slug>/ directory)")
    ap.add_argument("--out", help="write the LinkedIn draft to this directory", default=None)
    args = ap.parse_args(argv)

    try:
        overview = load_overview(args.slug)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    issues = check_publishable(overview)
    if issues:
        print("NOT ready to publish:")
        for i in issues:
            print(f"  - {i}")
        print()

    draft = linkedin_draft(overview)
    print("----- LinkedIn draft -----")
    print(draft)
    print("--------------------------\n")
    print(launch_checklist(args.slug, overview))

    if args.out:
        out_dir = Path(args.out)
        out_dir.mkdir(parents=True, exist_ok=True)
        dest = out_dir / f"{args.slug}.linkedin.md"
        dest.write_text(draft + "\n")
        print(f"\nsaved draft -> {dest}")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
