# Go South for Cunning — Project Canon

> **Status:** Working canon foundation, re-sourced  
> **Version:** 0.2.3  
> **Created:** 2026-07-09 (v0.1.0) · **Re-sourced:** 2026-11-28 (v0.2.0)  
> **Supersedes:** `canon/v0.2.0/PROJECT_CANON_v0.2.0.md` (itself re-sourced from `canon/v0.1.0/`); both kept unchanged  
> **v0.2.3 (2026-11-28):** the Stratigraphic Crossroads' authored April source added; no status changed. See `CHANGELOG_v0.2.3.md`.  
> **v0.2.2 (2026-11-28):** Mazze, "Remember faulkneresque": the Stratigraphic Crossroads stays a live instrument, and its relation to §5 is recorded as an open mapping, not a conflict. See `CHANGELOG_v0.2.2.md`.  
> **v0.2.1 (2026-11-28):** adds the Invocation–Chapter Three drafts from Mazze's older Go South for Cunning Claude project. Only §6 and the claims those drafts bear on changed; see `CHANGELOG_v0.2.1.md`.  
> **Prepared by:** Claude, on Mazze's instruction "Do the v0.2.0 update" (2026-11-28)  
> **What changed:** every claim re-checked against the files listed in `CHANGELOG_v0.2.0.md`. Statuses moved only where a direct artifact supports the move. Nothing was declared canon and no §11 decision was made. Claim ids in brackets point to `PROJECT_STATE_v0.2.0.json`.  
> **Purpose:** Establish a human-readable source of truth for the novel, *The Southern Cunning Field Almanac*, *How to Steal the Moon*, and their digital interfaces.

---

## 1. Canon Principle

This project distinguishes between:

- **Verified canon** — supported by a current source artifact.
- **Reported canon** — stated in a handoff or governing document, but the underlying artifact is missing.
- **Provisional canon** — adopted for active work, pending confirmation.
- **Superseded** — replaced by a more current source.
- **Open** — unresolved and unsafe to present as settled fact.

No collaborator should silently convert a reported or provisional claim into verified canon.

---

## 2. Source Precedence

When sources disagree, use this order unless Mazze explicitly overrides it:

1. **Direct authored artifact**
   - Full prose draft
   - Rulebook source
   - Almanac source document
   - Production specification
2. **Current project canon**
   - `PROJECT_CANON.md`
   - `PROJECT_STATE.json`
   - `DECISION_LOG.md`
3. **Current domain handoff**
   - Example: `session-handoff.html` for novel state
4. **General governing document**
   - Example: `CLAUDE.md`
5. **Campaign or presentation copy**
6. **Remembered context without a surviving source**

A newer summary may supersede an older summary, but it does not replace a missing primary artifact.

---

## 3. Project Identity

### Campaign title

**The Devil Had a Wife**

### Interlocking properties

#### Go South for Cunning

Southern Gothic / magical-realist novel following Satina Sandelarr, an ageless madame attempting to renegotiate or break a marriage contract with the Devil of the Southern crossroads.

> **v0.2.0 · open [character.satina.surname]:** the surname is spelled *Sandelarr* here, in the May handoff and in the ARC gallery, and *Sandelaar* on the moon-thief plate and the title of working image 08. The spelling is Mazze's call; this file keeps v0.1.0's spelling until he makes it.

#### The Southern Cunning Field Almanac

A counter-archival art book and grimoire built around a 7 × 7 matrix:

- 7 Southern regions
- 7 thematic columns:
  - Symbol
  - Relic
  - Ritual
  - Entity
  - Threshold
  - Exchange
  - Protection

#### How to Steal the Moon

A collaborative witnessing TTRPG using the same 7 × 7 grid as its central game loop.

---

## 4. Load-Bearing Ethical Invariant

> Documentation participates in the harm it describes.

The archive is not neutral. The Almanac may preserve, distort, expose, commodify, protect, or endanger what it records. The game makes players complicit in acts of witnessing and classification. The novel records the human cost of those systems.

Every component should be tested against one question:

> Does this extract, or does it witness?

This must remain a behavioral principle, not merely campaign language.

> **v0.2.0 · reported [ethics.archive-complicity]:** the sentence appears verbatim in the May handoff (§07), and the Stratigraphic Crossroads Framework states it as core principle 2, "Witness and Complicity": "Documentation itself participates in the extraction of stories." The rulebook enacts it as the Lens Rupture failure mode. CLAUDE.md, the governing document v0.1.0 cites, has still not been located.

---

## 5. Shared Transmedia Grammar

The current working grammar is:

```text
Region
  → Threshold
  → Encounter
  → Exchange
  → Cost
  → Witness
  → Record
  → Distortion
```

