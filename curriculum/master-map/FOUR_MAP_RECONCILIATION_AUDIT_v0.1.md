# Four-Map Curriculum Reconciliation Audit
## Mathematics, Understood — v0.1

**Prepared:** 6 December 2026  
**Status:** Initial desk-level audit; not an educator-approved curriculum audit  
**Working curriculum input:** Master Curriculum Map v0.3  
**Governing standards:** Project Bible v1.5; Independent Learning Architecture v1.1; Mathematics in the World Framework v1.0

---

## 1. Purpose and limits

The series is designed around four connected maps:

1. **Knowledge map** — what mathematical ideas, structures, procedures, representations and outcomes are included.
2. **Learning map** — how a learner can enter, move between ideas, check prerequisites and repair gaps.
3. **Mastery map** — what evidence demonstrates that a learner can explain, use, reason with, retain and transfer each outcome.
4. **World-connection map** — where mathematical ideas meaningfully connect to science, technology, nature, society, daily life, history, culture and the arts.

This audit reconciles the documented architecture and available audit reports. It is deliberately not presented as a full workbook verification. In this pass, the workbook's cells and every row of the Concept Inventory, Stage Map, Thinking Progression and Science Links sheets were **not independently reopened and checked one by one**. The counts below are reported by the existing v0.3 structural audit; they have not been recalculated here. The scripts, README and audit reports were examined as supporting records.

A structurally valid graph does not prove that a prerequisite is pedagogically necessary. A source URL in the connection register does not mean the factual claim has been reviewed by a domain specialist. A pilot brief is not a tested chapter.

## 2. Status snapshot

| Map | Current representation | What is currently documented | What remains unresolved | Audit status |
|---|---|---|---|---|
| Knowledge | `Concept Inventory` worksheet in v0.3 workbook | Existing structural audit reports 104 concept clusters and checks concept IDs against dependency endpoints | Full breadth/depth, duplication, missing topics, sub-outcome granularity, naming consistency and age/entry coverage have not been re-audited cell by cell | PARTIAL — counts reported, content audit outstanding |
| Learning | `Dependencies` and `Stage Map` worksheets; review batches | Existing v0.3 report reports 273 directed edges, no invalid endpoints, duplicates, cycles or inventory/edge-list mismatches | Most edge rationales are generic; most provisional labels are not educator-confirmed; entry diagnostics and bridge routes need outcome-level validation | PARTIAL — structural checks reported; pedagogical validation outstanding |
| Mastery | `Thinking Progression` worksheet plus self-study architecture, chapter and assessment templates | The architecture specifies outcomes, diagnostic checks, worked examples, guided and independent practice, hints, solutions, error repair, mastery checks, retrieval and next-step navigation | No verified crosswalk yet from every concept outcome to diagnostic, practice, feedback, mastery evidence, delayed retention and transfer tasks; sheet contents were not independently audited in this pass | PARTIAL — standard exists; curriculum-wide implementation not demonstrated |
| World connections | Earlier `Science Links` worksheet plus new register | The earlier science-link references were structurally checked for concept IDs in v0.3; 17 candidate records now have source links in `connection-register.csv` | The earlier sheet predates the world-connection standard; candidate records need separate mathematical and domain review, then learner testing where used | INITIAL — candidate register populated, none reviewed or approved |

## 3. Knowledge map: what is included

The v0.3 structural report records 104 concept clusters. The Concept Inventory is the current location for concept IDs, stage placement, outcome descriptions, prerequisite references, visual needs and other planning fields.

The immediate task is not to freeze 104 titles into a table of contents. It is to check the *outcomes inside* each cluster. A cluster can contain several outcomes with different prerequisites. For example, plotting a complex number, finding its modulus and converting to polar form do not necessarily have identical entry requirements.

### Required knowledge-map fields

For each stable concept ID, establish:

- a clear mathematical definition and scope;
- observable sub-outcomes, not only a broad topic name;
- boundaries, extensions and topics deliberately deferred;
- necessary representations and notation;
- exact prerequisites by sub-outcome;
- related concepts that are helpful but not prerequisites;
- pure-mathematical motivation where an application is not appropriate;
- known gaps, overlaps or possible missing clusters.

