# Simba Documentation Agent Rules

This file is the canonical agent entry point for `1749-io/simba-mmm`.

- Follow `CONTRIBUTING.md` for documentation structure, style, and pull request conventions.
- Use American English for all documentation, navigation, UI labels, and image descriptions. Do not use em dashes.
- Verify UI labels, limits, and product behavior against the live application or current release before publishing changes. Do not generate synthetic HTML UI mockups when real product screenshots are available.
- Fix the wrong or outdated sentence rather than appending a new paragraph per pull request.
- Document current behavior only. Avoid change narration ("now", "new", "no longer", "recently updated") in evergreen pages.
- State each commercial limit, quota, price, or module count on one canonical page (such as `docs/pricing/README.md` or `docs/platform-guide/data-auditor.md`) and link to that page from elsewhere instead of repeating numbers.
- When fixing a retired claim, wrong count, stale UI label, or factual error reported by review or users, add a matching guard pattern to `scripts/check_docs.py` in the same pull request so it cannot return.
- Keep paragraphs short and scannable, keep commits scoped, stage files by name, and run `python scripts/check_docs.py` before opening a pull request.
