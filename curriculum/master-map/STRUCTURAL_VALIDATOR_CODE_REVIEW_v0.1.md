# Curriculum Map Builder — Source-Level Validation Audit

**Project:** Mathematics, Understood  
**Version:** 0.1  
**Date:** 6 December 2026  
**Scope:** Static review of the v0.3 workbook builder, its generated structural-audit logic and the recorded v0.3 audit report.  
**Status:** Source-level review only; not a cell-by-cell workbook audit.

## 1. Purpose and scope

The existing v0.3 report records 104 concept clusters, 273 dependency edges, zero invalid endpoints, zero duplicate directed pairs, no directed cycles, and zero mismatches between Concept Inventory prerequisite fields and the Dependencies sheet. Those checks are useful, but source-code review found places where the validation logic could miss structural problems or treat relationship types too broadly.

The workbook binary was not independently opened in this review. The GitHub connector exposed its Base64 representation but did not provide a verified local workbook for inspection. No new claim is made about actual worksheet values, formulas, comments, data validation, table ranges, named ranges, hidden content or visual layout. The numerical findings in this note are reproduced from the existing v0.3 report and have not been recalculated.

## 2. Findings in the previous builder

| Finding | Why it matters | Correction prepared in this branch |
|---|---|---|
| Concept IDs were loaded directly into a dictionary without a prior uniqueness check | A duplicate concept ID could silently overwrite an earlier row; the derived concept list could mask the duplicate | Check duplicate and malformed concept IDs before building the row lookup |
| Dependency edges were checked for duplicate source-target pairs, but edge IDs themselves were not checked | Duplicate edge IDs can overwrite another dependency/review record in ID-keyed structures | Check duplicate and malformed EDGE identifiers explicitly |
| The cycle detector included every relationship type | Helpful and contextual links do not impose prerequisite order; including them can create misleading cycle failures | Restrict acyclicity testing to edges labelled as core prerequisites |
| Inventory prerequisite comparisons used sets | A repeated prerequisite ID inside one cell can disappear during set conversion | Detect repeated prerequisite IDs within each concept row |
| An edge row could have an ID and endpoints but a blank relationship type | An unclassified relationship could pass endpoint validation but never enter the core graph | Include any populated dependency row in extraction, then require ID, source, target and edge type |
| The audit checks only selected structural invariants | It does not establish that each outcome maps to instruction, practice, feedback, mastery criteria, repair routes and world-connection tasks | Keep these as outstanding outcome-level cross-map audit requirements; do not overstate the structural audit |

## 3. Corrections included in the builder branch

The builder now adds checks for duplicate concept IDs, malformed concept IDs, duplicate dependency edge IDs, malformed dependency edge IDs, incomplete dependency rows, and repeated prerequisite IDs within a concept row.

Dependency extraction now includes any row with content in its identity/relationship fields, including a row with a missing edge ID. This allows the completeness check to catch the missing identifier rather than silently ignoring the row.

The directed-cycle check now uses only the relationship type explicitly labelled as a core prerequisite. Helpful and contextual edges remain in the dependency register but do not constrain prerequisite order.

The generated audit sheet and Markdown report include the new structural checks, and the human-review queue position is calculated from the number of checks so new rows do not overlap the queue.

Decision metadata and generated review language are aligned with Project Bible v1.6: the project does not conduct external learner testing. Diagnostics, practice and transfer tasks remain instructional content for future readers; they are not data-collection instruments.

## 4. What the builder still does not verify

Even after these changes, the v0.3 builder is not a complete four-map auditor.

1. **Knowledge map:** duplicate or overlapping outcomes across concepts; missing foundations or advanced topics; scope breadth/depth; definition quality; and concept granularity.
2. **Learning map:** whether each prerequisite is mathematically necessary for the exact target outcome; whether local instruction can repair missing knowledge; and whether the Stage Map covers every concept and its intended progression.
3. **Mastery map:** a complete crosswalk from each concept outcome to diagnostics, instruction, supported practice, independent practice, hints, solutions, error diagnosis, mastery criteria, delayed return and transfer where relevant.
4. **World-connection map:** exact concept/outcome links; mathematical structure; factual domain claims; assumptions, units, uncertainty and model limits; and source provenance.
5. **Workbook presentation/integrity:** formulas, comments, named ranges, validations, merged ranges, table coverage, hidden rows/columns, print layouts, accessibility and rendering.

The builder checks selected concept references in the Science Links sheet. It does not audit the separate world-connection CSV or validate the mathematical/domain quality of those connections.

## 5. Interpreting the existing counts

The 104 concept and 273 edge counts, along with the original structural results, are reproduced from the existing v0.3 report; they were **not recalculated against the workbook** in this source-level review.

The 47 AI-assisted preliminary classifications remain design hypotheses; the 226 other edges remain unreviewed according to the recorded v0.3 report. Neither classification nor graph position alone establishes a genuine prerequisite.

## 6. Checks performed in this review

- Inspected the builder's concept-row lookup, edge extraction, duplicate-pair check, core-edge reconciliation, graph construction, Science Links reference check, review-batch ingestion and report-generation logic.
- Compared the source logic with the four-map reconciliation report and current Project Bible v1.6 policy.
- Added defensive validation logic to the builder in this branch.
- Checked that the cycle rule distinguishes prerequisite constraints from helpful/contextual links.
- Updated generated review language to require internal QA and specialist review rather than external learner testing.

## 7. Checks not performed

- The workbook was not imported into the spreadsheet authoring/checking environment; no worksheet data was independently extracted.
- No formulas, comments, validations, names, tables, visual layout or renderings were inspected.
- The modified builder was not executed because the workbook binary was not available as a verified local file in this environment.
- No automated workflow, CI run or workbook rebuild was triggered.
- No specialist mathematics educator has yet reviewed the preliminary prerequisite classifications.

## 8. Next precise milestone

Once the workbook is available as a verified local file, execute the builder and a workbook-level audit against the actual v0.3 workbook. Then create a four-map crosswalk at **concept-outcome level**, rather than treating each concept cluster as one indivisible unit. Report workbook-derived results separately from source-code checks and retain unresolved specialist questions.

No external learner testing is proposed or required.
