---
title: "The Southern Cunning Field Almanac: research report"
version: 1.0.0
source_file: docs/research/sources/almanac-research-report_received-2026-11-28.md
source_sha256: 1cbb46a543318171d58df6d4a1ac7a7bcf548a24753544b3a09157420dc82826
received: 2026-11-28
cleaned: 2026-11-28
cleaned_by: Claude, mechanical residue strip; prose unchanged
status: working-document
tags: [almanac, research, 7x7-grid, entity-taxonomy, materials-index, provenance, cleaned]
cleaning_notes:
  - "Removed 117 cite tokens (research-tool citation markers, U+E200..U+E201 delimited)."
  - "Replaced 36 entity tags: books as *Title*, organizations/places/people as plain Name."
  - "Replaced 2 image_group placeholders with HTML comments that keep their query lists."
  - "Closed 6 unbalanced ** bold runs on lines 42, 43, 45, 46, 47 (x2) of the source, after the entity name, matching the pattern on lines 33-39."
  - "No prose, grid cell, ritual text or reference wording changed. Open questions are in the PR, not fixed here."
entity_metadata_removed:  # third field of each entity tag; kept here because the cleaned text shows only the name
  - {type: book, name: "Mules and Men", note: "Hurston 1935"}
  - {type: book, name: "Drums and Shadows", note: "Georgia writers project 1940"}
  - {type: book, name: "Gumbo Ya-Ya", note: "louisiana writers project 1945"}
  - {type: book, name: "Black Magic", note: "Chireau 2003"}
  - {type: book, name: "Mojo Workin'", note: "Hazzard-donald 2012"}
  - {type: book, name: "Conjure in African American Society", note: "Anderson 2005"}
  - {type: book, name: "Folk Beliefs of the Southern Negro", note: "Puckett 1926"}
  - {type: book, name: "Slave Religion", note: "Raboteau 1978"}
  - {type: book, name: "Rituals of Resistance", note: "Young 2007"}
  - {type: book, name: "African-Atlantic Cultures and the South Carolina Lowcountry", note: "Brown 2012"}
  - {type: book, name: "Witches, Ghosts, and Signs", note: "Gainer 1975"}
  - {type: book, name: "Folk Medicine in Southern Appalachia", note: "Cavender 2003"}
  - {type: organization, name: "National Park Service", note: "us federal agency"}
  - {type: organization, name: "Louisiana Folklife Program", note: "Baton Rouge, LA, US"}
  - {type: point_of_interest, name: "Okefenokee Swamp", note: "Georgia and Florida, US"}
  - {type: point_of_interest, name: "Great Dismal Swamp", note: "Virginia and North Carolina, US"}
  - {type: organization, name: "Library of Congress", note: "Washington, DC, US"}
  - {type: people, name: "John A. Lomax", note: "american folklorist"}
  - {type: book, name: "The Gullah People and Their African Heritage", note: "Pollitzer 2005"}
  - {type: book, name: "Africanisms in the Gullah Dialect", note: "Turner 1949"}
  - {type: organization, name: "Gullah Geechee Cultural Heritage Corridor Commission", note: "Johns Island, SC, US"}
  - {type: organization, name: "U.S. Fish and Wildlife Service", note: "Washington, DC, US"}
  - {type: organization, name: "National Hurricane Center", note: "Miami, FL, US"}
  - {type: organization, name: "National Oceanic and Atmospheric Administration", note: "Washington, DC, US"}
---
# The Southern Cunning Field Almanac

## Executive summary

This report designs a **source-grounded, visually rich, grimoire-style almanac** for worldbuilding that is explicitly rooted in **documented Southern folklore**—with regional fidelity across Appalachia, the Piedmont, the Lowcountry, the bayous, and the Everglades—and with a methodology that treats folklore as **historical, ecological, and cultural evidence**, not interchangeable “spooky vibes.” The recommended core canon centers on primary field collections and ethnographies: **Library of Congress** WPA-era holdings (including the **Born in Slavery** ex–slave narratives and the **Florida Folklife from WPA** collection), Zora Neale Hurston’s fieldwork in Florida and New Orleans, and region-specific compilations like **Georgia Writers’ Project** coastal lore and **Louisiana Writers’ Project** folklore anthologies.

Two scholarly pillars are non-negotiable to keep the compendium legitimate rather than “occult pastiche”: (1) **African American conjure/hoodoo scholarship** that explains conjure as historically situated practice rather than aesthetic (notably work by **Yvonne P. Chireau**, **Katrina Hazzard-Donald**, and **Jeffrey E. Anderson**), and (2) **Lowcountry African-Atlantic religion scholarship** (notably **Ras Michael Brown** and **Jason R. Young**) that situates spiritual landscape, cosmology, and material culture (e.g., minkisi/conjure bundles) in the Atlantic world and slavery-era resistance.

Deliverables included below:
- A rigorously structured **777-style system** presented as (1) a compact 7×7 index table and (2) a **21-page expansion** (three thematic spreads per row) suitable for direct layout into a visual almanac.
- A **taxonomy of entities** (origins, behaviors, thresholds, mechanics) plus a relationship diagram and a ritual-calendar timeline (Mermaid).
- A **materials index** (plants/minerals/artifacts) with sourcing cautions and ethical notes, including conservation- and law-aware guidance for vulnerable botanicals (e.g., American ginseng).
- A set of **ritual mechanics templates** with failure modes and narrative consequences.
- **Layout specs** for a printable poster and a digital interactive “codex,” including typography, asset lists, and alt-text guidance.

