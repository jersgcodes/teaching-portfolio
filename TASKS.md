# Teaching Portfolio — Task Backlog

A two-surface content engine: `growth` (personal/public) + `labs` (work/private team). Shared infra in `content-core` (this repo).

See `CLAUDE.md` for locked architecture and `docs/adr/` for the WHY behind major decisions.

---

## Phase 0 — Foundation

### Task 1 — Lock architecture via /feature-design
- Status: DONE
- Description: Architecture locked. CLAUDE.md updated with locked decisions; 5 ADRs in docs/adr/.
- Done: 2026-05-07

### Task 2 — Repo restructure prep
- Status: DONE (2026-05-07)
- Description: Migration plan for renaming `teaching-portfolio/` -> `content-core/` and creating sibling `growth/` and `labs/` repos.
- Files: `docs/restructure-plan.md`

### Task 2b — Launch kit (publish-pipeline Phase 3)
- Status: DONE (2026-06-11)
- Description: `aggregator/launch.py` (`python -m aggregator.launch <slug>`) — pre-publish safety gate (visibility must be public + a public link; default-hidden = no accidental publish) + ready-to-paste LinkedIn post draft from `project-overview.yaml` + launch checklist. 8 tests in `tests/test_launch.py`. First consumer: `honest-backtest`.
- Deferred: aggregator regen + growth-site deploy (aggregator still a v0.1.0 stub; `growth` repo/site not built); LinkedIn auto-posting (OAuth — draft-gen first).

### Task 3 — Schema design (content-core/schema/v1/)
- Status: DONE (2026-05-07)
- Description: JSON Schema for project, lesson, concept, pattern with attribution and lens fields.
- Files: `schema/v1/{project,lesson,concept,pattern}.json`
- Examples: TODO — add a real example per type for the validators to run against

### Task 4 — Taxonomy definitions
- Status: DONE (2026-05-07)
- Description: 5-stage workflow stages, outcome categories, and lenses as data files.
- Files: `taxonomy/{workflow-5stage,outcomes,lenses}.json`

### Task 5 — projects.yaml
- Status: DONE (2026-05-07)
- Description: 6 Tier-1 projects + 8 Tier-2 mention-only entries; Tier-3 omitted.
- Files: `projects.yaml`
- Note: human review needed on lessons / one-liners / ai_role descriptions before publishing

### Task 6 — AGENTS.md
- Status: DONE (2026-05-07)
- Description: Contribution guide for AI agents and humans.
- Files: `AGENTS.md`

---

## Phase 1 — Aggregator + validators

### Task 6.5 — Spike: aggregator extraction viability
- Status: DONE (2026-05-07)
- Description: Read CLAUDE.md / README.md across 3 Tier-1 projects to assess auto-extraction quality. Found `LEARNINGS.md` and `docs/adr/` are NOT reliably available; CLAUDE.md heading structure varies project-to-project. Decision: aggregator merges `projects.yaml` (canonical) with light auto-decoration only — no LLM extraction in v1.
- Files: `docs/spikes/aggregator-extraction.md`

### Task 6.6 — Python project scaffold
- Status: DONE (2026-05-07)
- Description: `pyproject.toml` (deps, dev deps, ruff/mypy/pytest config). `.pre-commit-config.yaml` from workspace template. `.gitignore` extended for Python tooling. `aggregator/` and `tests/` package skeletons.
- Files: `pyproject.toml`, `.pre-commit-config.yaml`, `.gitignore`, `aggregator/__init__.py`, `tests/__init__.py`

### Task 6.7 — Workspace standardisation (project-overview.yaml)
- Status: DONE (2026-05-07)
- Description: Decided to standardise project metadata at workspace level rather than work around inconsistency in the aggregator. Each project under ~/claude/ owns its own project-overview.yaml. Lens content stays portfolio-side. See ADR 0006.
- Files (workspace): `~/claude/scripts/templates/project-status-schema.json`, `~/claude/scripts/migrate-project-overview.py`, `~/claude/scripts/check-status-freshness.py`, `~/claude/CLAUDE.md` (appended)
- Files (this repo): `docs/adr/0006-workspace-standardised-project-status.md`, slimmed `projects.yaml`, updated `CLAUDE.md` and `AGENTS.md`