### Current decision

Keep v0.3 as a planning baseline. Do not call it a complete or final curriculum until mathematics educators have reviewed coverage and the sub-outcome inventory has been reconciled against the series' stated scope.

## 4. Learning map: dependencies are hypotheses

The existing v0.3 report states:

- 273 directed prerequisite edges;
- no invalid edge endpoints;
- no duplicate directed edges;
- no directed cycles;
- no inventory/edge-list mismatches after field validation;
- 270 edges labelled "Core / presumed prerequisite";
- 261 edge rationales identified as template-style and in need of specific dependency mechanisms.

The same report records 47 AI-assisted preliminary classifications: 31 Core, 15 Helpful and 1 Contextual. The remaining 226 edges were still unreviewed in that report. The 47 classifications are preliminary design judgements—not educator sign-off, learner evidence or a finding that the other 226 labels are correct. The 270 labels in the graph must not be confused with the 47 edges that received a more specific preliminary review.

A prerequisite should be retained only when the target outcome genuinely relies on it. If a short explanation or local diagnostic bridge can supply the missing knowledge, the earlier concept may be helpful without being an entry gate. Prerequisites may also differ within one concept cluster.

### Required edge-level record

For each edge, record:

1. source and target concept IDs;
2. the exact target sub-outcome that depends on the source;
3. the mathematical mechanism of the dependency;
4. whether the relation is Core, Helpful, Repair path, Contextual or Remove;
5. a brief diagnostic or transfer task that can test the claim;
6. a local bridge when the prerequisite is missing;
7. reviewer, date, evidence, confidence and unresolved alternatives.

The 47 preliminary classifications should be confirmed or revised by an appropriately qualified mathematics educator. The 226 unreviewed edges should be handled in focused tranches, prioritising foundations and high-leverage dependencies.

## 5. Mastery map: define evidence, not labels

The workbook contains a `Thinking Progression` worksheet. The independent-learning architecture and templates provide the intended mastery functions. However, this pass has not verified the worksheet's row-level content or established that every one of the 104 clusters has a complete mastery pathway.

A learner should not be marked as having mastered a topic simply because they have read it, completed near-copies of worked examples or achieved a single score. Mastery evidence must match the intended outcome.

### Minimum mastery crosswalk

Each concept sub-outcome should link to:

- **Entry diagnostic:** What relevant prior knowledge does the learner need?
- **Instructional evidence:** Which explanation, representation, worked example or proof teaches it?
- **Supported practice:** Which completion tasks and hints help the learner recover?
- **Independent practice:** Which varied tasks demonstrate the outcome without outside mathematical help?
- **Error diagnosis:** What common errors might occur and how can the learner identify them?
- **Full feedback:** Where are complete solutions or criteria for open responses?
- **Mastery evidence:** What observable response counts as a secure demonstration?
- **Delayed return:** Which later task checks retention?
- **Transfer:** Which changed representation, problem or context tests flexible use?
- **Next step:** Where does the learner go after success, and what repair route is available otherwise?

Use separate evidence dimensions where they matter: conceptual explanation, procedural accuracy, strategy selection, mathematical reasoning/proof, representation, modelling and interpretation, transfer, and later retention. Not every lesson needs an identical assessment battery; the evidence must fit the outcome.

## 6. World-connection map: candidate links are not prerequisites

The existing workbook's `Science Links` worksheet predates the broader world-connection requirement. Its concept references were structurally checked in the existing v0.3 audit, but this does not establish the scientific accuracy, contextual usefulness or self-study quality of every link.

The new `curriculum/world-connections/connection-register.csv` records 17 candidate connections spanning measurement, mapping, motion, projectiles, waves, tides, decay, population, compound interest, circuits, cryptography, mathematical history, music, architecture and calculus.

All 17 records are marked **SOURCED**. This means a source candidate has been recorded for review. It does **not** mean the source claims have been independently checked, that the application is ready for a textbook, or that a learner has tested it. No mathematical reviewer or domain reviewer is assigned yet.