Open variables remain (by design): target audience age/genre rating, finished trim size and binding, illustration style (woodcut, cyanotype, documentary photo-collage, etc.), and whether the compendium is presented as an in-world artifact (diegetic) or as player/reader-facing reference (out-of-world).  

## Source canon and research strategy

### Source hierarchy and why it matters

A credible Southern folklore grimoire needs **provenance discipline**: you are not just collecting motifs; you are tracking who recorded them, under what conditions, and with what distortions.

**Tier one primary sources**
- **WPA / Federal Writers’ Project primary archives**, especially:
  - **Born in Slavery**: more than 2,300 interviews and hundreds of photographs; the project’s own essays document known limitations and biases.  
  - **Florida Folklife from the WPA Collections**: combines sound recordings and manuscripts from multiple WPA-affiliated efforts; LOC provides rights/access expectations and an explicit respect note for documented communities.  
- Zora Neale Hurston’s fieldwork text ***Mules and Men*** (Florida and New Orleans), valuable as both folklore record and a case study in ethnographic voice.  
- ***Drums and Shadows***, compiled under the Georgia Writers’ Project and later reissued with scholarly framing; a key Lowcountry/Sea Islands corpus for tales, beliefs, sacred geographies, and protective practices.  
- ***Gumbo Ya-Ya***, a Louisiana Writers’ Project anthology useful for bayou/river folklore mapping (with careful editorial caveats).  

**Tier two scholarly synthesis (academic presses)**
- ***Black Magic*** (conjure as religion/magic continuum, historically situated).  
- ***Mojo Workin'*** (hoodoo as system with regional clusters and later commodification).  
- ***Conjure in African American Society*** (historical arc from slavery-era client practices to modern commerce).  
- ***Folk Beliefs of the Southern Negro*** (early, massive compendium; use with critical lens).  
- ***Slave Religion*** (foundational framework for “invisible institution” religious life under slavery).  
- ***Rituals of Resistance*** (Kongo–Lowcountry links; conjure bags/minkisi; burial and water ritual).  
- ***African-Atlantic Cultures and the South Carolina Lowcountry*** (spiritual landscape; simbi/nature spirits; long continuity).  

**Tier three region-focused fieldwork and folklife documentation**
- ***Witches, Ghosts, and Signs*** (Southern Appalachian folklore; later edition via WVU Press).  
- ***Folk Medicine in Southern Appalachia*** (medical anthropology + folk practice; includes botanicals appendix).  
- **Smithsonian folklife coverage** of Appalachian “granny” traditions (useful as curated, public-facing synthesis anchored in field contexts).  
- Lowcountry cultural institutions and official corridor framing, notably the **National Park Service** description of the Gullah Geechee corridor’s purpose and geography.  
- Louisiana state folklife infrastructure via the **Louisiana Folklife Program** (fieldwork checklists, contracts, archiving practices).  
- Swamp/bog regional documentation, including **Okefenokee Swamp** folklife summaries from state encyclopedia/archives and **Great Dismal Swamp** maroon history context via NPS articles.  

<!-- image_group placeholder from the research tool, removed in v1.0.0. layout=carousel, aspect_ratio=16:9, num_per_query=1. Queries: Okefenokee Swamp cypress moonlight; Lowcountry haint blue porch ceiling; Atchafalaya Basin cypress swamp morning fog; Appalachian hollow cabin fog -->

### Provenance red flags to treat as “annotations,” not foundations

- **Dialect transcription** in WPA records is explicitly shaped by non-phonetic writers operating within racialized stereotypes; LOC recommends reading these as historical documents of mediation, not transparent audio capture.  
- The race of interviewer measurably changes reported valence and detail (e.g., differences in reported food quality and expressed attitudes toward enslavers). Your compendium should encode this as **in-world “lens drift”**: the same entity looks different depending on who is speaking and who is recording.  
- Commercial “hoodoo” publishing often collapses distinct traditions (Gullah, African American conjure, Appalachian folk healing) into a single market style; your design should actively resist that flattening by locking each chapter/spread to documented geography and community context.  

## Provenance and cultural sensitivity protocols

A Southern folklore grimoire can be reverent or exploitative depending on **how it frames ownership, secrecy, and commodification**. The compendium should include a **front-matter “Ethics of Use”** page that reads like archival handling guidance, not fandom rules.

### Cultural boundaries to honor in-world and out-of-world

- **Gullah Geechee culture** is federally recognized as a protected heritage corridor spanning coastal areas of NC/SC/GA/FL; this is a living culture with ongoing land and cultural preservation needs. Present it as present-tense, not “vanished magic.”  
- **African American conjure/hoodoo** should be framed as historically situated practice shaped by slavery, segregation, and community survival, not as generic “Southern witchcraft.” Scholarly treatments explicitly trace conjure’s evolving forms and meanings rather than treating it as aesthetic.  
- **Indigenous Florida** materials (including Everglades-connected lifeways and stories) should preferentially be sourced from tribal and tribal-office publications or official tribal pages. Example: the Seminole Tribe’s own “legends” framing emphasizes harmony with nature and campfire transmission; treat these as community narratives, not “monsters for loot tables.”  

