# Decision Log

> **Version:** 0.2.3 · 2026-11-28 · unchanged from v0.2.2 apart from this line · same entries as v0.2.0; no decision was added in v0.2.1 or v0.2.2. Copy of `canon/v0.1.0/DECISION_LOG.md` with two entries added at the end. The two July entries are unchanged and still **proposed**.

> Record decisions that alter canon, scope, production, architecture, or collaboration boundaries.

---

## Decision Template

```markdown
## DEC-YYYY-MM-DD-###

**Decision:**  
**Status:** proposed | accepted | superseded  
**Owner:**  
**Affected properties:**  
**Context:**  
**Options considered:**  
**Rationale:**  
**Consequences:**  
**Sources:**  
```

---

## DEC-2026-07-09-001

**Decision:** Establish a layered canon status model: verified, reported, provisional, superseded, and open.  
**Status:** proposed  
**Owner:** Mazze  
**Affected properties:** All  
**Context:** Project truth is distributed across direct artifacts, handoffs, governing documents, inaccessible repositories, and remembered context.  
**Options considered:**  
1. Treat the newest summary as authoritative.  
2. Require direct artifacts for all claims.  
3. Preserve claims while distinguishing confidence and provenance.  
**Rationale:** Option 3 keeps work moving without laundering uncertain claims into canon.  
**Consequences:** Every material claim should carry a status and source.

---

## DEC-2026-07-09-002

**Decision:** Use one complete Chapter Five vertical slice to test the transmedia engine.  
**Status:** proposed  
**Owner:** Mazze  
**Affected properties:** Novel, Almanac, TTRPG, ARC reader  
**Context:** The three properties share a 7 × 7 structure but have not yet been proven as one functioning system.  
**Rationale:** A vertical slice exposes mismatches faster than abstract architecture work.  
**Consequences:** The first slice should include a scene, Field Note, Almanac entry, encounter, reader behavior, and provenance record.

---

## DEC-2026-11-28-001

**Decision:** Cass is a person. The person in working image 01 is Cass; the furred-animal Cass in working image 04 is not canon.  
**Status:** accepted  
**Owner:** Mazze  
**Affected properties:** Novel, Almanac plates, TTRPG art, ARC gallery  
**Context:** The image batch received 2026-11-28 held two different depictions of Cass, recorded as WF-01 and WF-04 in the figure register.  
**Options considered:** Not stated.  
**Rationale:** Mazze's words, 2026-11-28 18:59 UTC: "Person Cass is canon".  
**Consequences:** Character art follows the person depiction. Image 04 stays in the archive as a non-canon working image; nothing is deleted. All images remain working images that may be reworked (Mazze, 2026-11-28).  
**Sources:** project chat, 2026-11-28 18:59 UTC; `figures/working-figure-register` branch, register v0.2.0; `images_received-2026-11-28T1827/01_…jpeg`, `04_…jpeg`.

---

## DEC-2026-11-28-002

**Decision:** The Dürer-style monogram on working image 06 is intentional.  
**Status:** accepted  
**Owner:** Mazze  
**Affected properties:** Almanac plates, novel (Satina's history)  
**Context:** Working image 06 carries an A-over-D monogram with a fleur-de-lis above it (viewed directly). It was flagged as a possible attribution problem.  
**Options considered:** Not stated.  
**Rationale:** Mazze's words, 2026-11-28 18:43 UTC: "The durer is intentional and meant to demonstrate her age and European origins".  
**Consequences:** The mark stays. It reads as a period mark inside the fiction, and captions must not present the image as a work by Dürer.  
**Sources:** project chat thread on the image batch, 2026-11-28 18:43 UTC; `images_received-2026-11-28T1827/06_IMG_2478.png`.
