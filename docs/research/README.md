# docs/research

Research sources for the Almanac, kept with their provenance.

| File | What it is |
|---|---|
| [`sources/almanac-research-report_received-2026-11-28.md`](sources/almanac-research-report_received-2026-11-28.md) | The research report exactly as received on 2026-11-28, byte for byte. SHA-256 `1cbb46a543318171d58df6d4a1ac7a7bcf548a24753544b3a09157420dc82826`. Still carries the research tool's citation, entity and image-placeholder markers. Do not edit; it is the record. |
| [`almanac-research-report_v1.0.0.md`](almanac-research-report_v1.0.0.md) | The same report with that tool residue stripped mechanically. Frontmatter lists every change and keeps the author/year notes the entity tags held. Prose, grid cells and ritual text are unchanged. |

## Rules for this folder

- Originals go in `sources/` with a `_received-YYYY-MM-DD` suffix and are never edited.
- Cleaned or revised copies sit beside them with a semantic version in the name. A new revision is a new file; earlier versions stay.
- Open questions about content (canon, design direction, dates) are raised in the PR or an issue, not silently fixed in a cleaned copy.

## Relation to the main design document

`southern-cunning-field-almanac.md` at the repo root (last changed 2026-06-12) is this same report plus an opening framing paragraph and the "Ethics of Use" section, with extra blank lines. It still carries the same tool residue. It has not been changed here.

## Tools

`tools/strip_research_residue.py` and `tools/verify_residue_only.py` are the scripts that produced and checked v1.0.0. They can be run the same way on the root design doc if you choose to clean it.