### Practical sensitivity mechanisms to bake into the compendium format

- **Attribution tags per spread**: every spread should carry a small footer line like “Collected/attested in…” and “Recorded by…” (or “Composite, inspired by…” when you synthesize). This is an archival move: it keeps the work honest about what is documented versus invented. The LOC itself emphasizes citation/credit lines and respectful approach to documented communities.  
- **Lens annotation**: Borrow LOC’s explicit warnings about mediation and stereotype, but convert them into an in-world device: scribal marginalia, “editor’s note,” “field recorder’s uncertainty,” “variant spellings,” and “redacted names.” This mirrors LOC guidance to try variant spellings and recognize OCR/legibility issues.  
- **No private “how-to harm”**: Even when composing ritual templates, frame them as **narrative mechanics** and **symbolic procedures** rather than actionable instructions for coercion. Scholarly conjure texts cover both healing and harming; your worldbuilding can acknowledge that ethically without providing “do-this-to-someone” recipes.  
- **Fieldwork ethics model**: The Louisiana folklife program provides concrete planning tools (contracts, checklists, archiving guidance). Mirror that: include “consent ledger,” “usage rights,” and “community review” pages in your grimoire’s appendix.  

## The 777 grid and the almanac expansion

### The 777 grid index table

This is the “poster-ready” **index** version—short phrases that act as wayfinding keys. The 21-page expansion that follows is the “book-readable” version.

Columns: Symbol • Relic • Ritual • Entity • Threshold • Exchange • Protection

| Region row (worldbuilding strata) | Symbol | Relic | Ritual | Entity | Threshold | Exchange | Protection |
|---|---|---|---|---|---|---|---|
| Appalachia | Bone-white dogwood | Root bundle | Psalm-laced curing | Granny / faith-healer | Porch & hearth | Labor for remedy | Iron, salt, smoke |
| Piedmont | Red clay handprint | Brick shard | Work-song binding | The Mill Ledger | Rail cut & churchyard | Wages as debt | Chalk, blue paint |
| Bogs & blackwater | Fog spiral | Cypress knee | Silence vow | Maroon lantern | Canal, causeway | Freedom cost | Moss veil, firefly |
| Lowcountry | Indigo wash | Sweetgrass braid | Waterline petition | Haint / rider | Haint-blue ceiling | Offerings & lineage | Blue, rice, sifting |
| Bayous | River knot | Bottle tree | Feast & fasting | Loup-garou echo | Levee, pirogue dock | Luck vs flood | Salt, bells, ash |
| Everglades | Sawgrass crown | Shell charm | Wet-season pact | Storm watcher | Tree island edge | Survival knowledge | Mosquito net glyph |
| Crossroads lines | Four-way X | Dime & string | Roadside divination | Bargainer | Crossroads | Talent for time | Naming & refusal |

Index rationale: Appalachian folk healing and “granny” traditions are treated as community care systems (anthropology + Smithsonian synthesis). Lowcountry entries emphasize living corridor context and Sea Islands documentation. Bayou/Delta entries use Louisiana WPA anthology + state folklife infrastructure to avoid flattening into “New Orleans clichés.” Everglades entries prioritize LOC Florida WPA collections and tribal materials.

### The 21-page almanac expansion

Format note: each “page” below is written as a **single spread spec**. In layout, treat each spread as a left/right page pair with (a) dense illustrated cards and (b) marginal field notes. Open variables for final art direction appear after the spreads.

Each cell includes: **Symbol • Relic • Ritual steps • Seasonal/astral dates • Cost/exchange • Resonances • Countermeasures • Narrative hooks • Visual icon suggestions.**

#### Appalachia spreads

**Appalachia — Green season spread**  
Symbol: dogwood bloom as “first clean light”; Relic: foxfire-glow lichen jar (sealed, never opened); Ritual: (1) porch threshold swept outward, (2) three spoken lines (psalm cadence), (3) herb bundle hung above stove; Dates: first new moon after vernal equinox; Cost: healer takes the patient’s “bad luck” into their own sleep for three nights; Resonances: community memory, kinship obligation; Countermeasures: iron nail above lintel, salt at four corners; Hook: the granny stops dreaming—meaning someone diverted the cost elsewhere; Icon: chalk-white petals, cracked woodgrain, smoke texture, muted pewter accents.  

Relic cell: Symbol: “root as witness”; Relic: ginseng-shaped “walking root” charm (wood or clay, not actual wild ginseng); Ritual: (1) carve a wish-name into substitute root token, (2) rinse in running water, (3) keep in pocket until the wish is paid; Dates: waxing moon in spring; Cost: a favor owed—must be repaid before harvest moon; Resonances: vitality, persistence; Countermeasures: refusal rite—return token to river; Hook: a counterfeit root token circulates, accruing debt interest; Icon: manikin-root silhouette, river-line motif, green-gold patina.  

Entity cell: Symbol: “granny as archivist”; Relic: ledger of cures written in recipes + scripture; Ritual: (1) confession of symptom, (2) naming of cause, (3) remedy with prayer cadence; Dates: any time, but strongest at dawn; Cost: the healer must keep one secret they learn; Resonances: knowledge transmission, distrust of outside institutions; Countermeasures: community witness to prevent monopolization; Hook: the ledger pages go blank when removed from the holler; Icon: ink stains, family-photo frames, pressed leaves.  

