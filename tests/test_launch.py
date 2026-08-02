"""Tests for the launch kit (pure functions: load / check / draft / checklist)."""

from __future__ import annotations

import pytest
import yaml

from aggregator import launch

_GOOD = {
    "title": "honest-backtest",
    "one_liner": "A toolkit that separates real trading edge from overfit.",
    "visibility": "public",
    "tech_category": "quant library / developer tooling",
    "ai_role": {"role": "helper", "description": "x", "agentic": "partial"},
    "capabilities": [
        "Deflated Sharpe Ratio corrects for how many strategies were tried.",
        "Walk-forward validation scores on unseen data.",
        "Purged cross-validation prevents label leakage.",
    ],
    "lessons": [
        "Across 30+ strategies, durable alpha was absent — knowing that honestly beats betting on a fake winner.",
        "Selection bias is the dominant way backtests lie.",
    ],
    "links": [
        {
            "label": "GitHub",
            "url": "https://github.com/jersgcodes/honest-backtest",
            "public_only": True,
        }
    ],
}


def test_check_publishable_passes_for_good_overview():
    assert launch.check_publishable(_GOOD) == []


def test_check_flags_non_public_visibility():
    bad = {**_GOOD, "visibility": "hidden"}
    issues = launch.check_publishable(bad)
    assert any("visibility" in i for i in issues)


def test_check_flags_missing_link():
    bad = {**_GOOD, "links": []}
    issues = launch.check_publishable(bad)
    assert any("link" in i for i in issues)


def test_linkedin_draft_contains_hook_caps_and_link():
    draft = launch.linkedin_draft(_GOOD)
    assert "durable alpha was absent" in draft  # lesson as hook
    assert "honest-backtest" in draft
    assert "What it does:" in draft
    assert "• Deflated Sharpe Ratio" in draft
    assert "https://github.com/jersgcodes/honest-backtest" in draft
    assert "#buildinpublic" in draft
    assert "#AI" in draft  # ai_role helper -> #AI


def test_linkedin_draft_without_links_omits_url_line():
    draft = launch.linkedin_draft({**_GOOD, "links": []})
    assert "🔗" not in draft


def test_checklist_mentions_whitelist_and_secrets():
    cl = launch.launch_checklist("honest-backtest", _GOOD)
    assert "projects.yaml" in cl
    assert "secrets scan" in cl


def test_load_overview_reads_real_file(tmp_path):
    proj = tmp_path / "demo"
    proj.mkdir()
    (proj / "project-overview.yaml").write_text(yaml.safe_dump(_GOOD))
    loaded = launch.load_overview("demo", claude_root=tmp_path)
    assert loaded["title"] == "honest-backtest"


def test_load_overview_missing_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        launch.load_overview("nope", claude_root=tmp_path)
