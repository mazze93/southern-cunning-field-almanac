# docs/research

Research sources for the Almanac, kept with their provenance.

| File | What it is |
|---|---|
| [`sources/almanac-research-report_received-2026-11-28.md`](sources/almanac-research-report_received-2026-11-28.md) | The research report exactly as received on 2026-11-28, byte for byte. SHA-256 `1cbb46a543318171d58df6d4a1ac7a7bcf548a24753544b3a09157420dc82826`. Still carries the research tool's citation, entity and image-placeholder markers. Do not edit; it is the record. |
| [`almanac-research-report_v1.0.0.md`](almanac-research-report_v1.0.0.md) | The same report with that tool residue stripped mechanically. Frontmatter lists every change and keeps the author/year notes the entity tags held. Prose, grid cells and ritual text are unchanged. |
| [`almanac-research-report_v1.0.0.rendered.html`](almanac-research-report_v1.0.0.rendered.html) | v1.0.0 rendered as one self-contained HTML page in the design of plate GSC-001 (cover art): soot ground, engraved gold caps, rust failure rings, dusty-blue foliage. Generated, not hand-edited; text verified identical to v1.0.0 word for word. |
| [`almanac-research-report_v1.0.0.rendered-v1.1.0.html`](almanac-research-report_v1.0.0.rendered-v1.1.0.html) | Page v1.1.0 of the same render: each of the seven regions in the 21-page almanac expansion opens and closes (closed on load, Open all / Close all, every region opens for printing). Same report text, verified word for word; the v1.0.0 page is kept unchanged beside it. |

## Rules for this folder

- Originals go in `sources/` with a `_received-YYYY-MM-DD` suffix and are never edited.
- Cleaned or revised copies sit beside them with a semantic version in the name. A new revision is a new file; earlier versions stay.
- Open questions about content (canon, design direction, dates) are raised in the PR or an issue, not silently fixed in a cleaned copy.

## Relation to the main design document

`southern-cunning-field-almanac.md` at the repo root (last changed 2026-06-12) is this same report plus an opening framing paragraph and the "Ethics of Use" section, with extra blank lines. It still carries the same tool residue. It has not been changed here.

## Tools

`tools/strip_research_residue.py` and `tools/verify_residue_only.py` are the scripts that produced and checked v1.0.0. They can be run the same way on the root design doc if you choose to clean it.


### Rendering

`tools/render/` builds the HTML page. Run from that folder:

```sh
python3 -I contrast.py                     # token contrast audit, exits 1 on any failure
python3 -I build_report_html.py ../../almanac-research-report_v1.0.0.md ../../almanac-research-report_vX.Y.Z.rendered.html
python3 -I verify_render_text.py ../../almanac-research-report_v1.0.0.md ../../almanac-research-report_vX.Y.Z.rendered.html
# page v1.1.0, regions that open and close:
python3 -I build_report_html.py ../../almanac-research-report_v1.0.0.md ../../almanac-research-report_v1.0.0.rendered-vX.Y.Z.html --regions
```

- `report.css` holds the token block (colors sampled from the plate, then lifted to pass WCAG AA) and all styles.
- `build_report_html.py` refuses to build if any token pair fails contrast, and refuses to overwrite an existing rendered file.
- `verify_render_text.py` compares every word of the Markdown body with the page text and exits 1 on any difference.
- `--regions` adds `report-regions.css` and `regions.js` (no innerHTML; it only sets `hidden` and `open`). Without the flag the build is the v1.0.0 page byte for byte.