Threshold cell: Symbol: porch as “thin place”; Relic: rocker-stopper wedge; Ritual: (1) stop all rocking chairs at nightfall, (2) turn shoes toward door to “point luck out,” (3) close mirror cloth; Dates: dusk; Cost: small inconvenience preventing larger harm; Resonances: domestic apotropaics; Countermeasures: broom across threshold; Hook: something rocks with no wind; Icon: porch-board geometry, pale-blue edge highlight, shadowed negative space.  

Exchange cell: Symbol: “work for cure”; Relic: handwoven cloth bandage; Ritual: (1) patient must contribute labor (chop wood, mend fence), (2) healer gives cure; Dates: Saturdays (community repair rhythm); Cost: dignity + effort; Resonances: mutual aid; Countermeasures: refusal becomes “curse by neglect”; Hook: a wealthy outsider tries to pay cash and the cure fails; Icon: rope fibers, callused-hand prints.  

Protection cell: Symbol: “iron remembers”; Relic: horseshoe/iron tool above door; Ritual: (1) touch iron on entry, (2) speak your own name to anchor; Dates: any; Cost: small daily ritual; Resonances: grounding; Countermeasures: if iron rusts through, protection flips to invitation; Hook: the iron is stolen; Icon: rust gradients, pitted metal macro texture.  

**Appalachia — Storm season spread**  
Symbol: thunder as judgment; Relic: lightning-splintered branch; Ritual: (1) place splinter in jar, (2) seal with beeswax, (3) bury at property edge; Dates: first thunderstorm after summer solstice; Cost: you give up a lie (publicly); Resonances: truth forced by weather; Countermeasures: confession rite; Hook: storm-splinters sold as charms create a black market; Icon: marbled storm cloud ink wash, electric hairline strokes.  

**Appalachia — Long night spread**  
Symbol: smoke column as “winter prayer”; Relic: coal shard in cloth; Ritual: (1) sit with elders, (2) speak ancestor names, (3) place coal on mantel; Dates: winter solstice + nearest new moon; Cost: grief resurfacing; Resonances: memory heat; Countermeasures: communal meal; Hook: a name cannot be spoken without the room icing; Icon: soot, vellum, candle drip.  

#### Piedmont spreads

**Piedmont — Seed and clay spread**  
Symbol: red clay fingerprint = “binding to place”; Relic: brick shard from demolished mill/home; Ritual: (1) press thumbprint in clay, (2) bake into token, (3) exchange between kin to mark mutual protection; Dates: vernal equinox; Cost: obligation—token can be “called in”; Resonances: land change, dispossession; Countermeasures: break token only with witness; Hook: a developer finds a cache of tokens and wakes old claims; Icon: terracotta palette, textile loom patterns, ledger-paper overlays.  

**Piedmont — Heat and railcut spread**  
Symbol: rail lines as spirit highways; Relic: rusted spike (fictional stand-in); Ritual: (1) place spike at crossroads of two paths, (2) speak destination you refuse, (3) walk home without looking back; Dates: waxing moon; Cost: you lose a shortcut forever; Resonances: migration, labor; Countermeasures: naming the refusal; Hook: a town’s “refused place” grows hungry; Icon: parallel linework, rust + black lacquer.  

**Piedmont — Smoke and frost spread**  
Symbol: churchyard frost as “thin writing”; Relic: hymnal margin notes; Ritual: (1) write a protective phrase in invisible ink (milk or lemon in-world; in reality: fictional), (2) reveal with candle warmth; Dates: first frost; Cost: one truth you can never write again; Resonances: scripture as technology; Countermeasures: burn the page to release; Hook: the revealed words are not yours; Icon: frost fractals, serif type, wax seal stamps.  

#### Bogs and blackwater spreads

**Bogs & blackwater — Fog and pollen spread**  
Symbol: fog spiral = “memory without edges”; Relic: cypress knee “anchor”; Ritual: (1) carry the knee in silence, (2) set it at canal edge, (3) leave a bowl of water; Dates: dawn, fog days; Cost: vow of silence until noon; Resonances: hidden routes, maroon survival; Countermeasures: break vow only to warn; Hook: someone speaks too soon and draws attention; Icon: monochrome swamp palette, waterline gradients, scratched map overlays.  

**Bogs & blackwater — Mosquito and heat spread**  
Symbol: mosquito net as sacred geometry; Relic: net patched with family cloth; Ritual: (1) mend net with ancestor thread, (2) hang above bed, (3) recite names as “stitches”; Dates: summer new moons; Cost: insomnia for one night; Resonances: protection, endurance; Countermeasures: saltwater wash at door; Hook: a rider can’t enter but leaves messages in the net; Icon: lace textures, beadwork dots, negative-space silhouettes.  

**Bogs & blackwater — Still water winter spread**  
Symbol: blackwater mirror; Relic: lantern glass; Ritual: (1) extinguish all lights, (2) relight one lantern, (3) promise never to sell another’s name; Dates: winter solstice; Cost: economic sacrifice; Resonances: freedom economies; Countermeasures: communal oath; Hook: someone breaks the oath and the swamp “records” it; Icon: glass glare highlights, deep blacks, hand-lettered warnings.  

#### Lowcountry and Sea Islands spreads

