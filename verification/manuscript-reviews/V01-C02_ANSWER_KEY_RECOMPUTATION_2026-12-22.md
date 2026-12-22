# Independent internal answer-key recomputation — V01-C02

**Review date:** 22 December 2026  
**Target manuscript:** `manuscripts/volume-01-foundations/V01-C02-pythagorean-theorem-discovery-to-proof.md`  
**Review base:** PR #20 head `debcf39cf83a0f14b04462579fa69a5241132a35`  
**Status:** One-pass internal recomputation completed; not independent human review or publication approval.

## 1. Scope and method

This pass independently recomputes every numerical result in the three worked examples and eight practice solutions. It also checks the proof-reconstruction answer, the error-diagnosis response, the contextual transfer calculation, and the correspondence of the graduated hints to the relevant solution steps.

Arithmetic was recalculated from the stated inputs rather than copied from the manuscript's answer lines. The symbolic proof was separately expanded and simplified. This is an internal editorial check by the project authoring process; it is not a second-person review.

## 2. Numerical recomputation

### Worked examples

| Item | Independent calculation | Result | Manuscript result |
|---|---|---:|---|
| Example 1 | (6^2+8^2=36+64=100); (sqrt{100}) | 10 cm | 10 cm |
| Example 2 | (13^2-5^2=169-25=144); (sqrt{144}) | 12 m | 12 m |
| Example 3 | (9^2+12^2=81+144=225); (sqrt{225}) | 15 m | 15 m |

### Practice and complete solutions

| Question | Independent calculation or check | Result | Manuscript result |
|---|---|---:|---|
| 1 | Hypotenuse is opposite the right angle; stated label is (r) | (r) | (r) |
| 2 | (7^2+24^2=49+576=625=25^2) | Satisfies relation | Satisfies relation |
| 3 | (9^2+12^2=81+144=225); positive root | 15 cm | 15 cm |
| 4 | (17^2-8^2=289-64=225); positive root | 15 cm | 15 cm |
| 5 | (6^2+8^2=36+64=100=10^2); also (6+8=14), not 10 | 10; student's written addition is false | 10; false addition identified |
| 6 | ((a+b)^2); four triangle areas (4(ab/2)=2ab); centre (c^2); simplify | (a^2+b^2=c^2) | Same |
| 7 | (48^2+36^2=2304+1296=3600); positive root | 60 cm | 60 cm |
| 8 | Three examples establish only three cases; general area argument uses arbitrary positive (a,b) | Explanation is logically adequate | Same |

**Numerical outcome:** No arithmetic or square-root answer discrepancy was found in the listed worked examples or eight practice solutions.

## 3. Symbolic proof check

The area decomposition is:

[
(a+b)^2=4left(\frac{ab}{2}\right)+c^2
]

Since (4(ab/2)=2ab), expansion gives:

[
a^2+2ab+b^2=2ab+c^2.
]

Subtracting (2ab) from both sides yields:

[
a^2+b^2=c^2.
]

The algebra is valid. The proof's geometric dependency is the claim that the four inner sides are hypotenuses of length (c), and that each central angle is a pair of complementary acute angles from a right triangle. Those conditions make the central quadrilateral a square.

## 4. Hint-to-solution alignment

- Q1: each hint narrows attention from orientation to the right angle and then to side (r).
- Q2: the hints lead to comparing the two squared quantities.
- Q3: the hints identify the hypotenuse, form the equation, and take the positive root.
- Q4: the hints isolate the unknown square before taking its positive root.
- Q5: the hints distinguish addition of lengths from the squared relation.
- Q6: the hints reconstruct the area decomposition and simplification.
- Q7: the hints identify perpendicular sides and calculate the diagonal.
- Q8: the hints distinguish finite examples from a general proof.

No hint gives a contradictory operation or a numerical result inconsistent with its solution.

## 5. Defect register

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| C02-AK-01 | None | Worked-example numerical answers | Recomputed; no defect |
| C02-AK-02 | None | Eight practice answer entries | Recomputed; no defect |
| C02-AK-03 | None | Positive-root choices for lengths | Correctly justified |
| C02-AK-04 | None | Proof-reconstruction algebra | Correct |
| C02-AK-05 | Editorial watch | Q5 presents the deliberately false statement (6+8=10) | Solution explicitly corrects it to (6+8=14); retain as an error-diagnosis task |
| C02-AK-06 | Major outstanding | Diagram-free description of the four-triangle arrangement may be difficult to reconstruct spatially | Requires diagram/rendering review; not resolved by arithmetic audit |

The Q5 statement is intentionally the student's erroneous claim, not an endorsed equality. The solution explicitly corrects the arithmetic and gives the valid squared calculation. No correction is required.

## 6. Exact checks performed

- Re-fetched the full manuscript from the PR #20 branch before this review.
- Recomputed all three worked-example results.
- Recomputed the test triple and all seven numerical/contextual exercise calculations.
- Checked the proof-reconstruction sequence algebraically.
- Checked the hint-to-solution correspondence for all eight questions.
- Confirmed that all missing-side answers use positive roots because the unknowns are lengths.
- Confirmed that the diagonal transfer task states perpendicular rectangular sides.
- Scanned the fetched manuscript for non-newline ASCII control characters: zero found.

## 7. Not performed

- No second-person recomputation or independent human geometry-specialist review.
- No workbook-level GEO-005 or learning-outcome mapping.
- No rendered diagram, PDF, EPUB or accessibility inspection.
- No TeX engine compilation, automated Markdown lint, link check or repository-wide build.
- No external learner testing, recruitment, interview, survey or usability study.

## 8. Disposition

The numerical answer key and hint alignment pass this internal recomputation. The lesson remains **not publication-approved** because the geometric arrangement still needs a clear diagram or a demonstrably sufficient alternative representation, the curriculum crosswalk is provisional, and specialist/rendered-format review remains outstanding. This audit does not constitute learner testing or external validation.
