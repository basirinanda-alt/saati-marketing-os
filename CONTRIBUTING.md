# Contributing

This repository is the shared foundation for all Saati marketing work. A few ground rules keep it maintainable as it grows.

## Where things go

Before adding a file, check the folder contract in [claude.md](claude.md) or the table in [README.md](README.md). When in doubt:

- Strategy, research, briefs → `context/`
- Raw media → `assets/`
- Finished, ready-to-publish content → `output/`
- Anything else (scripts, automation configs, docs) → its matching folder

## Naming conventions

- Use `kebab-case` for all file and folder names (e.g. `robot-photo-bg-removed.png`, not `Robot Photo_BGR.png`).
- Version explicitly when needed (`-v1`, `-v2`), never with vague suffixes like `_FIXED` or `_final`.
- No spaces, no PascalCase, no auto-generated IDs in file names — rename before committing.

## Adding new content types

If a new marketing channel or content type doesn't fit an existing `output/` subfolder, create a new one following the existing naming pattern rather than dumping files at the top level.

## Commits

Follow conventional commit style: `type: description` (feat, fix, docs, chore, refactor). Keep commits scoped to one logical change.