**Lowcountry — Indigo and river spread**  
Symbol: indigo as “blue barrier”; Relic: haint-blue paint chip kept in a tin; Ritual: (1) repaint a small threshold line, (2) speak a protection for those inside, (3) do not boast about it; Dates: spring + waxing moon; Cost: humility (protection fails under performance); Resonances: home protection, spiritual boundary; Countermeasures: secrecy; Hook: an influencer posts “how to do it” and a neighborhood’s wards weaken; Icon: haint-blue gradient, indigo stains, sea-salt crystal texture.  

Entity cell: Symbol: “haint as leftover”; Relic: small rice bundle; Ritual: (1) place rice at window base, (2) ask the dead to pass by, (3) open a path “out”; Dates: dusk; Cost: ongoing offerings; Resonances: ancestor relationship; Countermeasures: water imagery + blue; Hook: the haint refuses the offered path; Icon: rice-grain micro-pattern, tidal marks, thin white linework.  

Rider cell: Symbol: breath theft; Relic: sieve/strainer charm (in-world); Ritual: (1) hang sieve near bed, (2) place broom at door, (3) sleep with a naming phrase under pillow; Dates: dark moon; Cost: vigilance; Resonances: sleep vulnerability, cultural memory; Countermeasures: counting traps; Hook: the rider learns to count faster; Icon: perforated patterns, red-vein motif kept abstract (avoid sensational gore), moon-black background.  

**Lowcountry — Hurricane and salt spread**  
Symbol: storm surge as ancestral tide; Relic: bottle tree shard (blue glass); Ritual: (1) hang bottles at dawn after storm, (2) never take credit for calm, (3) pour a libation at the yard edge (in-world gesture); Dates: hurricane season (June 1–Nov 30), strongest near late-summer peak; Cost: gratitude obligation; Resonances: Kongo-derived apotropaics in diaspora landscapes; Countermeasures: dawn sunlight “clears” captured harm; Hook: bottles fill with voices; Icon: blue glass refraction, wind-sketched grasses, salt bloom.  

**Lowcountry — Winter wind spread**  
Symbol: sweetgrass braid as “binding without knots”; Relic: woven coil; Ritual: (1) braid while telling a family story, (2) hang near door, (3) replace annually; Dates: winter solstice + first full moon; Cost: time + story truth; Resonances: craft as protection; Countermeasures: if braid breaks, someone lied in the telling; Hook: an outsider buys a braid and breaks a household’s narrative chain; Icon: straw textures, coil spirals, warm sand palette.  

#### Bayous and delta spreads

**Bayous — Carnival and ash spread**  
Symbol: mask = “authorized doubling”; Relic: ash vial from communal fire; Ritual: (1) write a grievance (in-world), (2) burn it, (3) wear a mask while making amends; Dates: variable (open variable: festival calendar); Cost: public humility; Resonances: communal release, social repair; Countermeasures: refusal to unmask = curse seed; Hook: someone keeps the mask on too long; Icon: black lace over swamp green, gold thread accents, soot smudges.  

**Bayous — High water spread**  
Symbol: river knot; Relic: pirogue plank fragment; Ritual: (1) tie a “flood knot” and name what must not be taken, (2) place knot above waterline, (3) feed the household first; Dates: spring floods (open variable by watershed); Cost: the knot-holder must stay behind; Resonances: sacrifice, rescue ethics; Countermeasures: shared food stores; Hook: the knot is cut by a stranger; Icon: rope fibers, water stains, contour-map overlays.  

**Bayous — Storm and salt spread**  
Symbol: levee line as “spell line”; Relic: salt-brick (symbolic); Ritual: (1) lay salt in a line with a bell at each end, (2) ring bells once, (3) do not speak the storm’s name; Dates: hurricane season (June 1–Nov 30); Cost: silence; Resonances: naming as invitation; Countermeasures: refusal of spectacle; Hook: a radio host names the storm obsessively and draws it inland; Icon: salt crystals, bell silhouettes, dark teal palette.  

#### Everglades spreads

**Everglades — Dry season spread**  
Symbol: tree island crown; Relic: shell charm with etched spiral; Ritual: (1) sit at the edge of water, (2) listen until birds resume, (3) speak one lesson for living in balance; Dates: dry season window (open variable); Cost: patience; Resonances: harmony with nature; Countermeasures: do not take more than you can carry; Hook: silence doesn’t break—meaning something is watching; Icon: sawgrass silhouettes, shell nacre texture, sun-bleached palette.  

**Everglades — Wet season spread**  
Symbol: rain curtain; Relic: mosquito-net square as “ward cloth”; Ritual: (1) stitch a net square with three symbols (water, wind, home), (2) hang near sleeping place, (3) renew after each big storm; Dates: wet season (open variable); Cost: constant upkeep; Resonances: endurance; Countermeasures: repair culture; Hook: someone stops mending and the “net” becomes a map for intrusions; Icon: grid overlays, raindrop speckle, high-humidity blur.  

**Everglades — Lightning shoulder spread**  
Symbol: lightning as messenger; Relic: charred palmetto fiber; Ritual: (1) bury fiber at boundary, (2) mark with three stones, (3) never step over boundary angry; Dates: summer storms; Cost: anger discipline; Resonances: weather as moral feedback; Countermeasures: boundary stones; Hook: lightning strikes where no one stepped—suggesting unseen trespass; Icon: scorched edges, neon-thin lightning lines over dark greens.  

#### Crossroads and migration-line spreads

