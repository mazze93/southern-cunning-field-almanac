# Go South for Cunning — Project Canon

> **Status:** Working canon foundation  
> **Version:** 0.1.0  
> **Created:** 2026-07-09  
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

---

## 6. Novel Canon

### Voice invariants

- Satina's register is dry, sensory-precise, mythologically grounded, and Faulkner-adjacent without pastiche.
- Field Notes perform narrative work; they are not decorative ephemera.
- Each chapter generally carries two to three Field Notes, subject to artistic need.

### Current state

| Unit | State | Canon status | Evidence |
|---|---|---|---|
| Invocation | Complete | Reported | Session handoff |
| Chapter 1 — The Waystation | Complete | Verified in project inventory | ARC preview reported present |
| Chapter 2 — The Accommodation | Complete | Verified in project inventory | Draft PDF reported present |
| Chapter 3 — The Coterie | Complete, revised | Verified in project inventory | Markdown draft reported present |
| Chapter 4 — The South Branch | Complete | **Reported, not artifact-verified** | Summary exists; standalone draft absent |
| Chapter 5 | Unwritten | Reported | Opens inside Eulah's house |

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

- Current markdown is reported as 6,113 words.
- Prior discussion referenced approximately 52,000 words.
- The private Almanac repository may contain a fuller or newer source.
- Audience, trim size, illustration register, and ethics stance remain unresolved.

No external scope claim should use the 52,000-word figure until reconciled.

---

## 8. TTRPG Canon

The TTRPG is currently under-sourced in the accessible project set.

### Reported structure

- Roles:
  - Caller
  - Witness
  - Keeper
  - Challenger
- Rotation-based play
- Five failure modes
- Repair moves
- Three endings
- The 7 × 7 grid is the game loop

### Unverified physical specifications

- 66 cards
- Six named card types are currently listed despite a prior claim of five types
- 72 × 44 mm cell-fill slips
- 25 mm antique-copper coin
- 18 × 18 inch board folding to 9 × 9 inches

These values are provisional until the rulebook and production specification are located.

---

## 9. ARC and Platform Canon

### ARC reader

- Vanilla HTML, CSS, and JavaScript
- No build step
- JSON-driven chapter content
- Cloudflare Worker + KV for poll data
- Reader hosted separately from the Astro-based main site
- Intended subdomain: `arc.mazzleczzare.com`

### Full digital Almanac platform

A separate Astro 6 + Cloudflare Durable Objects concept has been referenced but is not yet scoped. It must not be conflated with the ARC reader.

---

## 10. Locked Design System

### Font families

- Cinzel Decorative
- Cinzel
- IM Fell English
- Spectral

No new font families without an explicit design decision.

### Accessibility rules

- Never use opacity to create text hierarchy.
- Small decorative labels still require WCAG AA text contrast.
- `--rust` is decorative only on dark backgrounds.
- Rust-colored text uses `--rust-accessible`.
- Cost labels use `--fn-cost-label`.
- Small metadata uses accessible full-strength tokens.

---

## 11. Safe Collaboration Boundaries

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
