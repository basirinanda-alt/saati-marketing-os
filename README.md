# Saati Marketing Operating System

The central intelligence system powering all marketing assets for **Saati**, the companion robot / wellbeing product from Atlantic Theravada Buddhist Cultural and Meditation Society.

This repository is not a single campaign or a one-off content drop. It is the modular, reusable foundation that drives marketing across every current and future channel:

- Facebook
- Instagram
- LinkedIn
- TikTok
- Website
- Landing pages
- Blog
- Email
- YouTube
- Future advertising platforms

## Repository Structure

```
Saati-Marketing-OS/
├── context/        Brand strategy, campaign briefs, and research that informs all content
├── assets/          Raw media — images, logos, fonts — reused across channels
├── templates/       Reusable content frameworks and structures (not filled-in content)
├── prompts/         AI prompt files used to generate on-brand content
├── scripts/         Executable automation code (build tools, generators)
├── automation/       Workflow, pipeline, and deployment configuration
├── skills/          Packaged Claude Skills used to produce content at scale
├── output/          Finished, ready-to-publish marketing deliverables
└── docs/            Setup guides, operational logs, and documentation
```

### Why each folder exists

| Folder | Purpose |
|---|---|
| `context/` | The strategic backbone — brand DNA, positioning, campaign briefs, competitor and market research. Nothing in here is a deliverable; everything here informs deliverables. |
| `assets/` | Source media (images, logos) that is reused and recombined across many pieces of content. Organized by type (product, people, social, raw). |
| `templates/` | Reusable structural frameworks for future content — currently empty, reserved for growth. |
| `prompts/` | AI prompt files that generate on-brand content — currently empty, reserved for growth. |
| `scripts/` | Executable code that automates production work (chart generation, form handlers). |
| `automation/` | Configuration for deployment and workflow tooling (e.g. Vercel routing). |
| `skills/` | Packaged Claude Skills (`.skill` files) used to generate marketing content at scale. |
| `output/` | The finished product — landing pages, email sequences, video scripts, social carousels, ad campaigns, and collateral, ready to publish or already live. |
| `docs/` | How-to guides, setup instructions, and operational logs. |

## Status

This repository was assembled from the prior `Brand/` working folder. See `CHANGELOG.md` for migration notes and known gaps.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).