**Crossroads — Road season spread**  
Symbol: X = “choice made physical”; Relic: silver dime token; Ritual: (1) place dime at crossroads, (2) ask for a path, (3) leave without bargaining; Dates: any, but strongest at dusk; Cost: you can’t ask twice; Resonances: crossroads as contact zone (including Kongo cosmogram influence in hoodoo contexts); Countermeasures: refusal to negotiate; Hook: the dime returns to your pocket anyway; Icon: intersecting line sigil, silver glint, dust textures.  

**Crossroads — Blues myth spread**  
Symbol: tuned string; Relic: cane-top knob (in-world); Ritual: (1) play one imperfect note, (2) admit what you want, (3) accept a limitation instead of a bargain; Dates: new moon; Cost: mastery traded for obsession (narrative cost); Resonances: scholarship notes how crossroads mythology is romanticized and contested; treat it as evolving story-power rather than “confirmed event.” Countermeasures: community grounding; Hook: the character becomes famous but can’t sleep; Icon: string vibration lines, sepia photo collage, handwritten marginalia.  

**Crossroads — Winter homecoming spread**  
Symbol: doorstep chalk mark; Relic: family name list; Ritual: (1) write names of those you claim, (2) invite the living first, (3) set a bowl of water outside for the dead (in-world); Dates: winter solstice; Cost: you must reconcile with one living person; Resonances: ancestor presence; Countermeasures: reconciliation as ward; Hook: someone refuses reconciliation and the dead arrive early; Icon: chalk dust, bowl reflection, candlelight.  

### Open variables to finalize before production

- Audience: tabletop RPG reference, novel-world bible, museum-like artbook, classroom-friendly folklife reader, or hybrid.  
- Canon stance: strict regional historicity vs. mythic synthesis.  
- Visual register: documentary-photo collage vs. woodcut/linocut vs. cyanotype vs. ink diagrammatics.  
- Print object: stitched signatures vs. perfect bound; trim size; paper stock (uncoated vs. textured).  
- Ethics stance: “field guide” framing vs. “archival facsimile” framing (recommended).  

## Entities, materials, and ritual mechanics

### Taxonomy of entities

This bestiary is built as **mechanics-first** (how they behave) and **provenance-aware** (where the motif is documented and what it might symbolize). It deliberately avoids treating living community beliefs as “game monsters” by using tone cues and constraints.

**Residuals (Haints / echoes)**  
Origin: unresolved death, displacement, broken vows; Behavior: looped actions, environmental changes; Thresholds: porches, doorframes, waterlines; Mechanics: weaken when given an “exit path,” strengthen under attention loops; Narrative consequence: hauntings intensify when communities deny history. Lowcountry corridor framing and coastal folklore collections support the idea of place-bound memory and protective household practices.  

**Riders (night-pressers / boo hag complex)**  
Origin: Gullah Geechee folklore as a culturally specific form of the “hag” nocturnal assault motif; Behavior: drains breath/energy during sleep; Thresholds: bedroom, window cracks, unprotected ceilings; Mechanics: distracted by counting/reading traps; Failure mode: becomes adaptive over generations. Educational media and regional storytelling treatments document the boo hag as Gullah Geechee folklore motif; present it as culturally situated and symbolic, not sensational gore.  

**Bargainers (crossroads intelligences)**  
Origin: crossroads as contact zone; in African Atlantic contexts, crossroads symbolism is often discussed alongside Kongo cosmogram influence in hoodoo material culture; Behavior: offers “paths,” not miracles; Thresholds: literal crossroads, rail junctions, bridge splits; Mechanics: cannot lie but can reduce truth through omission; Cost: binds time, obsession, or naming rights; Scholarly discussion around blues crossroads myth emphasizes myth-making and romanticization—use that as an in-world mechanic (stories create power).  

**Guardians (waters/woods keepers)**  
Origin: spiritual landscape traditions and nature-spirit lexicons described in Lowcountry African-Atlantic scholarship; Behavior: enforces balance, punishes extraction; Thresholds: riverbanks, springs, tree islands; Mechanics: responds to offerings framed as respect rather than bribery.  

**Collectives (the Quiet Choir / the Unnamed Dead)**  
Origin: enslavement, maroon histories, and layered burial landscapes; Behavior: pressure gradients (silence, bird absence, dream convergence); Thresholds: bog interiors, old roads, grave margins; Mechanics: amplifies when land is altered without consent (development, dredging, road cuts). Maroon histories in swamp landscapes justify treating bogs as refuge + archive, not just scenery.  

### Mermaid diagram of entity relationships

```mermaid
flowchart TD
  Land[Land as Archive] --> Residue[Residue / Imprint]
  Attention[Attention / Retelling] --> Residue
  Residue --> Haints[Residuals: Haints]
  Residue --> Choir[Collectives: Quiet Choir]
  Thresholds[Threshold Ecology] --> Bargainers[Bargainers: Crossroads]
  Thresholds --> Riders[Riders: Night-pressers]
  Waterline[Waterline / Blue boundary] --> Haints
  Waterline --> Guardians[Guardians: Waters/Woods]
  Trade[Exchange / Debt] --> Bargainers
  Trade --> Riders
  Craft[Material culture: bottles, paint, bundles] --> Protections[Protections / Wards]
  Protections --> Haints
  Protections --> Riders
  History[Slavery, migration, labor] --> Residue
  History --> Choir
```