The register must keep the mathematical structure explicit. For instance:
- a topographic map offers scale ratios, unit conversion and contour interpretation;
- projectile motion offers a quadratic model whose assumptions must be stated;
- tides are better represented as combinations of periodic constituents than as one universal sine curve;
- phasors use complex numbers as a representation of phase relationships in sinusoidal steady-state analysis;
- modular arithmetic is a candidate connection to RSA, but the concept inventory may need a more explicit modular-arithmetic outcome;
- historical connections must be attributed carefully and must not reduce complex development across cultures to one inventor.

A world-connection edge is not a prerequisite edge. Knowing something about oceanography, music, architecture or cryptography is not a condition for learning the mathematical concept unless a separate, explicit outcome and evidence justify that dependency.

## 7. Cross-map invariants and hand-offs

All four maps must use stable concept IDs. Where a concept contains several distinct outcomes, introduce stable outcome IDs rather than treating the entire cluster as one indivisible unit.

The hand-offs should be:

- Knowledge map → Learning map: each outcome identifies its genuine prerequisites and alternative repair route.
- Learning map → Mastery map: each prerequisite and target outcome has a diagnostic or learning check.
- Knowledge map → World-connection map: every connection names the mathematical structure and relevant concept/outcome IDs.
- World-connection map → Mastery map: where contextual interpretation or transfer is intended, the learner is assessed on both the mathematics and the meaning/limits of the context.
- Mastery map → Learning map: assessment evidence recommends the next step or repair route.

When two contexts use related mathematics, explicitly ask what remains invariant and what changes because of the context. Do not assume that learning a formula in one setting automatically transfers to another.

## 8. Actions required before curriculum freeze

| Priority | Action | Completion evidence |
|---|---|---|
| P0 | Reopen and extract the full v0.3 workbook data; inspect all rows, formulas, comments and validations relevant to the four maps | Reproducible extraction, full audit log and reconciled counts |
| P0 | Build concept-to-outcome IDs and cross-map links | A complete crosswalk with stable IDs and no orphaned references |
| P1 | Review the 47 preliminary prerequisite classifications with a mathematics educator | Signed/reviewed edge decisions with rationales and open questions |
| P1 | Review high-leverage dependencies among the remaining 226 edges | Edge batches with exact mechanisms and evidence tasks |
| P1 | Build the mastery crosswalk for every included outcome | Diagnostics, learning supports, practice, feedback, criteria, retention and transfer as appropriate |
| P1 | Conduct separate mathematical and domain review of the 17 world-connection candidates | Named reviewers, source notes, corrections and status changes |
| P1 | Resolve curriculum coverage and scope gaps, including modular arithmetic | Explicit inclusion/extension/defer decisions and rationale |
| P2 | Convert the three pilot briefs into complete lessons using the chapter template | Frozen lesson versions, verified mathematics and reviewed sources |
| P2 | Run independent learner tests and revise | Observation records, transfer evidence, defect log and retest decision |

## 9. Decision

**Keep the curriculum map provisional.** v0.3 is a useful structural planning baseline, but the four-map system is not yet complete or independently validated. The next production unit should be the three contrasting pilot lessons—not the full-volume manuscript.

A pilot may reveal usability problems and learner misconceptions. A small pilot cannot establish that the series is universally effective, that one teaching approach is superior across mathematics, or that it produces exceptional expertise.

## 10. Records examined

- `curriculum/master-map/README.md`
- `curriculum/master-map/AUDIT_REPORT_v0.3.md`
- `curriculum/master-map/DEPENDENCY_REVIEW_BATCH_01.md`
- `curriculum/master-map/DEPENDENCY_REVIEW_BATCH_02.md`
- `curriculum/master-map/VALIDATION_PROTOCOL_COMPLEX_NUMBER_SPLIT_v0.1.md`
- `curriculum/master-map/scripts/build_v02.py` and `build_v03.py`
- `governance/self-study/INDEPENDENT_LEARNING_ARCHITECTURE_v1.1.md`
- `governance/self-study/MATHEMATICS_IN_THE_WORLD_FRAMEWORK_v1.0.md`
- `verification/learner-testing/INDEPENDENT_LEARNER_TESTING_PROTOCOL_v1.1.md`

This record should be upgraded after the complete workbook extraction and expert review, not retroactively treated as a final audit.