### Task 6.8 — Run migration across Tier-1 projects
- Status: DONE (2026-05-07)
- Description: All 6 Tier-1 projects migrated and filled with hand-curated content (no TODO markers remaining): erp-mapper, smebot, sg-sme-profiler, miles-optimizer, news-digest, playo. Each yaml is uncommitted in its respective project repo, awaiting human review and reviewer attribution.
- Files: `~/claude/<slug>/project-overview.yaml` for each Tier-1 slug

### Task 6.9 — Run migration across Tier-2 projects
- Status: PENDING
- Priority: Medium
- Description: For Tier-2 (mention-only) projects, generate stubs and fill the minimum set: title, one_liner, audience, ai_role, lessons. Capabilities/workflow_stages/outcomes can be lighter since lens content isn't authored for Tier-2.
- Slugs: claude-orchestrator, compare-agent, event-radar, sme-radar, sg-sme-maturity, sme-outreach, shared, policy-lens
- Done when: each Tier-2 project has a minimum-fields project-overview.yaml

### Task 6.10 — Cross-project pattern: pipeline vs agent
- Status: DONE (2026-05-07)
- Description: Pattern page written with decision rubric + three side-by-side worked examples (erp-mapper as pipeline-correct, policy-lens as agent-correct, news-digest as either-but-pipeline-chosen-for-cost). Includes common pitfalls and a decision worksheet.
- Files: `content/patterns/pipeline-vs-agent.md`

### Task 6.11 — Cross-project pattern: harness over prompt engineering
- Status: DONE (2026-05-07)
- Description: Pattern page that inverts the "prompt engineering" framing. The harness (output contract, validator, retry policy, fallback, observability, cost guard) carries the load; the prompt does as little as possible. Side-by-side example: same problem solved with pure prompt vs harness-wrapped, showing what fails and why. Three workspace examples: erp-mapper, sg-sme-profiler, smebot.
- Files: `content/patterns/harness-over-prompt-engineering.md`

### Task 6.12 — Cross-project pattern: LLM router with provider fallback
- Status: DONE (2026-05-07)
- Description: Pattern page on the multi-provider router (Gemini -> Claude -> Groq) that 4+ workspace projects depend on. Side-by-side single-provider vs router showing what breaks. Reference implementation lives in `shared/`. Examples: news-digest, compare-agent, event-radar.
- Files: `content/patterns/llm-router-with-fallback.md`

### Task 6.13 — Pattern: privacy-first design
- Status: DONE (2026-05-07)
- Description: Pattern page on architectural privacy (vs marketing privacy). Three honest postures for AI on sensitive data (none, derived features only, local models only). Examples from miles-optimizer (disciplined), spending-monitor (pre-LLM), investment-analyst (two-layer boundary).
- Files: `content/patterns/privacy-first-design.md`

### Task 6.14 — Pattern: idempotent processing with checkpointing
- Status: DONE (2026-05-07)
- Description: Pattern page on cost-bounded re-runs. Side-by-side: naive pipeline vs idempotent + checkpointed on erp-mapper's 7-step subset. Examples: erp-mapper (canonical), news-digest (multi-cadence), miles-optimizer (incremental).
- Files: `content/patterns/idempotent-checkpoint-processing.md`

### Task 6.15 — Harness pattern: prompt-vs-harness slider
- Status: DONE (2026-05-07)
- Description: Added section to existing harness pattern that names the trade-off explicitly: prompt importance scales inversely with both harness strength AND model strength. 2x2 matrix. Affirms the user's "prompt iteration via harness" stance is correct AND addresses constrained environments where harness isn't available.
- Files: `content/patterns/harness-over-prompt-engineering.md` (extended)

### Task 6.16 — Tier-2 migrations
- Status: DONE (2026-05-07)
- Description: All 8 Tier-2 projects have project-overview.yaml filled. Each: minimum required schema fields, 4-6 capabilities, 3-4 lessons. All set to `visibility: mentioned`. Each yaml is uncommitted in its respective project repo.
- Projects done: compare-agent, policy-lens, claude-orchestrator, event-radar, sme-radar, sg-sme-maturity, sme-outreach, shared

