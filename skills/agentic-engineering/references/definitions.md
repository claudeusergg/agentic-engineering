# Definitions

Sources are listed in `sources.md`. Quotes are paraphrased unless marked.

## Agentic engineering

- Simon Willison: "the practice of developing software with the assistance of coding agents." A coding agent can both write and execute code, and runs tools in a loop toward a goal.
  Source: https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/
- Addy Osmani: agentic engineering means AI agents do the implementation while a human owns architecture, quality, and correctness. He says the human writes a plan first, reviews every diff, and relies on tests.
  Source: https://addyosmani.com/blog/agentic-engineering/

## Vibe coding

- Coined by Andrej Karpathy in February 2025. Original meaning: prompt the model, accept the output without reading the code, and keep prompting.
- Willison's narrower use: unreviewed, prototype-quality LLM code. Use it when the code is not meant for production.
- Osmani's view: a useful tool for prototypes, personal scripts, and learning, but not for production systems.

## Why the distinction matters

- The two practices differ in one main way: whether the code is reviewed and tested before it is shared.
- The word "vibe" can signal casualness to non-engineers. Osmani argues "agentic engineering" is easier to defend in a professional setting.
- Note: these are opinions from practitioners, not settled industry definitions. Some teams use the terms differently.
