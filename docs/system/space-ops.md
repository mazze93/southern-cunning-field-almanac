# Go South for Cunning / Southern Cunning Field Almanac — Space Ops

Working notes for how to think, query, and build inside this project.

This repo holds two interlocking objects that share a cosmology:

1. **Go South for Cunning** — a Southern Gothic / queer fae novel centered on Satina and her coterie.
2. **The Southern Cunning Field Almanac** — a grimoire‑style worldbuilding compendium + TTRPG engine (“How to Steal the Moon”) built from documented Southern folklore.

Both run on the same bedrock:

> The work is only worth doing if it keeps a door open for everybody it has gathered.

---

## 1. Operating rules

These are the non‑negotiables for any work in this repo.

- Treat folklore as **historical, ecological, and cultural evidence**, not generic “spooky vibes.”
- Track provenance explicitly.
  - **Tier 1** — WPA/LOC primary archives, Hurston, Georgia Writers’ Project.
  - **Tier 2** — scholarly syntheses: Chireau, Hazzard‑Donald, Anderson, Brown, Young.
  - **Tier 3** — regional fieldwork docs and composites.
- Gullah Geechee material is **present‑tense culture**, not aesthetic. Use only within the Almanac’s archival framing.
- When the **novel** and the **Almanac** overlap:
  - Almanac governs **world rules**.
  - Novel governs **character ethics**.
- Prefer **extraction over invention**:
  - If a rule, ritual, or mechanic can be pulled from existing Almanac language, do that instead of designing from scratch.
- Always stress‑test against the bedrock: does this keep a door open for everybody it has gathered, or does it convert a shared exit into a private instrument?

---

## 2. Story engine: The Stratigraphic Crossroads

When analyzing or drafting chapters, use this engine instead of a plot outline.

- Map **four pressures**:
  - Two **cresting** (actively bearing down).
  - Two **deferred** (present but not yet triggered).
- Check **where** each pressure is sourced:
  - Land / history / community / contract / personal attachment.
- Confirm whether the **bedrock holds**:
  - Does the character action align with the project’s moral bedrock, or fracture it?
- Output format per chapter:

  ```md
  ### Stratigraphic Crossroads — Ch. N

  - Cresting: [pressure A]
  - Cresting: [pressure B]
  - Deferred: [pressure C]
  - Deferred: [pressure D]

  **Bedrock:** Holds / fractures because [...]
  ```

The goal is to surface moral obligation and costs, not to summarize plot beats.

---

## 3. Almanac / TTRPG system notes

The Almanac underpins the “How to Steal the Moon” system.

- **Grid:** 7×7 structure across regions, seasons, and exchanges.
- **Roles:** Witness / Challenger / Keeper.
- **Failure modes:**
  - Debt Inversion
  - Lens Rupture
  - Threshold Drift
  - Countermeasure Fatigue
  - Archive Backlash

When adding or revising content:

- Place each entry in the grid: which **region**, which **season**, what kind of **exchange**.
- Attach at least one **failure mode**: what happens if players misuse or over‑index this element.
- Keep the Almanac language in the register of **field notes** (observations, warnings, provenance) rather than spell recipes.

Suggested Almanac entry template:

```md
#### Field Note X.Y — [Name]

- **Region / Season:** [...]
- **Symbol:** [...]
- **Relic:** [...]
- **Ritual:** what happens and what participants actually do.
- **Cost:** who pays, how, and over what timescale.
- **Failure mode:** which of the five applies and what it looks like here.
- **Provenance:** Tier N – [source notes].
```

---

## 4. High‑signal query patterns

Use these patterns when working with LLMs or when opening issues / notes.

- **Chapter analysis**

  > “Run Ch. [N] through the Stratigraphic Crossroads. Name the four pressures, mark cresting/deferred, check whether the bedrock holds.”

- **Almanac extraction**

  > “Extract the ritual mechanics for [region]/[column] into rules‑ready format: Concept → When it happens → What players do at the table.”

- **Failure mode diagnosis**

  > “Which failure mode applies to [scene / cell]? What does it look like in this specific 
