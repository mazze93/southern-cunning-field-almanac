# Changelog — canon v0.1.0 → v0.2.0

> **Date:** 2026-11-28 · **Prepared by:** Claude, on Mazze's instruction "Do the v0.2.0 update" · **Branch:** `canon/v0.2.0-resourced`
> **Rules followed:** v0.1.0 §1 status model, §2 source precedence, §11 boundaries. A status moved only where a direct artifact supports it. Nothing was declared canon; no "Requires Mazze's decision" item was resolved. `PROJECT_STATE_v0.2.0.json` validates against `v0.1.0/schemas/source-claim.schema.json` (39 claims, 0 problems).

## Counts

v0.1.0 had 9 claims. v0.2.0 keeps all 9 under the same ids and adds 30: 15 verified, 10 reported, 2 provisional, 12 open, 0 superseded.

## v0.1.0 claims whose status changed

| Claim | v0.1.0 | v0.2.0 | Source | Location |
|---|---|---|---|---|
| `novel.chapter-04.status` | reported | **verified** | ch04-the-south-branch-draft-v1.0.0.md; ch04-the-south-branch-draft-v1.1.0.md | whole file, both versions: Field Note 4.1 through Satina's three knocks at Eulah's door; Field Notes 4.1, 4.2, 4.3 |
| `almanac.word-count.current` | reported | **verified** | repo: southern-cunning-field-almanac.md | whole file; counted with `wc -w` on main at 605b9f5 |
| `platform.arc.architecture` | reported | **verified** | repo: mazze-leczzare-arc/ | README.md 'Stack'; index.html; assets/js/reader.js l.28 and l.96 fetch content/manifest.json and content/chapters/*.json; 5 CSS and 4 JS modules; workers/poll-worker.js; wrangler.toml |

## v0.1.0 claims re-sourced, status unchanged

| Claim | v0.1.0 | v0.2.0 | Source | Location |
|---|---|---|---|---|
| `novel.chapter-05.opening` | reported | **reported** | session-handoff.html (received as session-handoff_2026-05_received-2026-11-28.html) | handoff §04 Chapter Five; §08 Open Threads; §09 Pace |
| `almanac.word-count.legacy` | open | **open** | remembered project context | whole file, wc -w = 5,719; wc -w = 6,113 |
| `ttrpg.player-count` | open | **open** | conflicting rulebook and box-cover summaries | How Play Works › Setup, step 2: 'Seat the coterie. Two to five players.'; Setup step 2 (same wording; PDF created 2026-05-06 from iOS) |
| `ttrpg.card-types` | open | **open** | how-to-steal-the-moon_received-2026-11-28/card-system_v1.html; card-system_v2.html | page header 'Complete deck — 66 cards across five types'; filter bar |
| `design.field-note-contract` | reported | **reported** | session-handoff.html §02 'Field Note component' (attributed there to 'CLAUDE.md, Design System section') and §09 'Field Notes' | FN 3.1, 3.2, 3.3: Symbol, Mechanic, Cost, Source; FN 4.1–4.3: Symbol, Mechanic, Cost, Observation, annotated source line |
| `ethics.archive-complicity` | reported | **reported** | CLAUDE.md and collaborator dossier | §07 The Almanac: 'Documentation participates in the harm it describes.'; §1 Core Principles, 2 'Witness and Complicity': 'Documentation itself participates in the extraction of stories.' |

## New claims

Most of these were lines in `PROJECT_CANON.md` (the v0.1.0 column gives the status that file gave them); some are conflicts the new sources raised.

| Claim | v0.1.0 | v0.2.0 | Source | Location |
|---|---|---|---|---|
| `novel.chapter-04.canonical-draft` | — | **open** | ch04-the-south-branch-draft-v1.0.0.md; ch04-the-south-branch-draft-v1.1.0.md | — |
| `novel.chapter-04.handoff-summary` | — | **open** | session-handoff_2026-05_received-2026-11-28.html | §04 Chapter Four; §07 The Almanac 'Current damage'; §07 The Bottle 'Current state' |
| `novel.invocation.status` | reported (canon table) | **verified** | repo: mazze-leczzare-arc/content/chapters/invocation.json | — |
| `novel.chapter-01.status` | verified in project inventory (canon table) | **verified** | repo: mazze-leczzare-arc/content/chapters/ch01-waystation.json | — |
| `novel.chapter-02.status` | verified in project inventory (canon table) | **reported** | session-handoff.html §04 | — |
| `novel.chapter-03.status` | verified in project inventory (canon table) | **reported** | session-handoff.html §04 | — |
| `novel.chapter-03.field-notes` | — | **open** | session-handoff.html §04 Chapter Three; fn-3-coterie-plates_received-2026-11-28.html | — |
| `character.satina.surname` | — | **open** | see evidence | §01, §05; §3 |
| `platform.arc.subdomain` | — | **open** | canon/v0.1.0/PROJECT_CANON.md §9; session-handoff.html §03 | README.md l.4 and l.32, _headers l.6, workers/poll-worker.js l.14, wrangler.toml l.11 |
| `ttrpg.roles` | reported (canon §8) | **open** | canon/v0.1.0/PROJECT_CANON.md §8 | Setup step 3 and The Roles: Witness, Challenger, Keeper; each turn a player acts as the Mover; lower band: Witness, Challenger, Keeper (viewed directly) |
| `ttrpg.rotation` | reported (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html | Setup step 3: 'Roles rotate every three cells.'; Rotation handoff steps |
| `ttrpg.failure-modes.count` | reported (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html | The Failure Modes: Debt Inversion, Lens Rupture, Threshold Drift, Countermeasure Fatigue, Archive Backlash; cell slip codes DI LR TD CF AB |
| `ttrpg.failure-modes.names` | — | **open** | how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html | left column 'Failure Modes': Erasure, Extraction, Isolation, Distortion, Abandonment (viewed directly) |
| `ttrpg.endings` | reported (canon §8) | **reported** | canon/v0.1.0/PROJECT_CANON.md §8 | End Conditions table: Soft Win, Hard Win, Pyrrhic Win, Loss |
| `ttrpg.loss-condition` | — | **open** | how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html | End Conditions table (first option) vs Quick Reference (second option) |
| `ttrpg.repair-moves` | reported (canon §8) | **reported** | canon/v0.1.0/PROJECT_CANON.md §8 | When Failure Triggers: 'Spend to stabilize'; Countermeasure Fatigue: 'a dedicated repair action'; 'A collapsed region cannot be repaired — only mourned.' |
| `ttrpg.grid-loop` | reported (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html | The Object: 'The game is filling the grid.'; Quick Reference 'Grid full = moon stolen.' |
| `ttrpg.card-count` | provisional (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/card-system_v2.html | header and filter bar; 24+14+14+10+3+1 = 66 |
| `ttrpg.card-format` | — | **verified** | how-to-steal-the-moon_received-2026-11-28/card-system_v2.html | Production Specification › Format |
| `ttrpg.coin` | provisional (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/card-system_v1.html; card-system_v2.html | Production Specification › Custom coin |
| `ttrpg.cell-slip` | provisional (canon §8) | **verified** | how-to-steal-the-moon_received-2026-11-28/cell-slip.html | 'Physical: 72mm × 44mm · Print A4 → 15 slips per sheet' |
| `ttrpg.board` | provisional (canon §8) | **provisional** | canon/v0.1.0/PROJECT_CANON.md §8 | — |
| `almanac.regions` | — | **open** | see evidence | 21-page expansion headings; seven symbol files |
| `narrative.transmedia-grammar` | provisional (canon §5) | **provisional** | canon/v0.1.0/PROJECT_CANON.md §5 | — |
| `narrative.stratigraphic-crossroads` | — | **reported** | faulkneresque_received-2026-11-28T1910.pdf | §2 Narrative Mechanics |
| `platform.almanac-digital` | reported (canon §9, 'not yet scoped') | **reported** | almanac-pitch_received-2026-11-28.md | l.70 'The Almanac is built on Astro 6 and Cloudflare Durable Objects' |
| `design.fonts-locked` | locked (canon §10) | **reported** | session-handoff.html §02 (attributed to CLAUDE.md) | font stack Cormorant / EB Garamond; violet and silver palette; filed 'Outside the Register'; Cipher Gothic design system |
| `design.accessibility-tokens` | locked (canon §10) | **verified** | how-to-steal-the-moon_received-2026-11-28/ACCESSIBILITY-RULES-TCF.pdf | Corrected Token Additions (--rust-accessible #c4674e, --fn-cost-label #d4845a); Anti-patterns 1, 2 and 4; last updated 2026-03-29 |
| `character.cass.depiction` | — | **verified** | DEC-2026-11-28-001 (Mazze, 2026-11-28 18:59 UTC: 'Person Cass is canon') | — |
| `art.wf-06.monogram` | — | **verified** | DEC-2026-11-28-002 (Mazze, 2026-11-28 18:43 UTC) | — |

## Label corrections

- Chapters 2 and 3 were marked "Verified in project inventory" on drafts *reported* present. No draft is in the repo or the project folder, so v0.2.0 marks them **reported**.
- The contrast-failure count ("four") is dropped: the accessibility rules PDF lists more.

## Other files

- `DECISION_LOG_v0.2.0.md`: two accepted decisions added in Mazze's words, DEC-2026-11-28-001 (Cass) and DEC-2026-11-28-002 (the monogram). The July entries are unchanged and still proposed.
- `OPEN_THREADS_v0.2.0.md`: three critical items struck through with what closed them, new items added, nothing deleted.
- `COLLABORATION_ROADMAP.md`, `README.md` and the three schemas have no v0.2.0 copy; v0.1.0's stand.

## Sources

| File (project folder `go-south-for-cunning/sources/`) | sha256 | Used for |
|---|---|---|
| `session-handoff_2026-05_received-2026-11-28.html` | `cf3927674be710513f11536ba45ac6eb9c3a9ce1988f86a3d106bbda3b061147` | Ch4 summary, Ch5 opening, Field Note contract, ethics, ARC, surname |
| `ch04-the-south-branch-draft-v1.0.0.md` | `d8c00cbab62fb36a2b77011c2b1079204395efd509968d7d1ec225bfdc9b3443` | Ch4 status and content |
| `ch04-the-south-branch-draft-v1.1.0.md` | `5e30870687fd65acf4b3ff4905526f12e41320d3a308b08270ca0577b3c2a630` | Ch4 status and content, Field Notes 4.1–4.3 |
| `arc-prototype_ch05-house-that-stayed_received-2026-11-28.html` | `135f86ab1551c8d7fe3c70df17d28966ccf112e6fde9c144ffe6895375d0cc08` | Ch5 opening, FN 5.1 |
| `plate_satina-moon-thief_received-2026-11-28.dc.html` | `e11c0d6d1742457130a4004e65b826bd4258d62e1838c8683956dbc046939fc6` | surname, fonts |
| `fn-3-coterie-plates_received-2026-11-28.html` | `bf6ec2fceb64a2c087d090e0afb6c0ca7f09d4187000fa8b7a66972f7be74f85` | Ch3 Field Notes, Field Note contract |
| `almanac-pitch_received-2026-11-28.md` | `02088b649322eece3d03556467e0982699609444813b6b182d17ee235d2bbdbc` | digital Almanac platform, design system |
| `almanac-research-report_received-2026-11-28.md` | `1cbb46a543318171d58df6d4a1ac7a7bcf548a24753544b3a09157420dc82826` | regions, word counts |
| `faulkneresque_received-2026-11-28T1910.pdf` | `cab07a0cefa72d816de90fc02abce095911d93562135ebfb4053874c9bc3a704` | *The Stratigraphic Crossroads Framework*: ethics (principle 2); four pressures and strata (conflict with §5) |
| `how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.html` | `3834ddb80a466c6bfaf0a9d5010e0579546d34edd997ef1ce5aaf233cd531c30` | player count, roles, rotation, failure modes, endings, loss, repair, grid, regions |
| `how-to-steal-the-moon_received-2026-11-28/how-to-steal-the-moon.pdf` | `8ef90bb626ecae3987adc6ca4fc974ca0223e07f17d2933f9949bdd1294bf2d0` | same, PDF edition (created 2026-05-06) |
| `how-to-steal-the-moon_received-2026-11-28/card-system_v1.html` | `beffcf03c1687411f70ecde566e8c0059cd7caca24e8024277f1d38e458e9975` | card count, taxonomy, format, coin |
| `how-to-steal-the-moon_received-2026-11-28/card-system_v2.html` | `2eec41b7635a7eb4ef0df470b5d8e5ef1c2ee3478de4b08dfa6a9fc8d9065a1b` | card count, taxonomy, format, coin, regions |
| `how-to-steal-the-moon_received-2026-11-28/cell-slip.html` | `088cb74059a1faa10042dec20e605ba3d494fd9eb2328c936472a65b9ba243ab` | slip size, failure codes, text size (`cellslip.html` is byte-identical) |
| `how-to-steal-the-moon_received-2026-11-28/ACCESSIBILITY-RULES-TCF.pdf` | `5c5f8fb089bd2eb18c7bb39d12b6b8ec1926b94e5d0328bb6bdd5140de57f09a` | accessibility tokens, failure list |
| `how-to-steal-the-moon_received-2026-11-28/field-almanac-plate001.jpeg` | `cd5d43c28652b297a836a7c1e376ed44c16741840cddc4329d579748883af7cf` | plate GSC-001, viewed directly: roles, failure-mode names, footnote 4 |
| `images_received-2026-11-28T1827/08_IMG_0551.jpeg` | `74981c3279635401b57117336b5e911363dc84432befc280b41cad1036060df3` | viewed directly: surname |
| `images_received-2026-11-28T1827/06_IMG_2478.png` | `43ad72eb3a5fadbe7dcfd9ec663bf83bac75cd5dddb001aafd367249ab17596d` | viewed directly: monogram (DEC-2026-11-28-002) |

Repository files are cited at main `605b9f5`: `southern-cunning-field-almanac.md`, `mazze-leczzare-arc/` (README, `assets/js/reader.js`, `content/chapters/*.json`, `content/almanac/field-notes.json`, `content/art/gallery.json`, `_headers`, `workers/poll-worker.js`, `wrangler.toml`), `docs/system/space-ops.md`, `artifacts/symbols/`.

Secondary, not read first-hand for this version: `go-south-for-cunning/status-map_v1.1.0_2026-11-28.md` (its report of claude.ai project notes giving "Sandelaar" as confirmed, and a Drive draft spelling "Sandivestan").
