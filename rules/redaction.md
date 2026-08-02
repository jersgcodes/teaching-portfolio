# derive/ — sanitize raw labs content → public `growth` entries

This is the **one-way boundary** between private work evidence (here in `labs`)
and the public personal surface (`growth`). v0 is a documented manual process;
automation (a script consuming `content-core` rules) comes later.

## When to derive

Only entries with `visibility: sharable-sanitized` in their frontmatter are
eligible. `private` entries never cross this boundary.

## Redaction checklist (applies `content-core` infra-exposure + visibility rules)

Strip / generalize before anything reaches `growth`:

- ❌ Client, division, employer, colleague, stakeholder **names** → generalize
  ("a government agency", "the team", "a stakeholder").
- ❌ Internal **metrics** that are confidential → keep only what's safe, or
  convert to relative form ("cut turnaround ~80%" not "6h→20min for Agency X").
- ❌ Infra specifics: tool names, versions, ports, hostnames, paths, auth
  mechanisms, repo links → categorical only ("a VPS", "an LLM API").
- ❌ Anything under NDA / not-yet-public.
- ✅ Keep: the **skill**, the **AI-fluency angle** (define/delegate/direct/
  discern/document), the **lesson**, anonymized **outcome shape**.

## Output shape (growth entry)

A derived entry becomes a content unit on `growth` — typically a **lesson** or a
**project showcase** carrying the 3 lenses (corporate / builder / deep) and the
two teaching axes, per `content-core`'s content model. Carry `authors[]`
attribution.

## Process (v0, manual)

1. Pick a `sharable-sanitized` achievement.
2. Run the redaction checklist above; rewrite into a public-safe narrative.
3. Drop it into the `growth` repo's inbox/content with the right taxonomy tags.
4. Record the link back (so labs knows it's been published) — a future
   `derived_to:` frontmatter field can formalize this.

> Automate later: a small tool that reads `sharable-sanitized` entries, applies
> the `content-core` redaction ruleset, and emits draft `growth` content for
> review. Deferred until the manual pass proves the rules.
