# CLAUDE.md — Saati Marketing Operating System

This file orients Claude Code (and any AI agent) working in this repository.

## What this repository is

The central marketing intelligence system for **Saati**, a companion-robot / wellbeing product from Atlantic Theravada Buddhist Cultural and Meditation Society. It is designed to be modular and to grow for years across every marketing channel: Facebook, Instagram, LinkedIn, TikTok, website, landing pages, blog, email, YouTube, and future advertising.

## Folder contract

- `context/` — brand strategy, campaign briefs, and research. Read before generating any new content. Never treat as a deliverable.
- `assets/` — raw media (images, logos). Reference, don't duplicate.
- `templates/` — reusable content frameworks. Currently empty — do not populate without explicit instruction.
- `prompts/` — AI prompt files. Currently empty — do not populate without explicit instruction.
- `scripts/` — executable automation code.
- `automation/` — deployment/workflow configuration.
- `skills/` — packaged Claude Skills. Treat `.skill` files as opaque packages unless explicitly asked to unpack/edit them.
- `output/` — finished, publish-ready deliverables only. Anything placed here should be ready to ship.
- `docs/` — setup guides and operational logs.

## Working rules

- This is architecture, not content generation. Do not write new marketing copy, prompts, or skills unless explicitly asked.
- When adding new deliverables, place them under the correct `output/` subfolder using kebab-case file names.
- When adding new strategic or research documents, they belong in `context/`, not `output/`.
- Preserve the pairing of awareness-page HTML and its `research.json` — they travel together under `output/landing-pages/awareness-pages/<city>/`.
- `Launch_Invitation/` was intentionally excluded from this repository — it is a separate, actively developed sub-project (has its own `package.json`/`node_modules`) still living in the legacy `Brand/` folder. Do not fold it in without explicit instruction.
