# Agentic Engineering skill

A skill that guides disciplined work with AI coding agents, for any model or
tool: write a spec, write a failing test, let the agent make one small change,
review the diff, run the full checks, then open a small PR with evidence.

It works with any AI model or agent. It is a practice guide: it installs no tools
and needs no API keys.

## Install

### Option 1: Hermes Agent (one command)

Once this repo is on GitHub:

```bash
hermes skills install https://github.com/<OWNER>/agentic-engineering/tree/main/skills/agentic-engineering
```

Start a new session afterwards, because the skill list loads at session start.

### Option 2: Any agent that reads a rules file

Copy `skills/agentic-engineering/SKILL.md`'s **Quick Reference** and **Procedure**
sections into your project's rules file, for example:

| Tool | Rules file |
|---|---|
| Claude Code | `CLAUDE.md` |
| Codex, Gemini CLI, Copilot, and others that read repo instructions | `AGENTS.md` |
| Cursor | `.cursorrules` or `.cursor/rules/` |
| Other | the system prompt or project instructions field |

Also copy the `references/` folder next to the rules file, or link to it.

### Option 3: Chat only (no file access)

Paste the Quick Reference and Procedure at the start of the conversation. Ask the
model to stop after each step and wait for you to run the tests and paste the output.

## What is inside

```
skills/agentic-engineering/
  SKILL.md                  main procedure
  agents/openai.yaml        display name for agent tools that read this file
  references/
    definitions.md          agentic engineering vs vibe coding, with sources
    levels.md               8-level maturity model (Bassim Eledath)
    anti-patterns.md        pre-PR checklist (Simon Willison, Addy Osmani)
    sources.md              every source, its date, and known gaps
scripts/validate_skill.py   checks SKILL.md rules (stdlib only)
tests/test_validate_skill.py  unit tests, including boundary sweeps and cmath checks
```

## Develop and test

No dependencies beyond Python 3.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_skill.py skills
```

## Rules this repo follows

- `description` is 60 characters or less and ends with a period.
- The procedure names no specific product, so it stays model-neutral. A test enforces this.
- Credit the human author first (`author:`). Replace the `TODO` before publishing.
- Every `references/...` path in SKILL.md must exist. The validator checks this.

## Status and known gaps

- Version 0.1.0. Not yet published to GitHub. Not yet tested in a live install.
- Sources were collected on 21 December 2026. See `skills/agentic-engineering/references/sources.md` for gaps.
- No LICENSE file yet. TODO: add one (MIT is declared in the SKILL.md frontmatter).
