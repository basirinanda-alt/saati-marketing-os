# Changelog

All notable changes to this repository are documented here.

## [0.1.0] — 2026-07-27

### Added
- Initial repository architecture: `context/`, `assets/`, `templates/`, `prompts/`, `scripts/`, `automation/`, `skills/`, `output/`, `docs/`
- README.md, .gitignore, claude.md, LICENSE (MIT), CONTRIBUTING.md

### Migrated from legacy `Brand/` folder
- 282 files reorganized into the new structure, renamed to kebab-case conventions
- 109 city awareness-page landing pages + paired research data
- Email sequences, video scripts, social carousels/posts, ad campaign data, brochure, and campaign strategy documents

### Known gaps / decisions made during migration
- `Marketing/data/competitive_data.json` was permanently lost during migration due to a scripting error (PowerShell `Remove-Item` executed after a failed `Copy-Item`). Not recoverable. Competitor data will need to be rebuilt.
- Two near-duplicate versions of the intro email series were kept side-by-side as `intro-series-v1.html` and `intro-series-v2.html` pending manual review.
- Two versions of the Google Ads campaign CSV kept as `-v1` and `-v2` pending confirmation of which is canonical.
- `Launch_Invitation/` was intentionally excluded — it had grown into its own active software project (package.json, node_modules, supabase) separate from static brand content, and remains in the legacy `Brand/` folder for now.
- `templates/` and `prompts/` folders created empty and reserved for future work — not populated this round per scope.
- `skills/local-awareness-page.skill` moved as an opaque packaged file, not unpacked or reorganized.