This grammar may produce different artifacts:

| Stage | Novel | Almanac | TTRPG | ARC / Platform |
|---|---|---|---|---|
| Region | Place as lived pressure | Regional taxonomy | Region card / board state | Navigational layer |
| Threshold | Scene boundary | Entry condition | Trigger | UI transition |
| Encounter | Character event | Entity / phenomenon entry | Prompt or complication | Reader interaction |
| Exchange | Choice or bargain | Ritual / remedy | Move | Poll, annotation, reveal |
| Cost | Consequence | Warning / contraindication | Escalation | Persistent state |
| Witness | POV / testimony | Source provenance | Player role | Reader trace |
| Record | Field Note | Almanac entry | Filled grid cell | Saved fragment |
| Distortion | Unreliable memory | Contradictory archive | Failed or altered record | Revision / mutation |

This model is provisional. It should be tested with one complete vertical slice before becoming permanent.

> **v0.2.2 · live instrument, mapping open [narrative.stratigraphic-crossroads, narrative.pressures-grammar-mapping]:** *The Stratigraphic Crossroads* is Mazze's story engine ("Remember faulkneresque", 2026-11-28): four pressures (Contract, Naming, Witness, Return) laid over a stratigraphic map (Air Layer, Present Horizon, Accumulated Strata, Bedrock). Its authored source is `story_engine_stratigraphic_crossroads` (Mazze LeCzzare, in the Claude project from 2026-04-21), "a working instrument. Not a map of the book — a map of the pressures the book answers to." Its bedrock names who the work is for: "For those who inherited contracts they did not sign." The November PDF is a later copy. The repo's `docs/system/space-ops.md` runs the same four pressures. It sits alongside this grammar; the open question is how the pressures and strata map onto the eight stages (both name Witness). v0.2.0 called this a conflict; that framing is withdrawn. Neither is promoted to canon here.

---

## 6. Novel Canon

### Voice invariants

- Satina's register is dry, sensory-precise, mythologically grounded, and Faulkner-adjacent without pastiche.
- Field Notes perform narrative work; they are not decorative ephemera.
- Each chapter generally carries two to three Field Notes, subject to artistic need.

### Current state

| Unit | State | Canon status (v0.2.0) | Evidence (v0.2.0) |
|---|---|---|---|
| Invocation | Complete | **Verified** (was Reported) | `mazze-leczzare-arc/content/chapters/invocation.json` in this repo; ARC Preview PDF (2026-03-22) |
| Chapter 1 — The Waystation | Complete | **Verified** | `mazze-leczzare-arc/content/chapters/ch01-waystation.json` in this repo; ARC Preview PDF (2026-03-22), Field Notes 1.1–1.3 |
| Chapter 2 — The Accommodation | Complete | **Verified** (v0.2.1) | Draft PDF, 2026-04-18, from the Claude project; Field Notes 2.1–2.4 |
| Chapter 3 — The Coterie | Complete, revised | **Verified** (v0.2.1) | Markdown draft, 2026-04-19, from the Claude project; one Field Note, 3.1 On the Body in Perpetuity. Plate numbering still open [novel.chapter-03.field-notes] |
| Chapter 4 — The South Branch | Complete | **Verified** that a complete draft exists (was Reported) | Two drafts: v1.0.0 (2,706 words) and v1.1.0 (2,222 words). Which is canon is **open** [novel.chapter-04.canonical-draft]. Both differ from the handoff summary [novel.chapter-04.handoff-summary] |
| Chapter 5 | Unwritten | Reported | Opens inside Eulah's house; an ARC prototype of the arrival scene corroborates this, but there is no prose draft |

v0.2.0 marked Chapters 2 and 3 reported because no draft had been found. Mazze pointed to the older Claude project, where both drafts are; v0.2.1 verifies them from there.

**Open between Chapters Two and Three [novel.continuity.devil-departure]:** Chapter Two has the Devil leave right after setting down the bottle ("The door closed."; "the Devil had not stayed long enough"). Chapter Three has the bed showing where "he'd settled for what had not been the full night but had been enough of the night". This may be deliberate; nothing says so.

**Chapter Four, where the drafts and the handoff differ.** In both drafts the theft is the founding Appalachia and Piedmont pages, taken from the black-gum dead-drop; the threshold index does not appear; the blue bottle is set down the night before, not pocketed; Eulah lives three hours away behind crepe myrtle and has been estranged from Satina for eleven years; there is no bottle-tree gait line. Both end on Satina's three knocks.

### Chapter Five pressure question

> What does a threshold become when you are already inside it?

Working dramatic pressures:

- Eulah knows something she will not name directly.
- Her house remains reachable despite damage to the threshold index.
- The blue bottle may react to the house or its protections.
- Domestic protection must have a visible cost.
- Shelter should make at least one member of the coterie more dangerous, not less.
- Satina should recognize a truth she has spent centuries refusing.

These are creative hypotheses, not canon.

> **v0.2.0 note:** the handoff's "despite damage to the threshold index" and "the blue bottle may react" rest on the handoff's Chapter Four, which the drafts do not tell. If a draft becomes canon these pressures need restating.

---

## 7. Almanac Canon

### Structural invariants

- 7 regions × 7 thematic columns.
- Provenance and cultural sensitivity are structural requirements.
- Field Notes contain:
  - Symbol
  - Mechanic / ritual / behavior
  - Cost / warning
  - Footnoted source
- Register choice should follow the content's needs:
  - Register I: typographic, no illustration dependency
  - Register II: illustrated / print

### Current uncertainties

- Current markdown is **verified** at 6,113 words (`wc -w` on `southern-cunning-field-almanac.md`, main at 605b9f5) [almanac.word-count.current].
- Prior discussion referenced approximately 52,000 words. Still **open**: no file found approaches it [almanac.word-count.legacy].
- The official repository, `mazze93/southern-cunning-field-almanac`, is public; this canon now lives in it.
- The seven regions are **open** [almanac.regions]: the research report and the repo's symbol set use Appalachia, Piedmont, Bogs & blackwater, Lowcountry, Bayous, Everglades, Crossroads; the rulebook and card deck use Appalachia, Piedmont, Tidewaters, Lowcountry, Gulf Coast, River Basin, Crossroads.
- Audience, trim size, illustration register, and ethics stance remain unresolved.

No external scope claim should use the 52,000-word figure until reconciled.

---

## 8. TTRPG Canon

v0.1.0 called the TTRPG under-sourced. The rulebook (`how-to-steal-the-moon.html` and `.pdf`), the card system (v1, v2) and the cell slip have since been located, so v0.2.0 re-sources each line.

### Structure

| v0.1.0 line | v0.2.0 status | What the rulebook says |
|---|---|---|
| Roles: Caller, Witness, Keeper, Challenger | **Open** [ttrpg.roles] | Three roles: Witness, Challenger, Keeper, plus a per-turn Mover. "Caller" appears in no source. Plate GSC-001 and `space-ops.md` agree on three. |
| Rotation-based play | **Verified** [ttrpg.rotation] | "Roles rotate every three cells." |
| Five failure modes | **Verified** count [ttrpg.failure-modes.count]; names **open** [ttrpg.failure-modes.names] | Debt Inversion, Lens Rupture, Threshold Drift, Countermeasure Fatigue, Archive Backlash. Plate GSC-001 names a different five: Erasure, Extraction, Isolation, Distortion, Abandonment. |
| Repair moves | **Reported** [ttrpg.repair-moves] | Stabilizing and "a dedicated repair action" exist inside failure handling; no named list of moves. "A collapsed region cannot be repaired — only mourned." |
| Three endings | **Reported** [ttrpg.endings] | Soft Win, Hard Win, Pyrrhic Win, and a Loss. The loss condition contradicts itself **(open)** [ttrpg.loss-condition]. |
| The 7 × 7 grid is the game loop | **Verified** [ttrpg.grid-loop] | "The game is filling the grid." "Grid full = moon stolen." |
| Player count | **Open** [ttrpg.player-count] | Rulebook: "Two to five players." The 2–4 source is not located. Mazze's decision (§11). |

### Physical specifications

