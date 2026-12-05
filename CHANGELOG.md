# Changelog

## 0.3.0 — 2026-12-05

- Added market mode: company, industry, category, and market questions now get a live research pass after archive retrieval.
- Added `sections/market.md`: source hierarchy, search patterns, filters, quick-brief and deep-dossier output shapes, and the ground-research disclaimer.
- Research is automatic on market questions, quick brief by default, deep dossier on request.
- Live facts are dated, sourced, and never attributed to Buffett; added the fourth grounding label, "The record shows."
- Added WebSearch and WebFetch to the skill's allowed tools.
- Updated guardrails, README, and the plugin description.

## 0.2.0 — 2026-12-04

- Added local memory: a context file, a dated decision journal, and a compact session brief.
- Added `wb-memory` with `init`, `brief`, `list`, `due`, `add`, and `path`.
- Session start now loads the user's context and recent decisions before answering.
- Counsel mode uses known context, avoids re-asking facts, and offers to save a decision only with explicit consent.
- Added review mode for past decisions and due reviews.
- Added privacy rules: local-only storage, mode 600 files, no secrets, no automatic writes.
- Added MIT license, NOTICE, and memory documentation.

## 0.1.0 — 2026-12-04

- Initial release: archive-grounded Buffett skill.
- 54 curated concepts, 53 stories, 58 entities.
- 2,264-question index from the annual meetings.
- `wb-search` and `wb-cite` with quote verification.
- Setup clones the archive and builds the index locally.