This diagram encodes the report’s core design inference: entities are **not separate species**; they are emergent patterns shaped by landscape, memory, and exchange logics. The archive-derived caution about mediation and distortion supports treating “attention/retelling” as power and as risk.  

### Materials index with sourcing and ethical use notes

This index privileges **documented material culture** (paint, bottles, bundles, coins) and **ethically constrained botanicals**. Items with real-world legal/conservation constraints are flagged.

| Material | Type | Region emphasis | In-compendium use | Sourcing / ethical notes |
|---|---|---|---|---|
| American ginseng | Plant | Appalachia | “Walking-root” vitality token (use replicas) | Wild harvest is regulated/illegal on many public lands; export is CITES-regulated—do not encourage real digging. |
| Goldenseal | Plant | Appalachia | Bitter ward tincture (fictional) | Listed as highly at-risk by conservation orgs; avoid glamorizing wildcrafting. |
| Indigo | Plant/dye | Lowcountry | “Blue barrier” pigment; border lines | Treat as cultural and labor history symbol; avoid “cute decor” framing detached from enslaved labor history. |
| Sweetgrass | Plant fiber | Lowcountry | Braided boundary wards | Present as living craft tradition; credit makers; avoid generic “witch braid” commodification. |
| Cypress knee | Wood | Swamps/bayous | Place-anchor relic | Treat wetlands as culturally and ecologically sensitive; do not depict “souvenir extraction” as harmless. |
| Spanish moss | Plant | Lowcountry/bayous | Veil motif; concealment charm | Use as visual texture; avoid implying it is “free” to harvest everywhere. |
| Blue glass bottles | Artifact | Lowcountry/bayous | Bottle-tree spirit trap iconography | Smithsonian traces bottle-tree custom to Kongo roots and diaspora adaptation; foreground that provenance. |
| Haint-blue paint | Material | Lowcountry | Ceiling/threshold ward | Present as Gullah Geechee-attributed tradition in heritage writing; avoid turning it into mere palette trend. |
| Silver dime | Metal artifact | Crossroads systems | Payment token; “reflective charm” | NPS archaeology notes coins/dimes used as protective charms in hoodoo contexts; keep as symbolic mechanics. |
| Four-hole button | Small artifact | Lowcountry/hoodoo systems | Cosmogram marker; protective stitch | NPS archaeology links four-hole buttons to Kongo cosmogram interpretation in conjure bundles; present as “symbol of cycle.” |
| Iron nail / horseshoe | Metal | All regions | Grounding ward | Universal apotropaic; present as “domestic technology,” not spectacle. |
| Salt | Mineral | Coasts/bayous | Boundary line, cleansing | Use especially with hurricane-season spreads; do not recommend ingestion or harmful uses. |
| Beeswax | Material | Appalachia | Seal jars, bind vows | Use as tactile design motif; safe “alchemy” feel. |
| Rice | Plant | Lowcountry | Offering grain; “counting trap” | Present as heritage crop tied to enslaved expertise and coastal economies; treat as symbol of survival. |
| Mosquito net | Textile | Everglades | Protective canopy = sacred geometry | Tribal publication context emphasizes lived experience; treat net as survival craft. |
| Clay (red) | Mineral/earth | Piedmont | Binding tokens; land-signature | Tie to land change, labor, and memory; “token” becomes narrative contract. |

### Ritual mechanics templates with failure modes

These templates translate documented folklore structures into **usable narrative mechanics** while staying respectful and non-instructional.

**Core mechanic**
- **Threshold** (where the worlds touch): porch, waterline, crossroads, grave margin.  
- **Witness** (who makes it real): elder, community, ancestor presence, or the land itself.  
- **Binding** (what holds it): paint, braid, bottle, coin, written name.  
- **Exchange** (what it costs): time, silence, humility, reconciliation, labor.

This aligns with scholarship positioning conjure as materially practiced and socially consequential, not purely “belief in the abstract.”  

**Failure modes (story engines)**
- **Debt inversion**: you refuse payment → the cost is collected elsewhere (often from kin).  
- **Lens rupture**: outsider documentation (incorrect naming, viral exposure) collapses or mutates a protection. LOC’s note on mediation becomes literal: representation changes the thing.  
- **Threshold drift**: landscapes altered (roads, dredging, storms) move the “thin place,” causing protections tied to old geometry to fail.  
- **Countermeasure fatigue**: protective systems that require constant upkeep (nets, offerings, repainting) fail when the community is exhausted—mirroring real disaster recovery stress.  
- **Archive backlash**: removal of relics (tokens, braids, bottles) for profit converts protection into extraction—an explicit critique of commodification discussed in hoodoo scholarship.  

### Mermaid timeline of seasonal/astral ritual calendar

```mermaid
timeline
  title Seasonal and astral ritual calendar scaffold
  Vernal Equinox : Threshold cleansing; seed vows; boundary painting
  New Moon (Spring) : Naming rites; quiet offerings; vow-making
  Summer Solstice : Storm-binding preparations; lightning tokens
  Hurricane Season (Jun 1–Nov 30) : Salt-line wards; bottle-tree dawn clearings
  Harvest Moon : Debt settlement; token return; communal repair feasts
  Winter Solstice : Ancestor ledger nights; smoke prayers; reconciliation rites
```

Calendar anchors: hurricane season dates are defined by the National Hurricane Center/NOAA as June 1–November 30; build a dedicated “Storm Season” section around that fixed interval.  

