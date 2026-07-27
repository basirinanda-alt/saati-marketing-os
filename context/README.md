---
ID: SAATI-META-002
Title: Context Knowledge Base — Overview
Domain: meta
Owner: Repository maintainer
Last Updated: 2026-07-27
Version: 1.1.0
Status: Canonical
Dependencies: [KNOWLEDGE-STANDARDS.md]
Tags: [meta, index, governance]
---

# Context Knowledge Base

This is not a file listing — it's an explanation of how Saati's knowledge base actually works. Read this before adding, editing, or citing anything in `/context`.

## What `/context` is for

`claude.md` (repository root) holds permanent identity and principles. `/context` holds everything that's true *right now* but may not be true forever — campaign plans, research citations, founder biography, brand values, audience definitions, operational procedures, and organizational memory. The split exists so the permanent manual never needs editing just because a date, budget, or number changed.

## How the system is organized

Sixteen domains, each a flat folder, each owning one kind of knowledge:

| Domain | Owns |
|---|---|
| `brand/` | Saati's identity, voice, and visual DNA |
| `founder/` | Bhante Siri's biography, credentials, and authentic voice material |
| `product/` | What Saati the product is, its roadmap, and its technical facts |
| `research/` | Evidence underwriting every claim Saati makes |
| `audience/` | Who Saati serves, and what's actually true about them |
| `strategy/` | The current, active plan |
| `marketing/` | Channel mechanics, compliance, and campaign specifics |
| `design/` | Visual and production standards beyond core brand DNA |
| `legal/` | Privacy, consent, and compliance facts |
| `safety/` | Mental-health safety protocols and boundaries |
| `partnerships/` | External relationships and their current status |
| `analytics/` | What's actually happening, measured over time |
| `content-library/` | Reusable content DNA — pillars, vocabulary, hooks |
| `playbooks/` | How recurring work actually gets done, step by step |
| `experiments/` | What's been tried, what worked, what didn't — organizational memory |
| `ai/` | How AI systems in this project are prompted, evaluated, and behave |

Full rules for how these interact — metadata, IDs, maturity, naming, citation — live in **[KNOWLEDGE-STANDARDS.md](KNOWLEDGE-STANDARDS.md)**. This file explains the *system*; that file is the *rulebook*.

**Migration status — legacy folders still present.** Two folders from before this domain structure existed are still on disk and have not yet been migrated: `brand-dna/` (superseded by the future `brand/design-dna.md`) and `briefs/` (its contents are being distributed into `founder/`, `strategy/`, and other domains as each is built out). Their documents are not yet registered in the ID system below. Until migration is complete, treat these two folders as legacy — don't add new files to them, and don't assume the 16-domain structure below is the complete picture of what's on disk.

## The core mechanism: canonical facts, cited everywhere else

Every fact has exactly one home. A document reaches **Canonical** status when it's designated the single source of truth for its subject — every other document that needs that fact links to it instead of restating it. This is the single most important habit for keeping this knowledge base sane as it grows from dozens to thousands of documents: growth should add *new* facts, never *copies* of existing ones.

Before writing any fact into a new document, check whether it already has a Canonical home. If it does, link to it. If you're not sure, it belongs in whichever domain most directly owns that subject.

## Document maturity

Every document is in one of four states — see `KNOWLEDGE-STANDARDS.md` §3 for full rules:

**Draft** → **Validated** → **Canonical**, with any state able to move to **Archived** once superseded. Only Validated and Canonical documents should be treated as reliable fact by a Claude session; Draft documents are work in progress, and Archived documents are historical record only, never current truth.

## What to load, and when

- **Always, for any task:** `claude.md`, plus the domain files marked as part of the "always-load foundation" (currently: brand story, brand design DNA, founder bio, audience segments, the three safety files, and AI session conventions — see the roadmap or ask if unsure which files currently hold that status).
- **For a specific task:** load only the domain(s) relevant to that task — e.g., writing a landing page needs `playbooks/landing-page-production-workflow.md` and `marketing/ad-grants-compliance.md`, not the entire `/context` tree.
- **Before proposing any new idea, tactic, or experiment:** check `experiments/failed-ideas-and-lessons.md` and `experiments/growth-tactic-retrospectives.md` first. This is a hard rule, not a suggestion — its entire purpose is to stop the organization from re-learning the same lesson twice.

## Conflict handling

If a domain document appears to conflict with a principle in `claude.md`, or two domain documents disagree with each other, **do not silently pick one.** Flag the conflict and ask. See `claude.md`'s Conflict Resolution section for the full rule.

## Document ID Registry

The authoritative record of the next available ID per domain. Check here before assigning a new ID to any document; update the "Next available" column immediately after assigning one.

| Domain code | Folder | Assigned IDs | Next available |
|---|---|---|---|
| `META` | (folder-independent — see KNOWLEDGE-STANDARDS.md §1) | 001 (KNOWLEDGE-STANDARDS.md), 002 (this file) | 003 |
| `BRAND` | `brand/` | — | 001 |
| `FOUND` | `founder/` | — | 001 |
| `PROD` | `product/` | — | 001 |
| `RSCH` | `research/` | — | 001 |
| `AUD` | `audience/` | — | 001 |
| `STRAT` | `strategy/` | — | 001 |
| `MKT` | `marketing/` | — | 001 |
| `DSGN` | `design/` | — | 001 |
| `LEGL` | `legal/` | — | 001 |
| `SAFE` | `safety/` | — | 001 |
| `PART` | `partnerships/` | — | 001 |
| `ANLY` | `analytics/` | — | 001 |
| `CLIB` | `content-library/` | — | 001 |
| `PLAY` | `playbooks/` | — | 001 |
| `EXP` | `experiments/` | — | 001 |
| `AI` | `ai/` | 001 (claude-session-conventions.md) | 002 |

*Note: files that predate this ID system (e.g., existing documents in `brand-dna/`, `briefs/`, `research/`, `strategy/`) will be assigned IDs and migrated into this structure during the implementation roadmap's Phase 1 and Phase 2 — they are not yet registered above.*

## How this scales

Domain folders cap top-level sprawl regardless of document count. The reference-don't-duplicate rule prevents the copy-drift that actually causes knowledge bases to rot. Maturity labels let a future audit triage review effort instead of re-reading everything. And the ID + `Tags` + `Dependencies` metadata is deliberately structured so a tool like `graphify` can build a real knowledge graph from this repository once it's populated at scale — this file and `KNOWLEDGE-STANDARDS.md` are the schema that graph would be built on.
