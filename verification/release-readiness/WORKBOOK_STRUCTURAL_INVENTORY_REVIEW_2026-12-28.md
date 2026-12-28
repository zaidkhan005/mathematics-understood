# Master Curriculum Map v0.3 — Executed Structural Inventory Review

**Review date:** 28 December 2026  
**Input:** `Mathematics_Understood_Master_Curriculum_Map_v0.3.xlsx`  
**Workbook SHA-256:** `1db7f10b5ca6608bd22b4182c3663f89c06306921b4723d130cc4739151e1204`  
**Input size:** 97,615 bytes  
**Inventory implementation:** `curriculum/master-map/scripts/inventory_workbook.py`  
**Execution:** GitHub Actions workflow `Curriculum workbook structural inventory`  
**Workflow run:** [PR run #52056199103](https://github.com/zaidkhan005/mathematics-understood/actions/runs/52056199103)  
**Commit under test:** `be3ff1ea3b6a2caab70a73b602a11f687e12e891`  
**Artifact:** `curriculum-workbook-inventory`, ID `17954527497`, retained until 10 January 2027  
**Artifact ZIP SHA-256:** `160286a406fcb3bea6111960c5017c718b202e2b31c3240212c6a0593e437b61`

## 1. Execution result

The GitHub Actions job completed successfully. All six substantive steps completed: checkout, Python setup, pinned dependency installation, inventory generation and artifact upload (including the setup steps). The runner used Python 3.12.16 and `openpyxl==3.1.5`.

The inventory JSON and Markdown were downloaded from the run artifact and inspected. This is the first recorded execution of the inventory tool against the repository's exact v0.3 workbook in this review chain. It verifies that the automation path can read this workbook and produce reports; it does not validate the curriculum's meaning or correctness.

## 2. Workbook-level findings

- 10 worksheets; all 10 are visible.
- 5,697 populated cells across 771 populated rows (counts as reported by the inventory implementation).
- 10 Excel tables.
- 4 data-validation declarations.
- 0 defined names.
- 0 external links.
- 0 literal formula-error cells.
- 0 hidden rows and 0 hidden columns reported.
- 7 formulas, all on `Start Here` cells E10:E16; all 7 have no cached value in the workbook representation read by openpyxl.
- 3 comments on `Dependency Review` cells G4:I4. Comment text is not included in the report.

### Worksheet inventory

| Worksheet | Dimensions | Populated rows | Populated cells | Formulas | Comments | Validations |
|---|---:|---:|---:|---:|---:|---:|
| Start Here | A1:H18 | 12 | 39 | 7 | 0 | 0 |
| Concept Inventory | A1:M108 | 107 | 1,366 | 0 | 0 | 1 |
| Dependencies | A1:F277 | 276 | 1,646 | 0 | 0 | 0 |
| Stage Map | A1:G11 | 10 | 58 | 0 | 0 | 0 |
| Visual Catalogue | A1:G21 | 20 | 128 | 0 | 0 | 0 |
| Thinking Progression | A1:F11 | 10 | 50 | 0 | 0 | 0 |
| Science Links | A1:F17 | 16 | 86 | 0 | 0 | 0 |
| Open Decisions | A1:G15 | 14 | 86 | 0 | 0 | 1 |
| Dependency Review | A1:K277 | 277 | 2,113 | 0 | 3 | 1 |
| Audit & Review | A1:G30 | 29 | 125 | 0 | 0 | 1 |

## 3. Interpretation and review signals

### 3.1 Formula caches

The seven `Start Here` formulas have no cached values in the workbook representation. This is not sufficient evidence that the formulas are defective. The inventory does not calculate formulas, and cached values can be absent or stale. Before changing them, inspect the actual formulas and intended displayed results, then recalculate a copy in a compatible spreadsheet engine and compare the results. Preserve the source workbook unchanged.

### 3.2 Dependency Review comments

The three comments at G4:I4 should be read in context during the cell-level dependency-ledger review. The inventory deliberately records only their locations, not their text. No conclusion about the comments' content is made here.

### 3.3 Tables and validations

The ten tables and four list-validation declarations are structural signals only. The report does not test whether validation source ranges are correct, whether all intended rows are covered, or whether table ranges include every meaningful record. These need contextual inspection during the workbook extraction and reconciliation.

### 3.4 Structural counts are not curriculum counts

The 5,697 populated-cell count must not be confused with the previously reported 104 concept clusters or 273 dependency edges. The inventory does not independently recount concept IDs, dependency records, outcomes, mastery evidence or world-connection links. The older v0.3 structural audit remains a separate report with its own checks and limits.

## 4. What this review verifies

- The exact workbook input is identified by byte size and SHA-256.
- The inventory workflow executed successfully on the reviewed PR merge commit.
- Both JSON and Markdown report files were present in the uploaded artifact.
- The report's worksheet-level counts and flagged structural conditions were inspected.
- The source workbook was not modified by the inventory workflow.

## 5. What remains unverified

This is not a cell-level audit or an approval of the workbook. The following were not performed:

- Extracting and reviewing actual cell values, formulas, comments or validation source ranges.
- Recalculating formulas in Excel or LibreOffice.
- Recomputing the 104 concept clusters and 273 dependency edges from worksheet records.
- Rechecking ID uniqueness, endpoint validity, duplicate edges, cycles or inventory/edge-list reconciliation from the workbook bytes in this review.
- Mapping exact sub-outcomes to diagnostics, instruction, worked examples, practice, hints, full solutions, mastery evidence, delayed review and transfer.
- Confirming the mathematical necessity of any prerequisite edge.
- Reviewing all four maps for content coverage or educator approval.
- Rendering, accessibility, specialist or external learner testing.

No external learner testing, participant recruitment, interviews, surveys, observations or usability studies were performed or are required under the proposed Project Bible v1.6 / Architecture v1.3 governance. The currently adopted documents on `main` remain older; governance adoption is still pending review.

## 6. Next audit tranche

1. Extract workbook values into a separate, non-destructive audit workspace; do not commit private or unnecessary cell dumps.
2. Inspect the Start Here formulas and the three Dependency Review comments in context.
3. Recompute concept and edge counts directly from worksheet records, reporting the exact row/column ranges and exclusions.
4. Build an outcome-level crosswalk for the two proposed v0.1 modules. The ratios draft still lacks exact outcome IDs; the Pythagorean draft's proposed GEO-005 placement also requires reconciliation against the workbook.
5. Review only the prerequisite edges actually used by those release modules first; record specific mathematical dependency mechanisms and repair alternatives.

The workbook remains working curriculum material, not the final table of contents.
