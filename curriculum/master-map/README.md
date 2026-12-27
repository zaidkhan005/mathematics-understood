# Master Curriculum Map v0.3

The current planning workbook is [Mathematics_Understood_Master_Curriculum_Map_v0.3.xlsx](Mathematics_Understood_Master_Curriculum_Map_v0.3.xlsx). The v0.2 [baseline](Mathematics_Understood_Master_Curriculum_Map_v0.2.xlsx) and v0.1 historical baseline are preserved unchanged.

## What v0.3 adds

- A provisional scope split: CA-001 algebraic complex numbers in Stage 1, CA-003 complex-plane/polar representation in Stage 2, and CA-002 complex analysis in Stage 6.
- Coordinated updates to the Concept Inventory, prerequisite graph, Stage Map, Visual Catalogue, and D-11 open-decision record.
- 47 AI-assisted preliminary edge classifications across review batches 1–3; educator confirmation is pending and 226 edges remain unreviewed.
- Graph validation compares the Concept Inventory against core prerequisite edges only; helpful/contextual links are explicitly separate and are not treated as hard prerequisites.
- Proposed validation checks are test plans, not reported learning results.

## Dependency review documents

- [Batch 1: Foundations into algebra and early functions](DEPENDENCY_REVIEW_BATCH_01.md) ([structured register](reviews/dependency-review-batch-01.json)).
- [Batch 2: Polynomials, radicals, exponentials, and sequences](DEPENDENCY_REVIEW_BATCH_02.md) ([structured register](reviews/dependency-review-batch-02.json)).
- [Batch 3: Complex-number scope split](reviews/complex-number-split-review-v03.json).

## Open design record

- [D-11: Complex-number scope split](DECISION_PROPOSAL_CA001.md). The split is implemented provisionally in v0.3; educator confirmation and learner testing remain pending.

## Important interpretation rule

A structurally consistent graph does not prove that every proposed prerequisite is pedagogically necessary. The 47 current classifications are AI-assisted preliminary judgments, not expert-approved decisions or empirical results. Keep mapped outcomes, entry diagnostics, bridge pathways, and learner evidence visible when refining the course order.

When revising this workbook, preserve prior versioned baselines and record material changes in decisions/decision-log.md.


## Proposed validation protocol

- [Complex-number pathway validation protocol v0.1](VALIDATION_PROTOCOL_COMPLEX_NUMBER_SPLIT_v0.1.md): proposed diagnostic and transfer tasks for CA-001 and CA-003, error codes, edge-by-edge review logic, and pilot reporting rules. **Not yet piloted; no learner results are claimed.**

## Read-only workbook inventory tool

`scripts/inventory_workbook.py` creates a reproducible structural inventory of an .xlsx workbook without changing it. It records worksheet order and dimensions, populated-cell and row counts, formulas and cached-value availability, comments, hyperlinks, merged ranges, tables, validations, hidden rows/columns, frozen panes, filters, and formula-error literals. Reports include the input file's SHA-256 so an audit can be tied to an exact workbook revision.

Example (requires Python and `openpyxl`):

```bash
python curriculum/master-map/scripts/inventory_workbook.py \
  curriculum/master-map/Mathematics_Understood_Master_Curriculum_Map_v0.3.xlsx \
  --json-out /tmp/master-map-inventory.json \
  --markdown-out /tmp/master-map-inventory.md
```

This is an inventory aid, not a curriculum audit. It does not interpret cell content, recalculate formulas, validate prerequisite logic, approve outcomes, or establish pedagogical correctness. Inspect reported signals in context before classifying any issue. The workbook remains a working document, not an approved final table of contents.
