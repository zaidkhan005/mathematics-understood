# Internal QA addendum — V01-C02 notation and proof clarity

**Review date:** 21 December 2026  
**Target manuscript:** `manuscripts/volume-01-foundations/V01-C02-pythagorean-theorem-discovery-to-proof.md`  
**Review basis:** Existing source-level audit dated 16 December 2026  
**Status:** Targeted corrections committed; not publication approval

## Scope

This pass addresses the two notation defects explicitly identified by the 16 December source audit and strengthens the central-angle explanation in the area proof. It does not repeat or expand the earlier full numerical audit.

## Corrections made

1. Replaced the malformed area expression `4left(\frac12 ab\right)=2ab` with `4(\frac12 ab)=2ab`, avoiding a missing TeX command introducer and unnecessary delimiter sizing.
2. Corrected all nine unescaped square-root command occurrences to `\sqrt{...}` in examples, worked solutions and the internal QA record.
3. Restored the missing TeX backslash before `ne` in the non-example, so the source now contains `13\\ne16=4^2` rather than a line break followed by `e16=4^2`.
4. Rewrote the central-angle explanation to specify that the two angles meeting at each central vertex are complementary acute angles from the same right triangle. Their sum is therefore exactly `90^\circ`. Together with four equal inner sides of length `c`, this establishes that the central quadrilateral is a square.

## Reconciliation of earlier audit finding

The fetched manuscript source contained the complete non-example relation `2^2+3^2=4+9=13\ne16=4^2`. The earlier audit's abbreviated quotation (`e16=4^2`) omitted preceding context. No correction to that relation was necessary; the mathematical non-example was already present.

## Exact checks performed in this pass

- Re-fetched the target manuscript from the new review branch after the edits.
- Confirmed the malformed token `4left(` is absent.
- Confirmed zero occurrences of unescaped `sqrt{` remain.
- Confirmed nine escaped `\sqrt{` occurrences are present.
- Confirmed the revised proof explicitly names complementary acute angles from the same right triangle.
- Confirmed the non-example now contains a single TeX command introducer before `ne` and no line break before `e16`.
- Confirmed the manuscript still includes the theorem hypothesis, area argument, three worked applications, eight practice questions, graduated hints and complete solutions by source inspection.

## Additional source-integrity pass — 22 December 2026

A second fetch of the corrected manuscript exposed 17 non-newline ASCII control characters left in the source. They had replaced TeX command introducers in ordinary commands, including `\\times`, `\\frac`, `\\text` and `\\boxed`. These defects were not included in the earlier targeted count.

Corrections made in the manuscript:

- Restored 1 multiplication command (`\\times`).
- Restored 5 fraction commands (`\\frac`).
- Restored 9 text commands (`\\text`).
- Restored 2 boxed-equation commands (`\\boxed`).

Exact post-update source checks:

- Scanned the complete fetched manuscript for ASCII control characters other than line feed and carriage return: **0 found**.
- Confirmed the multiplication, fraction, text, boxed-equation and large-area commands are present with literal TeX backslashes.
- Re-fetched the file after the update and confirmed the new blob SHA.

This was a source-integrity and notation-token check, not a TeX compilation or rendered-output check.

## Not performed

- No PDF/EPUB or website rendering test.
- No automated TeX compilation or Markdown lint.
- No diagram asset was created or inspected.
- No independent geometry-specialist review.
- No second-person recomputation of the answer key.
- No workbook-level GEO-005/outcome/prerequisite mapping.
- No external learner testing, interview, survey or usability study.

## Disposition

The targeted source defects are corrected in this branch. The proof explanation is more explicit, but the chapter remains a draft. Publication still requires rendered-format inspection, curriculum crosswalk, independent specialist review, second-person answer-key recomputation, and the remaining release checks in the governing internal QA protocol.
