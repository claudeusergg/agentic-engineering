# Anti-Patterns Checklist

Source: Simon Willison, "Anti-patterns: things to avoid" (Agentic Engineering Patterns).
https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/
Also: Addy Osmani, "Agentic Engineering" (February 4, 2026). https://addyosmani.com/blog/agentic-engineering/

Check every item before a PR is opened.

- [ ] **Unreviewed code sent to others.** You have read and tested all code yourself. Reviewers should not be the first reviewers.
- [ ] **Large PR.** The change is small enough to review efficiently. Several small PRs beat one large one. Split commits if needed.
- [ ] **No goal stated.** The PR says what higher-level goal the change serves and links to the issue or spec.
- [ ] **Unread PR description.** You read and corrected the agent-written description. Agents write convincing text that can be wrong.
- [ ] **No evidence.** The PR includes manual test notes, a specific implementation note, or a screenshot or video.
- [ ] **Tests skipped.** The full suite and linter were run. Tests are the main difference between agentic engineering and vibe coding (Osmani).
- [ ] **Unexplained code.** If you cannot explain a module, it does not go in (Osmani's rule).
- [ ] **Skill atrophy.** For junior developers: you understand the code well enough to debug it, not only to ship it (Osmani's warning).
