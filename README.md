# Agentic Engineering skill for Hermes

A Hermes skill that guides disciplined work with AI coding agents: write a spec,
write a failing test, let the agent make one small change, review the diff,
run the full checks, then open a small PR with evidence.

It is a practice guide. It installs no tools and needs no API keys.

## Install (one command)

Once this repo is pushed to GitHub, install it with:

```bash
hermes skills install https://github.com/<OWNER>/agentic-engineering/tree/main/skills/agentic-engineering
```

Replace `<OWNER>` with the GitHub account that hosts the repo. Then start a new
session, since the skill list loads at session start.

To install a pinned version, use the full commit SHA in place of `main`.

## What is inside

```
skills/agentic-engineering/
  SKILL.md                  main procedure (the thing that gets installed)
  agents/openai.yaml        display name for other agent tools
  references/
    definitions.md          agentic engineering vs vibe coding, with sources
    levels.md               8-level maturity model (Bassim Eledath)
    anti-patterns.md        pre-PR checklist (Simon Willison, Addy Osmani)
    sources.md              every source, its date, and known gaps
scripts/validate_skill.py   checks SKILL.md rules (stdlib only)
tests/test_validate_skill.py  20 tests, including boundary sweeps and cmath checks
```

## Develop and test

No dependencies beyond Python 3.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py skills
```

## Rules this repo follows

- `description` is 60 characters or less and ends with a period.
- Credit the human author first (`author:`). Replace the `TODO` before publishing.
- Every `references/...` path in SKILL.md must exist. The validator checks this.

## Status and known gaps

- Version 0.1.0. Not yet published to GitHub. Not yet tested by installing into a live Hermes profile.
- Sources were collected on 21 December 2026. See `skills/agentic-engineering/references/sources.md` for gaps (Reddit blocked, no LinkedIn or X).
- License: MIT is set in the SKILL.md frontmatter, but no LICENSE file exists yet. TODO: add one.

## License

MIT (see the TODO above).