### Task 7 — Aggregator MVP
- Status: PENDING
- Priority: High
- Description: Python module: reads `projects.yaml` (registry — slug + tier + overrides) and walks each listed project's `~/claude/<slug>/project-overview.yaml` for canonical facts. Validates against schema. Applies override rules (visibility may only ratchet down). For Tier-1 projects, additionally reads `content/projects/<slug>/lenses/*.md`. Outputs `data/projects.json`. No heuristics, no LLM, no special cases.
- Files: `aggregator/scan.py`, `merge.py`, `output.py`, tests
- Skill: `/tdd` (pure function, filesystem in -> JSON out)
- Done when: produces valid JSON for all registry projects; tests cover override-rule violations and missing-yaml errors

### Task 8 — Validators
- Status: PENDING
- Priority: High
- Description: Schema check (against JSON Schema), dedupe (no clone of existing lesson), link check (no fabricated URLs), attribution-required, infra-exposure check (mentioned-tier projects don't leak tool names).
- Files: `content-core/validators/{schema,dedupe,links,attribution,exposure}.py`, tests
- Skill: `/tdd`
- Done when: each validator catches its target issue with a test

### Task 8.5 — Hand-write lens content for Tier-1 projects
- Status: PENDING
- Priority: High
- Description: For each of the 6 Tier-1 projects, hand-write the corporate / builder / deep lens content in projects.yaml `lenses:` field (or as separate markdown files referenced from yaml). ~30 min per project. Aggregator merges yaml + auto-decoration; lenses are the only fields the LLM can't draft well.
- Files: `projects.yaml` (lenses field), or `content/projects/<slug>/lenses/{corporate,builder,deep}.md` per project
- Done when: all 6 Tier-1 projects have all three lenses populated

### Task 9 — Spike: PDF export approach
- Status: PENDING
- Priority: Medium
- Description: Pick PDF export approach (Puppeteer, weasyprint, Marp, others). Spike before committing.
- Files: `docs/spikes/pdf-export.md` (write-up)
- Skill: `/spike`
- Done when: chosen approach with rationale

### Task 10 — Spike: moodboard summariser shape
- Status: PENDING
- Priority: Medium
- Description: Given a `labs/inbox/<file>.md`, what does the summariser actually produce? Try Claude API on real-ish input. Produce a sample Excalidraw + agenda + decisions-needed file. Refine output shape before TDD'ing the tool.
- Files: `docs/spikes/moodboard-prep.md`
- Skill: `/spike`
- Done when: sample output exists and reads well in a meeting context

---

## Phase 2 — Sites scaffold

### Task 11 — growth site scaffold
- Status: PENDING
- Priority: High
- Description: Next.js (static export). App router. Submodule pointer to content-core. Layout, navigation, project page template, lesson page template, ai-fluency page template, about page template.
- Files: `growth/` repo
- Skill: direct + `/style-check`
- Done when: builds locally; one Tier-1 project page renders

### Task 12 — labs site scaffold
- Status: PENDING
- Priority: High
- Description: Next.js (static export). Same scaffold as growth. Adds meeting page template (`/meetings/<date>`), inbox view, export button (PDF).
- Files: `labs/` repo
- Skill: direct + `/style-check`
- Done when: builds locally; placeholder labs landing renders

### Task 13 — Shared components in content-core
- Status: PENDING
- Priority: High
- Description: Lens toggle, 5-stage workflow badge, outcome tag, attribution display, Excalidraw embed, mood-board renderer, last-updated date pulled from git.
- Files: `content-core/components/`
- Skill: direct + `/style-check`
- Done when: each component renders in both sites

### Task 14 — Cloudflare Pages deployment
- Status: PENDING
- Priority: Medium
- Description: Two Cloudflare Pages projects (growth + labs). Custom domains. Cloudflare Web Analytics on growth.
- Files: deployment notes in `docs/deployment.md`
- Done when: both sites live at their domains

### Task 15 — Cloudflare Access on labs
- Status: PENDING
- Priority: Medium
- Description: Cloudflare Access app gating `labs.jersgcodes.com`. M365 SSO if available; else email-OTP. Allowlist team members.
- Files: deployment notes
- Done when: unauthenticated requests to labs hit the Access challenge; team members log in successfully

---

## Phase 3 — MVP content

### Task 16 — Tier-1 project pages (growth)
- Status: PENDING
- Priority: High
- Description: Aggregator produces all 6 Tier-1 project pages on growth. Hand-fill any missing fields in projects.yaml.
- Files: `projects.yaml`, generated pages
- Done when: erp-mapper, smebot, sg-sme-profiler, miles-optimizer, news-digest, playo all have pages with all three lenses populated

### Task 17 — /ai-fluency page (growth)
- Status: PENDING
- Priority: High
- Description: Aggregated page explaining the 5-stage workflow + outcome categories with examples drawn from the Tier-1 projects.
- Files: `growth/content/ai-fluency.md`, generated page
- Done when: page reads cleanly, links to relevant project examples

### Task 18 — /use-cases page (growth)
- Status: PENDING
- Priority: Medium
- Description: Sorted by outcome category. Corporate-lens entry point.
- Files: generated page from outcome-tagged content
- Done when: each outcome category has at least one project example

### Task 19 — About page (growth)
- Status: PENDING
- Priority: Medium
- Description: Brief, honest, links to projects. Avoids overclaiming.
- Files: `growth/content/about.md`
- Done when: page is published

### Task 20 — Tier-2 mention cards (growth)
- Status: PENDING
- Priority: Low
- Description: Mention-only entries for the 8 Tier-2 projects. No infra, no architecture; just title + use case + lessons.
- Files: projects.yaml updates, aggregator coverage
- Done when: mention cards render on the projects index

---

## Phase 4 — Mood-board + export

### Task 21 — moodboard-prep tool
- Status: PENDING
- Priority: High
- Description: CLI in `content-core/tools/moodboard-prep/`. Reads inbox markdown, calls Claude API, produces Excalidraw + agenda + decisions-needed in a meeting folder.
- Files: `content-core/tools/moodboard-prep/{pull.py,summarise.py,render.py}`, tests, README
- Skill: `/spike` (Task 10) -> `/tdd`
- Done when: produces a usable meeting kit from a real inbox file

### Task 22 — Meeting template + first labs meeting
- Status: PENDING
- Priority: Medium
- Description: Set up the `labs/meetings/<date>/` convention. Run the moodboard-prep tool ahead of one real meeting to validate the workflow.
- Files: `labs/meetings/<date>/`
- Done when: one real meeting used the artifact

### Task 23 — PDF greenlight export
- Status: PENDING
- Priority: Medium
- Description: From any labs page, produce a PDF deck suitable for boss greenlight. Approach picked in Task 9 spike.
- Files: `content-core/tools/pdf-export/`, `labs/` integration
- Skill: `/spike` -> direct
- Done when: a labs page exports to a presentation-quality PDF

---

## Phase 5 — Cross-cutting patterns

### Task 24 — Pattern: LLM router with provider fallback
- Status: PENDING
- Priority: Low
- Description: Lifted from compare-agent + news-digest + others. Cross-project pattern page on growth.
- Files: `growth/content/patterns/llm-router-fallback.md`
- Done when: pattern page links to the projects that use it

### Task 25 — Pattern: privacy-first design
- Status: PENDING
- Priority: Low
- Description: Lifted from spending-monitor, miles-optimizer, investment-analyst. Even though those projects are Tier-3, the pattern is publishable.
- Files: `growth/content/patterns/privacy-first.md`
- Done when: pattern page exists

---

## Phase 6 — Personal skill-building (closing Mode 1 gaps)

Six progressive projects that close the gaps between "vibe coder who ships prototypes" and "AI practitioner who can take systems to public-business-grade use." Each project produces a learning artifact that doubles as portfolio content (one LinkedIn post / one long-form / one pattern).

Full roadmap: `docs/learning-roadmap.md`

### Task 26 — Project 1: Harden sg-sme-profiler for team-use bar
- Status: PENDING
- Priority: High
- Description: Take sg-sme-profiler from "works on my machine" to "safe for a small team I trust." Add rate limiting, structured logging, env-var secrets, basic monitoring page, /health endpoint, backup/rollback plan.
- Skill gap: Production-readiness checklist, secrets, basic ops
- Output: feature branch + before/after writeup ("Hardening a vibe-coded app for team use")
- Estimated effort: 1 weekend

### Task 27 — Project 2: Security audit on own project
- Status: PENDING
- Priority: High
- Description: Pick erp-mapper or sme-outreach. Run bandit + pip-audit. Document data flow. Try to break it (bad inputs, prompt injection, very large inputs). Map findings against OWASP Top 10. Write up a "self-audit report."
- Skill gap: Threat modelling, security posture
- Output: security report doc + applied fixes
- Estimated effort: 1 weekend

### Task 28 — Project 3: Multi-user SME tracker (concurrency basics)
- Status: PENDING
- Priority: Medium
- Description: Build a small tool where 3+ officers can add / edit / comment on the same SME records simultaneously. Use PostgreSQL or SQLite-WAL. Handle conflicting edits, optimistic/pessimistic locking. Real-time updates via WebSockets or polling. Test with 3 browser tabs racing.
- Skill gap: Concurrency, state management, database locks
- Output: working multi-user tool + "concurrency bugs I didn't see coming" writeup
- Estimated effort: 2 weekends

### Task 29 — Project 4: Self-hosted service with monitoring
- Status: PENDING
- Priority: Medium
- Description: Deploy one project to a VPS with proper ops: logs aggregated, metrics (Prometheus + Grafana or simpler), alerts on error rate / downtime / cost spike, runbook.md for incident response.
- Skill gap: Operations, observability, alerting
- Output: production-monitored service + ops writeup
- Estimated effort: 2 weekends

### Task 30 — Project 5: Performance optimization of erp-mapper
- Status: PENDING
- Priority: Medium
- Description: Profile erp-mapper end-to-end (cProfile or py-spy). Identify hot paths. Make it meaningfully faster — cache identical inputs, parallelize independent steps, downsize models where adequate, optimize queries. Document before/after benchmarks.
- Skill gap: Profiling, performance, database internals
- Output: benchmark report + "performance budgets for AI pipelines" pattern
- Estimated effort: 2 weekends

### Task 31 — Project 6 (capstone): Full public deployment
- Status: PENDING
- Priority: Low
- Description: Pick one project (public-data-only — sme-outreach lite). Take it all the way: HTTPS / custom domain, CI deployment, backups, status page, user-facing docs, privacy policy + terms, cost monitoring, incident playbook. Handle real users reporting real bugs.
- Skill gap: End-to-end production deployment, support, real-user cycle
- Output: live tool + "what it took to make this public" — strongest portfolio piece
- Estimated effort: Multi-week, ongoing

---

## Phase 7 — Talk-prep deliverables

> **Status update 2026-05-19:** kitchen-assistant project has been DECOUPLED from the talk demo. Kitchen-assistant is now a personal build with no talk deadline (see `~/claude/kitchen-assistant/`). The talk demo question is now OPEN — what to demo in the June 2026 talk needs a separate decision.
>
> **Talk fundamentals still locked:** Date: June 2026. Working title (revisable): *"From chat to build: what 2 days in my kitchen taught me about AI fluency"* — title may shift since kitchen-assistant won't be the demo. Topic + 95-word abstract drafted in chat (see session capture). Topic submission due to organiser next week.
>
> **Open: the talk demo.** Original plan was kitchen-assistant Module A + voice flow. Now decoupled. Need to decide between: (a) different fun-but-substantive build, (b) pivot to a more analytical / non-demo format, (c) use kitchen-assistant later if its timeline catches up. Surface this in next session.

### Task 32 — Cold-vs-context prompt comparison demo
- Status: PENDING (deferred — not needed for talk)
- Priority: Low — talk's chat-failure opening absorbs the teaching purpose
- Description: Originally scoped as standalone demo for the talk. The June talk now opens with a screen-record of Claude chat actually failing across the 2-day kitchen experiment, which captures the "harness is the leverage" lesson more authentically. This task remains valuable as a standalone LinkedIn / pattern-doc content piece — capturing it cleanly for future content.
- Output: `docs/demos/cold-vs-context-comparison.md` + slide-ready summary
- Estimated effort: 1 evening (deferred until post-talk)

### Task 33 — Pattern: compose-surfaces (when to build vs use chat / Project / vendor)
- Status: PENDING
- Priority: Medium-High (talk-supporting + standalone publishable)
- Description: Pattern doc sharpening the build-vs-buy framing for the AI-fluency era. Original scope was build-vs-buy for SMEs (vendor decision). Revised scope adds the AI-surface choice: when does a coded build genuinely earn its keep vs using Claude chat / a Project / a Custom GPT / a vendor product? Includes the decision matrix, the "compose surfaces; build the slice no one else builds" frame from the kitchen-assistant architecture, the differentiator table (chat / Project / Excel / build), and worked examples (kitchen-assistant + 2-3 officer work parallels).
- Output: `content/patterns/compose-surfaces-and-build-the-slice.md`
- Estimated effort: 1 weekend

### Task 34 — Talk artifact: the "5 questions before you build an agent" handout
- Status: PENDING
- Priority: Medium
- Description: One-page handout SMEs can self-screen with before commissioning / building an AI agent. The 5 questions from the talk-prep conversation: (1) What ONE task am I trying to remove? (2) What does it cost today? (3) Could a generic AI tool do this? (4) What's the failure cost? (5) Who maintains it in 3 months?
- Output: `content/handouts/5-questions-before-ai-agent.md` (plus formatted PDF for talk leave-behind)
- Estimated effort: 1 evening

### Task 35 — Kitchen-assistant placeholder bootstrap
- Status: DONE 2026-05-19
- Description: Bootstrapped `~/claude/kitchen-assistant/` with README, CLAUDE.md, VISION.md, TASKS.md, USER_ACTIONS.md, project-overview.yaml, .gitignore, docs/discussions-2026-05.md. Architecture LOCKED at Pipecat unified voice agent + Claude tool use + Module A synthesis + SQLite + FastAPI backend, cheap-MVP defaults. Build NOT started — coming back to it later.
- Output: `~/claude/kitchen-assistant/` placeholder complete

### Task 36 — Kitchen-assistant build (decoupled from talk)
- Status: DEFERRED (no talk timeline; coming back to it later)
- Description: Kitchen-assistant has its own task backlog at `~/claude/kitchen-assistant/TASKS.md`. Phase 1 = Module A synthesis pipeline + Pipecat voice agent + SQLite state + FastAPI backend + deploy. Approximately 2-3 weekends when started. NO LONGER gates the June talk — the build proceeds on personal-use timeline.
- Tracked at: `~/claude/kitchen-assistant/TASKS.md`

### Task 37 — Talk demo: kitchen-assistant (RECOUPLED 2026-05-20)
- Status: LOCKED 2026-05-20 — kitchen-assistant is the talk demo
- **Framing:** "Building in weekends" — the BUILD VELOCITY is the demo. Show how fast one person can ship capable personal AI. Subtle advocacy: audience pushes for similar in their org.
- **Approach:** Build as far as possible in time available (~3-4 weekends). Stock-take ~1-2 weeks before talk to frame "what's built vs what's roadmap."
- **Title:** *Building in weekends: what one person can ship for personal AI*
- **Topic:** AI for personal use — what's possible in weekends
- **Abstract (~95 words):** *"Over a few weekends I'm building a hands-free voice cooking assistant — a personal AI tool that walks me through cooking, remembers state across sessions, and synthesises elevated recipes from public sources. The interesting part isn't the tool. It's how fast one person can now ship something this capable. This sharing walks through what's built, what's coming, and what it shows about where AI is for personal use today. Mostly demos, some stories, no code lectures. You'll leave with a clearer sense of what your team could ship with the same approach."*
- **Demo at the talk:** Show working modules (Module A R&D synthesis at minimum; voice + state if built) + roadmap for the rest. Stock-take closer to talk decides the split.
- **Project location:** `~/claude/kitchen-assistant/` (skeleton already bootstrapped 2026-05-19)
- **My 5 Mums** remains decoupled (personal-use future build; not the talk demo). Placeholder at `~/claude/my-5-mums/` preserved.

### Task 37-historical — Earlier design work (preserved as reference)
- **My 5 Mums design (LOCKED but DEFERRED, personal-use only):** 3-stage workflow (Project for Think+Draft + Multi-format Publish; custom build for parallel-mums critique). 5 mum personas (Practical / Worrier / Status / Ambitious / Realist). Multi-profile system. ~14-19h build when revisited. Full design archive at `~/claude/my-5-mums/docs/discussions-2026-05.md`. Decoupled from talk because Stage B can't accept work content (personal API governance).
- **kitchen-assistant design (LOCKED but DEFERRED):** Pipecat unified voice agent + Claude tool use + Module A R&D synthesis. Hands-free is north star. ~25-32h build when revisited. Full design archive at `~/claude/kitchen-assistant/docs/discussions-2026-05.md`. Decoupled from talk after long architecture exploration; reframed as personal future build.

### Task 38 — Talk recording + slide deck + handout polish
- Status: PENDING (week before talk)
- Priority: High (the talk itself)
- Description: Record demo content (per Task 37 outcome) + build 15-min slide deck around the talk arc + polish R&D-moves handout (Task 38b). Rehearse.
- Output: `~/claude/teaching-portfolio/content/talks/2026-06-ai-fluency/` containing slides, recording, handout, speaker notes
- Estimated effort: 1 weekend

### Task 38b — Handout: "5 R&D moves to try at work this month"
- Status: PENDING
- Priority: Medium (talk leave-behind)
- Description: One-page handout listing 5 officer-applicable R&D-pattern moves (policy framing R&D, programme design R&D, stakeholder objection R&D, comms framing R&D, brief structure R&D). Each move: input shape, output shape, suggested first try. Companion to or replacement for Task 34's 5-questions handout — discuss with organiser which fits better as the leave-behind.
- Output: `content/handouts/5-rd-moves-to-try.md` + PDF
- Estimated effort: 1 evening

### Task 39 — Motion brief: growth.jersgcodes.com explainer
- Status: PENDING (brief complete; production not started)
- Priority: Low (post-v1 launch)
- Description: Motion brief drafted at `docs/motion/growth-explainer.md`. Covers 4 surfaces (landing hero loop, 60-75s full explainer, 2 social shorts), master-then-derive strategy, toolchain (Figma + Framer Motion hero in-repo; Descript for linear explainer), draft script + storyboard, budget (~$60/mo tooling, ~18h work), performance/accessibility/brand checklist, and open questions. Next step: sharpen script + storyboard the ch3_concept beat first.
- Output: `docs/motion/growth-explainer.md` (brief done); production outputs in `content/motion/`
- Done when: landing-hero Framer Motion loop ships in `components/HeroLoop.tsx` and passes perf/a11y checklist

### Task 40 — Pattern (future-public): "Don't sell the wire" — MCP commercialisation
- Status: PENDING (personal draft done; public version not started)
- Priority: Low (only if/when commercialisation thinking becomes shareable)
- Description: Personal strategic notes captured at `docs/strategy/dont-sell-the-wire.md` (visibility: hidden). The core insight — MCP servers are plumbing, plumbing has weak unit economics as a standalone product, sell the corpora/pipeline at the endpoint instead — is publishable as a generic teaching pattern *if* stripped of personal commercialisation framing and the kitchen-assistant worked example reshaped third-person. Decision deferred: keep private for now; revisit if (a) the insight ages well and (b) personal commercialisation framing has resolved enough to share.
- Output: (future) `content/patterns/mcp-commercialisation-trap.md` — generic pattern with anonymised or alternative worked examples
- Done when: public-safe version exists OR decision made to keep permanently private

---

## Cross-cutting deferred (post-v1)

- Build-time AI generation (Pattern X2)
- Runtime AI explainer (Pattern X3)
- External contribution paths beyond team PRs (Discord, public form, GPT Action)
- Asset-handoff pipeline for corporate
- MCP server
- Side-by-side model comparison pages (Pattern delta)
- Search (Pagefind), RSS, comments, newsletter
- Multi-language

---

## Skill routing summary

| Step | Skill |
|---|---|
| Schema design | direct |
| Aggregator | `/tdd` |
| Validators | `/tdd` |
| moodboard-prep | `/spike` -> `/tdd` |
| PDF export | `/spike` -> direct |
| Site chrome | direct + `/style-check` |
| Components | direct + `/style-check` |
| Repo restructure | direct (manual file ops) |
