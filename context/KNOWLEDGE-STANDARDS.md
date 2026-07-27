---
ID: SAATI-META-001
Title: Knowledge Standards
Domain: meta
Owner: Repository maintainer
Last Updated: 2026-07-27
Version: 1.1.0
Status: Canonical
Dependencies: []
Tags: [meta, standards, governance]
---

# Knowledge Standards

This document is the rulebook for every file in `/context`. If a document's metadata, naming, or lifecycle doesn't follow what's written here, fix the document — don't treat this file as optional guidance.

---

## 1. Document Identifiers

Every `/context` file gets a **permanent, unique ID**, assigned once at creation and never reused — even after the document is archived or deleted.

**Format:** `SAATI-<DOMAIN-CODE>-<NNN>`

- `SAATI` — repository constant.
- `<DOMAIN-CODE>` — 4–5 letter code for the owning domain (table below).
- `<NNN>` — 3-digit sequence number within that domain, starting at 001, assigned in creation order.

| Domain folder | Domain code |
|---|---|
| `brand/` | `BRAND` |
| `founder/` | `FOUND` |
| `product/` | `PROD` |
| `research/` | `RSCH` |
| `audience/` | `AUD` |
| `strategy/` | `STRAT` |
| `marketing/` | `MKT` |
| `design/` | `DSGN` |
| `legal/` | `LEGL` |
| `safety/` | `SAFE` |
| `partnerships/` | `PART` |
| `analytics/` | `ANLY` |
| `content-library/` | `CLIB` |
| `playbooks/` | `PLAY` |
| `experiments/` | `EXP` |
| `ai/` | `AI` |
| repository-wide meta docs (this file, `context/README.md`) | `META` |

**`META` is a reserved, folder-independent namespace.** Unlike every other domain code, `META` does not correspond to a `/context` subfolder — it is used exclusively for repository governance documents (this file, `context/README.md`, and any future documents of that same kind), which are intentionally stored at the repository or `/context` root rather than inside a domain folder. Governance documents are different in nature from domain knowledge and should not be mixed into the domain-folder structure.

**Rules:**
- The ID is assigned when a document first moves from nonexistent to Draft. It never changes, even if the file is renamed, moved between domains, or archived.
- `context/README.md` maintains the authoritative ID registry (the next-available number per domain). Check it before assigning a new ID — never guess or reuse a gap left by a deleted document.
- IDs are recorded in the front-matter `ID:` field and may be referenced in prose (e.g., "see SAATI-SAFE-001") when a stable citation is more useful than a file path.
- **Rollover:** if a domain exceeds 999 documents, continue using zero-padded sequential identifiers with four or more digits (e.g., `SAATI-RSCH-1000`). Existing IDs are never renumbered or reformatted to match — a domain may permanently contain a mix of 3-digit and 4-digit IDs, and that is expected, not an error.

---

## 2. Metadata Standard

Every markdown file in `/context` (and this file itself) opens with this exact front-matter block:

```yaml
---
ID: SAATI-<DOMAIN>-<NNN>
Title: Human-readable title
Domain: brand | founder | product | research | audience | strategy | marketing | design | legal | safety | partnerships | analytics | content-library | playbooks | experiments | ai | meta
Owner: Person or role responsible for keeping this current
Last Updated: YYYY-MM-DD
Version: semantic (v1.0.0) or simple incrementing
Status: Draft | Validated | Canonical | Archived
Dependencies: [relative paths or IDs of files this one references or relies on]
Tags: [free-form topical tags]
---
```

No file is considered complete without all seven fields populated. `Dependencies: []` is valid (an empty list) for a file with no upstream references — it should not be omitted.

---

## 3. Document Maturity Model

Every document is always in exactly one of four states, tracked in the `Status` field:

| Status | Meaning | Can other documents cite it as fact? |
|---|---|---|
| **Draft** | Newly created or under active revision. May contain unverified claims, incomplete sections, or placeholder content. | No — treat as work-in-progress; verify with the owner before relying on it. |
| **Validated** | Reviewed by the owner (or cross-checked against its source), accurate as of `Last Updated`. Solid, but not yet designated as the single source of truth for its subject. | Yes, with normal caution. |
| **Canonical** | The single, authoritative source of truth for the facts it contains. Other documents referencing this subject MUST link here rather than restate the content. | Yes — this is the citation target. |
| **Archived** | Superseded by a newer document or no longer current. Retained for history in a domain's `archive/` subfolder. | No — never cite an Archived document as current; it exists for historical reference only. |

