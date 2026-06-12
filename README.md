<!-- SOUTHERN CUNNING FIELD ALMANAC —— README v2 -->

<div align="center">

![The Southern Cunning Field Almanac](.github/social-preview.png)

# The Southern Cunning Field Almanac

*A working archive of place, practice & protection for the living and the lands they keep.*

[![Status: Working Document](https://img.shields.io/badge/status-working%20document-c6a06a?style=flat-square&labelColor=0f0d0b)](docs/system/index.html)
[![Codex: docs/system](https://img.shields.io/badge/codex-docs%2Fsystem-C5DBDC?style=flat-square&labelColor=0f0d0b)](docs/system/index.html)
[![Register: I & II](https://img.shields.io/badge/register-I%20%26%20II-b9a78f?style=flat-square&labelColor=0f0d0b)](docs/system/gosouth-implementation-spec.html)
[![Ethics: Archival framing](https://img.shields.io/badge/ethics-archival%20framing-889b72?style=flat-square&labelColor=0f0d0b)](southern-cunning-field-almanac.md#ethics-of-use)

</div>

---

> *What you are holding is a field compendium — not a grimoire in the sense of a spell book, and not a bestiary in the sense of a monster manual. It is an almanac: a document organized by region, season, and exchange, built from documented Southern folklore the way a naturalist builds from field observations.*

---

## What this is

A grimoire-style worldbuilding compendium grounded in **documented Southern folklore** — Appalachia, the Piedmont, the Lowcountry, the bayous, and the Everglades. Methodology treats folklore as historical, ecological, and cultural evidence, not interchangeable "spooky vibes."

Source canon centers on:
- **WPA primary archives** — LOC Born in Slavery, Florida Folklife from WPA collections
- **Zora Neale Hurston's fieldwork** — *Mules and Men*, New Orleans and Florida
- **Gullah Geechee scholarship** — Chireau, Hazzard-Donald, Brown, Young
- **Georgia Writers' Project** — *Drums and Shadows*, Sea Islands corpus

The Gullah Geechee people are a living community with a federally recognized cultural heritage corridor. This material is present-tense culture, not historical artifact.

---

## Contents

| File / Folder | Purpose |
|---|---|
| [`southern-cunning-field-almanac.md`](southern-cunning-field-almanac.md) | Full design document: source hierarchy, 7×7 grid, 21-page almanac expansion, entity taxonomy, materials index, ritual mechanics, and production specs |
| [`docs/system/`](docs/system/) | Internal codex: handoff artifacts, LLM context, implementation spec, palette analysis, and shared design shell |
| [`docs/system/index.html`](docs/system/index.html) | Codex entry point — open locally for full navigation |
| [`artifacts/`](artifacts/) | Supporting materials |

---

## Internal codex

The `docs/system/` folder is the portable handoff and system-memory layer for this project.

| Artifact | Purpose |
|---|---|
| [`gosouth-handoff-context.html`](docs/system/gosouth-handoff-context.html) | Human-readable project briefing |
| [`gosouth-llm-handoff.html`](docs/system/gosouth-llm-handoff.html) | Fast-ingest model/collaborator context |
| [`gosouth-implementation-spec.html`](docs/system/gosouth-implementation-spec.html) | Route contract, tokens, required outputs |
| [`codex-palette-analysis.json`](docs/system/codex-palette-analysis.json) | Visual-reference-derived palette |
| [`consistency-review.md`](docs/system/consistency-review.md) | Final QA / context-signal notes |
| [`space-ops.html`](docs/system/space-ops.html) | Project operating manual and high-signal query patterns |

---
### How to query this project

When you use an LLM or open issues for this repo, treat it as a single system with two surfaces: the novel (Go South for Cunning) and the Southern Cunning Field Almanac.

Use these patterns to stay on‑rails:

- **For chapters (novel):**  
  “Run Ch. [N] through the Stratigraphic Crossroads. Name four pressures (two cresting, two deferred) and tell me if the bedrock holds.”

- **For Almanac entries / TTRPG rules:**  
  “Extract the ritual mechanics for [region] / [entry] into table‑ready format: Concept → When it happens → What players do → Cost → Failure mode → Provenance tier.”

- **For ethics / provenance:**  
  “Check this scene or field note for extraction or commodification. Flag any uses of Gullah Geechee or conjure that violate the Ethics of use section.”

- **For revision stress tests:**  
  “Does this change keep the door open for everybody it has gathered, or does it turn a shared door into a private weapon?”

These prompts assume the codex in `docs/system/` as source of truth and treat folklore as historical and ecological evidence, not decorative horror.

## Design system

All documents share a single token palette and shared shell with the following accent system:

```css
:root {
  --color-bg: #0f0d0b;               /* near-black swamp ground */
  --color-accent: #c6a06a;           /* bronze/gold linework */
  --color-accent-strong: #d8b37a;    /* bright gold highlight */
  --color-haint-blue: #C5DBDC;       /* pale blue-green threshold color */
  --color-success: #889b72;          /* marsh green */
  --color-warning: #b56d4f;          /* fired clay */
}
```

Supports `data-theme` variants on `<html>`: **embers** (default bronze/gold), **haint** (haint-blue forward), **marsh** (muted green).

---

## Ethics of use

This compendium was assembled from living and historical traditions belonging to specific communities. Read the [full ethics statement](southern-cunning-field-almanac.md#ethics-of-use) before adapting any material.

- Do not excerpt Gullah Geechee material outside this document's archival framing.
- Frame conjure as historically situated practice shaped by slavery, segregation, and survival — not as generic aesthetic.
- Carry attribution forward. The chain of custody is not decorative.
- Sweetgrass braids, haint-blue paint, silver dimes, bottle trees — these are not décor.

---

## Status

Working document. Open variables remain: target audience, trim size, illustration register (woodcut/cyanotype/documentary), ethics framing stance.

*The work is only worth doing if it keeps a door open for everybody it has gathered.*