| v0.1.0 line | v0.2.0 status | Source |
|---|---|---|
| 66 cards | **Verified** as specified [ttrpg.card-count] | Card system v2: Relic 24, Threshold 14, Exchange 14, Complication 10, Role 3, Card Back 1 |
| Six named card types vs five | **Open** [ttrpg.card-types] | Header says "five types"; the filter lists six categories including Card Back |
| 72 × 44 mm cell-fill slips | **Verified** [ttrpg.cell-slip] | `cell-slip.html` (the slip's text is set at 3.5–5.5 px; see OPEN_THREADS) |
| 25 mm antique-copper coin | **Verified** [ttrpg.coin] | Card system production specification. Its per-set quantity, pledge tier and unit cost are production and campaign scope, so they stay Mazze's decision (§11). |
| — | **Verified** [ttrpg.card-format] | Cards 80 × 120 mm, linen finish, 350 gsm minimum |
| 18 × 18 inch board folding to 9 × 9 inches | **Provisional** [ttrpg.board] | No board specification found |

Verified here means "the specification says so", not "this is final". Final counts, quantities and the taxonomy remain Mazze's.

---

## 9. ARC and Platform Canon

### ARC reader

- Vanilla HTML, CSS, and JavaScript
- No build step
- JSON-driven chapter content
- Cloudflare Worker + KV for poll data
- Reader hosted separately from the Astro-based main site
- Intended subdomain: `arc.mazzleczzare.com` — **open** [platform.arc.subdomain]. The domain is spelled *mazzeleczzare*; *mazzleczzare* is probably a typo carried from the handoff into five files of `mazze-leczzare-arc/`. Nothing was changed.

> **v0.2.0 · verified [platform.arc.architecture]:** `mazze-leczzare-arc/` in this repo is vanilla HTML/CSS/JS with no build step, five CSS and four JS modules; `reader.js` loads `content/manifest.json` and `content/chapters/*.json`; `workers/poll-worker.js` and `wrangler.toml` carry the Worker + KV poll API. This verifies the committed code, not a live deployment.

### Full digital Almanac platform

A separate Astro 6 + Cloudflare Durable Objects concept has been referenced but is not yet scoped. It must not be conflated with the ARC reader.

> **v0.2.0 · reported [platform.almanac-digital]:** the Almanac pitch says "The Almanac is built on Astro 6 and Cloudflare Durable Objects". No such code is in this repo.

---

## 10. Locked Design System

### Font families

- Cinzel Decorative
- Cinzel
- IM Fell English
- Spectral

No new font families without an explicit design decision.

> **v0.2.0 · reported [design.fonts-locked]:** the lock comes from the handoff, which quotes CLAUDE.md; CLAUDE.md is not located. The moon-thief plate uses Cormorant and EB Garamond in violet and silver and files itself "Outside the Register"; the Almanac pitch names a "Cipher Gothic" design system. Whether these are sanctioned exceptions is not stated.

### Accessibility rules

- Never use opacity to create text hierarchy.
- Small decorative labels still require WCAG AA text contrast.
- `--rust` is decorative only on dark backgrounds.
- Rust-colored text uses `--rust-accessible`.
- Cost labels use `--fn-cost-label`.
- Small metadata uses accessible full-strength tokens.

> **v0.2.0 · verified [design.accessibility-tokens]:** `ACCESSIBILITY-RULES-TCF.pdf` (last updated 2026-03-29) defines `--rust-accessible` #c4674e, `--fn-cost-label` #d4845a, `--fn-cost-value`, `--fn-label-accessible` and `--print-meta`, and bans opacity and rgba on text. Its failures list names more than four elements, so OPEN_THREADS v0.2.0 drops the count.

---

## 11. Safe Collaboration Boundaries

> **v0.2.0:** unchanged. This re-sourcing stayed inside "Safe to proceed autonomously". Every item under "Requires Mazze's decision" is still his; the ones these sources now bear on are listed in `OPEN_THREADS_v0.2.0.md` under Decisions required.


### Safe to proceed autonomously

- Convert documented contradictions into explicit state records.
- Create schemas and validation tools.
- Build non-destructive prototypes.
- Draft alternative structures clearly marked as proposals.
- Improve accessibility using already-approved token substitutions.
- Generate dossier views from canonical state.

### Requires Mazze's decision

- Declaring any provisional claim canon.
- Resolving TTRPG player count.
- Selecting Almanac trim size or target audience.
- Changing the 7 × 7 structure.
- Altering Satina's locked voice register.
- Publishing campaign scope or production quantities.
- Replacing or restructuring established ARC architecture.

---

## 12. Immediate Vertical Slice

The first proof should connect:

```text
Chapter Five scene
→ Field Note
→ Almanac source entry
→ TTRPG encounter
→ ARC reader behavior
→ provenance trail
```

Success means each medium changes the reader's relationship to the same underlying event without merely repeating identical content.

> **v0.2.0 note:** an ARC prototype of Chapter Five's arrival (`arc-prototype_ch05-house-that-stayed`) with Field Note 5.1 "On Wayholding Houses" now exists in the project folder. It is a reader-behaviour study, not the vertical slice: there is no Chapter Five prose, Almanac entry, encounter or provenance trail yet, and FN 5.1 shows no source line.

---

## 13. Recorded decisions (new in v0.2.0)

Two decisions Mazze stated in his own words, recorded in `DECISION_LOG_v0.2.0.md`:

- **DEC-2026-11-28-001** — "Person Cass is canon." The person in working image 01 is Cass; the furred-animal Cass in working image 04 is not canon [character.cass.depiction].
- **DEC-2026-11-28-002** — "The durer is intentional and meant to demonstrate her age and European origins." The A-over-D monogram on working image 06 is a mark inside the fiction, not an attribution [art.wf-06.monogram].

All images remain working images that may be reworked.