## Design and production specifications

### Printable poster specs

**Poster purpose:** a wall-hung “index plate” for the 7×7 grid plus a legend of symbols and a seasonal calendar bar.

Open variables:
- Print size (pick one): 18×24, 24×36, or 27×40 inches.  
- Paper: uncoated textured for grimoire feel vs. satin for photographic collage.  
- Color budget: full CMYK vs. limited duotone (haint-blue + soot-black + clay-red).

Recommended layout:
- Top: title + provenance tagline (“An archival fantasy built from documented Southern folklife”).  
- Center: 7×7 index grid (short phrases only).  
- Right margin: seasonal calendar strip (equinox/solstice + storm season).  
- Bottom: sources micro-list and ethics notice.

Typography (print-safe, historically resonant):
- Headings: a Scotch Roman or oldstyle serif; body: classic book serif; marginalia: monospace or handwritten script layer.  
- Use intentional “archival constraints”: small caps for dates, ligatures, footnote marks.

Accessibility:
- Minimum 10–11 pt equivalent body size on poster for legibility at 18×24.  
- High-contrast text blocks for key mechanics; do not rely on color alone.

### Digital interactive version specs

**Information architecture**
- Home: clickable 7×7 grid.  
- Cell view: expands to show the full fields (symbol → ritual → consequences).  
- Region view: shows the three spreads sequentially as a scrollable “chapter.”  
- References view: bibliography + provenance map.

Technical recommendations:
- Vector-first icons (SVG) for symbols; texture overlays as WebP.  
- Offline-friendly “field mode” with cached spreads.  
- Include a “provenance toggle” that shows which elements are attested vs. synthesized.

Alt text guidance (examples)
- “Haint-blue ceiling above a wooden porch; pale blue-green paint catches warm light; intended as protective threshold color.”  
- “Bottle tree with blue glass bottles reflecting sunlight; bottles hung as protective yard practice with African diaspora roots.”  
- “Cypress swamp at dawn with fog layers; symbolizes blackwater memory and refuge.”  

### Image-asset plan and suggested illustration queries

**Asset list (recommended minimum)**
- 49 symbol icons (one per cell)  
- 21 “spread plates” (full-page art)  
- 7 region maps (hand-drawn or topo-styled)  
- 1 seasonal calendar strip  
- 1 provenance key (attested vs. synthesized vs. contested)  

**Image queries for illustration reference boards**
- “Appalachian granny woman herbalist porch”  
- “Southern Appalachian folk medicine herbs drying rafters”  
- “Okefenokee Swamp folklore fiddler photograph”  
- “Lowcountry haint blue porch ceiling close-up”  
- “Gullah Geechee sweetgrass basket maker hands”  
- “Bottle tree blue bottles sunrise Smithsonian gardens”  
- “Atchafalaya Basin pirogue in cypress swamp”  
- “Everglades tree island sawgrass aerial”  
- “Tamiami Trail Seminole Miccosukee community historical photo”  
- “WPA Florida folklife field recording”  
- “Library of Congress slave narrative portrait photograph”  

<!-- image_group placeholder from the research tool, removed in v1.0.0. layout=carousel, aspect_ratio=1:1, num_per_query=1. Queries: bottle tree blue glass bottles sunrise; haint blue porch ceiling close up texture; cypress knee swamp close up; vintage WPA folklorist field recording -->

## Key references

Below are 20 prioritized references (primary + academic + official), selected to support the compendium’s regional coverage and methodological rigor.

- Library of Congress — Born in Slavery: Slave Narratives (collection overview + limitations + language note).  
- LOC — Florida Folklife from the WPA Collections (collection overview + rights/access).  
- John A. Lomax — referenced in LOC essays as directing folklore research within the Federal Writers’ Project context.  
- *Mules and Men* — primary folklore + hoodoo fieldwork narrative.  
- *Drums and Shadows* — Sea Islands/Georgia coastal folklore corpus (with later scholarly framing).  
- *Gumbo Ya-Ya* — Louisiana folklore anthology from Writers’ Project labor.  
- *Black Magic* — conjure tradition across time; academic press framing.  
- *Mojo Workin'* — hoodoo as system; regional clusters; commodification critique.  
- *Conjure in African American Society* — historical arc + modern commerce context.  
- *Folk Beliefs of the Southern Negro* — large compendium; handle critically.  
- *Slave Religion* — foundational interpretive framework for enslaved religious life.  
- *Rituals of Resistance* — Kongo–Lowcountry links; conjure bags/minkisi; burial/water ritual.  
- *African-Atlantic Cultures and the South Carolina Lowcountry* — spiritual landscape; nature spirits; continuity.  
- *The Gullah People and Their African Heritage* — culture history and folklore context.  
- *Africanisms in the Gullah Dialect* — language retention evidence; grounds naming and speech motifs.  
- Gullah Geechee Cultural Heritage Corridor Commission — official corridor framing (living culture).  
- *Witches, Ghosts, and Signs* — Southern Appalachian folklore field collection.  
- *Folk Medicine in Southern Appalachia* — folk medicine ethnography + botanicals appendix.  
- U.S. Fish and Wildlife Service — American ginseng legal/permit context (for ethical materials index).  
- National Hurricane Center / National Oceanic and Atmospheric Administration — hurricane season definition (calendar scaffold).