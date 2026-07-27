---
ID: SAATI-AI-001
Title: Claude Session Conventions
Domain: ai
Owner: Repository maintainer
Last Updated: 2026-07-27
Version: 1.0.0
Status: Draft
Dependencies: [../../claude.md, ../KNOWLEDGE-STANDARDS.md]
Tags: [ai, session-conventions, loading-strategy, meta]
---

# Claude Session Conventions

This is the canonical, operational companion to `claude.md`. `claude.md` states permanent identity and principles; this document states the more granular, evolving detail of *how a Claude session should actually load and use this repository's knowledge* — kept here specifically so `claude.md` doesn't accumulate operational detail over time (per its own "keep this file lean" rule).

**Status note:** this document is currently a Draft. It is being created now, ahead of most domain content existing, so the always-load location is canonical from day one — see `context/README.md`'s note on this. Sections marked *(to be populated)* are intentionally incomplete until the relevant phase of the implementation roadmap is reached.

---

## Current Always-Load Files

As of this writing, most domain folders are empty scaffolding (`.gitkeep` only) — Phase 1 of the implementation roadmap has not yet been executed. The always-load set below will be populated as those files are created. Today, the always-load set is:

1. `claude.md` (repository root)
2. This file (`context/ai/claude-session-conventions.md`)

**Once Phase 1 is complete, the always-load set is expected to include:**
- `context/brand/brand-story.md`
- `context/brand/design-dna.md`
- `context/founder/founder-bio-and-credentials.md`
- `context/audience/audience-segments.md`
- `context/safety/crisis-response-protocol.md`
- `context/safety/sensitive-topics-guide.md`
- `context/safety/cultural-humility-guidelines.md`

Update this list the moment each file is created and Validated — don't wait for all of Phase 1 to finish before recording partial progress.

---

## Loading Order

1. `claude.md` first, always — it establishes the principles everything else is checked against.
2. This file second — it tells the session what else to load and how.
3. The always-load foundation files (above), in any order — they are independent of each other.
4. Task-specific files (below), loaded only once the nature of the task is known.
5. `experiments/failed-ideas-and-lessons.md` and `experiments/growth-tactic-retrospectives.md` before proposing any new idea, tactic, or experiment — this is a hard rule inherited from `context/README.md`, not optional sequencing.

---

## Task-Specific Loading Rules

Load only what the task actually needs — loading the entire `/context` tree for a narrow task wastes context and increases the chance of citing something stale or irrelevant.

| Task type | Load |
|---|---|
| Writing any campaign content | `strategy/active-campaign-plan.md` + `marketing/channel-playbooks.md` |
| Writing comparison/competitive content | `research/competitive-battlecard.md` + `research/competitor-content-analysis.md` |
| Anything data/privacy-adjacent | `legal/data-privacy-and-residency.md` + `product/tech-stack-and-data.md` |
| Building Ad Grants content | `marketing/ad-grants-compliance.md` + `legal/nonprofit-commercial-firewall.md` |
| Video production | `design/video-production-standards.md` |
| Community/ambassador work | `marketing/community-and-ambassador-program.md` + `partnerships/ambassador-roster.md` |
| Reporting/metrics work | `analytics/*` |
| Executing a recurring workflow | the matching file in `playbooks/` |
| Prompt drafting for a recurring task | `ai/prompt-library.md` |
| Any AI-integration or model-selection decision | `ai/model-behavior-notes.md` + `ai/ai-integration-map.md` |

This table will grow as domain files are created — treat it as living, not fixed.

---

## Context Budget Guidance

*(To be populated once the knowledge base has enough real volume that budget pressure is a genuine concern — likely relevant once `/context` reaches a few hundred documents. At that point this section should cover: how to decide what NOT to load, how to summarize a large domain instead of reading it in full, and when to delegate a broad `/context` search to a subagent rather than loading files directly into the main session.)*

---

## Retrieval Strategy

*(To be populated once the knowledge base reaches a scale where browsing folders is no longer sufficient — likely relevant once `/context` reaches the low thousands of documents. At that point this section should cover: how `Tags` and `Dependencies` metadata support search, whether a tool like `graphify` is in active use for this repository, and how to query the ID registry or a future search index rather than reading `context/README.md`'s domain table by hand.)*

---

*This document should be revisited every time a new domain's Phase (per the implementation roadmap) is completed — update the Always-Load list and the task-specific table incrementally rather than in one large rewrite.*
