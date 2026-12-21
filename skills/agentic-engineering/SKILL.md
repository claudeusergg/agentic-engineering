---
name: agentic-engineering
description: "Disciplined coding-agent work: specs, tests, and review."
version: 0.1.0
author: TODO (human author name), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Engineering, Agentic Engineering, Coding Agents, Testing, Code Review]
    related_skills: [feedback-led-agent-engineering, deliberate-engineering, test-driven-development, requesting-code-review]
---

# Agentic Engineering

This skill guides work where AI coding agents write much of the code and a human owns the architecture, the quality, and the decisions. It is a practice guide, not a tool installer. It needs no extra dependencies. Use the project's own test and lint commands.

It does not make the agent autonomous. It keeps the human in control of scope, specs, and merges.

## When to Use

- The user asks you to build a feature or fix a bug with coding agents and wants quality, not a quick prototype.
- The user asks what "agentic engineering" means, or how it differs from "vibe coding".
- You are about to hand a multi-step change to a sub-agent or background worker.
- A change is about to be proposed as a pull request and must be reviewed first.

Don't use for:
- Throwaway prototypes or one-off scripts where the user accepts unreviewed code (that is vibe coding, and the user should say so explicitly).
- Pure research questions with no code changes.

## Prerequisites

- A repository or workspace the agent can read and run tests in.
- The project's test command. Find it in the README, `package.json`, `pyproject.toml`, `Makefile`, or CI config. If none exists, say so and ask before inventing one.
- No API keys or extra packages are needed by this skill itself.

## Works With Any AI Agent

The procedure uses no tool names. Any model or agent can follow it:

- **Agents that load SKILL.md files** (Hermes and similar): load this skill and follow the Procedure.
- **Agents with a rules file** (for example `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or a system prompt): copy the Quick Reference and the Procedure into that file, and link the references folder.
- **Chat-only models with no file access**: paste the Quick Reference and Procedure into the conversation, and ask the user to run the test and lint commands and paste the output back.

Use whichever shell or test tool the project already has. Do not assume a specific product.

## How to Run

Follow the Procedure below. Load the reference files only when needed:

- `references/definitions.md`: definitions and the vibe-vs-agentic distinction, with sources.
- `references/levels.md`: the 8-level maturity model, used to pick the next practice to adopt.
- `references/anti-patterns.md`: failure modes to check for before a PR is opened.
- `references/sources.md`: where each claim comes from, and when it was checked.

## Quick Reference

- Spec first: state the goal, the scope, and what "done" means.
- Test first: write or find a test that fails for the bug or missing feature.
- Small steps: one reviewable change at a time; split large diffs into commits.
- Review every diff yourself before showing it to anyone else.
- Run the full test suite and linter after each change.
- Record the evidence: test output, manual check, or screenshot in the PR text.

## Procedure

1. **Clarify the goal.** Write a 2–5 sentence spec: the goal, the non-goals, and the acceptance criteria. Done when the user confirms it. If the request is ambiguous, ask one question, not five.
2. **Find the feedback loop.** Identify the command that proves the work (tests, type check, build, or a reproducible script). Done when you have run it once and seen it fail or pass for a known reason.
3. **Write the failing test.** Add a test that fails for the current bug or missing behavior. Done when the test fails with the expected message.
4. **Delegate one task.** Give the coding agent one well-scoped task with the spec, the file list, and the test command. Done when the agent reports a diff and the test command output.
5. **Review the diff yourself.** Read every changed line. Check that it matches the spec, adds no unrelated changes, and has no leftover debug code. Done when you can explain each changed file in one sentence.
6. **Run the full checks.** Run the whole test suite and linter, not only the new test. Done when all pass, or each failure is explained and assigned.
7. **Repeat in small steps.** Go back to step 4 for the next task. Done when the spec's acceptance criteria are all met.
8. **Prepare the PR.** Write the goal, the manual test steps, and the test output. Use the anti-patterns checklist before opening it. Done when every checklist item is answered.

## Pitfalls

- **Agents say "done" too early.** Without a test that fails first, an agent may declare success on broken code. Require the test output, not a claim.
- **Large unreviewed diffs.** Splitting work into several small reviewed changes is faster for reviewers and easier to roll back.
- **Trusting generated PR text.** Agents write convincing descriptions. Read and correct them before submitting.
- **A written plan is not a substitute for tests.** A plan can be wrong. Tests catch what the plan misses.
- **Context overload.** Give the agent only the files and rules it needs. Too much noisy context lowers quality.
- **Junior developers.** The practice rewards strong fundamentals. Do not use the agent to skip learning the code.
- **Sources are dated.** Model names, tool features, and survey numbers change. Check `references/sources.md` before quoting any figure.

## Verification

- [ ] The spec with acceptance criteria exists and was confirmed.
- [ ] A test failed before the change and passes after it (show both outputs).
- [ ] The full test suite and linter were run, and their output is shown.
- [ ] Every changed file was reviewed by a human or by you, and explained in one sentence.
- [ ] Every item in `references/anti-patterns.md` was checked.
- [ ] The PR text links to the spec and includes manual test evidence.