**Transition rules:**
- New documents start at **Draft**.
- Draft → Validated requires an actual review pass (self-review is acceptable for low-stakes files; safety/legal-domain files require a deliberate, documented check against source material).
- Validated → Canonical is a deliberate designation, not automatic — reserved for the one document per fact-area that everything else should reference (e.g., `founder/founder-bio-and-credentials.md` is Canonical; a content-library file quoting the founder's bio is not).
- Any status → **Archived** when a document is superseded. Move it into that domain's `archive/` subfolder at the same time the status changes — an Archived document should never sit in the live domain folder next to current ones.
- A Canonical document's `Status` should not be downgraded casually — if it's wrong, fix it in place (new `Version`, updated `Last Updated`) rather than demoting it, unless it's being replaced entirely by a successor document.

---

## 4. Citation and Linking Rules

- **Reference, don't duplicate.** If a fact already has a Canonical home, link to it with a relative markdown link (`[founder bio](../founder/founder-bio-and-credentials.md)`) or its ID (`SAATI-FOUND-001`). Never copy more than a short, attributed quote.
- **Before writing a new fact into any file, ask: does this already have a canonical home?** If yes, link. If unsure, it belongs in whichever domain most directly owns that subject — not wherever is convenient for the current task.
- **`Dependencies` front-matter must list every file a document relies on for facts it doesn't restate.** This is what makes the knowledge base graphable (see `context/README.md` for how this feeds tools like `graphify`) and what lets a future audit find broken or stale references.
- **Linking to a non-Canonical (Draft/Validated) document is allowed** but should be treated as provisional — flag it in prose ("per the current draft of...") rather than stating it as settled fact.

---

## 5. Naming Convention

- **kebab-case**, always — `crisis-response-protocol.md`, never `CrisisResponseProtocol.md` or `crisis_response_protocol.md`.
- **Descriptive-noun-first, not date-first or type-first.** Dates and versions live in metadata, not filenames — filenames stay stable across content updates.
- **No vague version suffixes** (`-final`, `-FIXED`, `-v2-real`). If a document has genuine parallel versions, use `archive/` + the Maturity Model instead of filename versioning.
- **Collections/logs are pluralized or suffixed** (`-log`, `-bank`, `-roster`); single-subject reference docs are singular (`product-overview.md`).

---

## 6. Folder Convention

- One folder per domain, flat within `/context` — no nested sub-domains beyond one level.
- Each domain may contain an `archive/` subfolder for its own Archived documents.
- A domain folder should never contain a file without front-matter, even a stub — a contentless markdown file with no metadata is not acceptable. **Exception:** `.gitkeep` placeholder files are exempt from this rule — they exist only to keep an empty domain folder tracked in git and are removed the moment a domain's first real document is added.

---

## 7. Review Process and Lifecycle

- **Canonical and safety/legal-domain documents:** minimum quarterly review — confirm `Last Updated` reflects a real check, not just that the content happens to still be true by coincidence.
- **Frequently Updated documents** (logs, active plans): reviewed at point of use — every time a session consults one, a stale-looking entry should prompt an update, not a shrug.
- **Permanent-leaning documents** (principles, identity): reviewed opportunistically — no fixed cadence, but any edit should be deliberate given how many things may cite them.
- **Annual full-repository audit:** sweep for (a) Draft documents that have quietly become de facto relied-upon without ever being Validated, (b) Canonical documents untouched for a suspiciously long time, (c) broken `Dependencies` links, (d) orphaned domains with only `.gitkeep` long after they should have real content.

---

## 8. Relationship to `claude.md`

`claude.md` states permanent principles and cites this document's *outcomes* (e.g., "check `/context` for current facts") but does not restate these standards. This file is the single source of truth for how `/context` itself is governed; `claude.md`'s Document Hierarchy section links here rather than duplicating it.
