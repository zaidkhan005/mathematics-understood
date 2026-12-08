# Mathematical and Conceptual Audit — V01-C01 Ratios, Rates and Measurement

**Date:** 8 December 2026  
**Artefact:** `manuscripts/volume-01-foundations/V01-C01-ratios-rates-and-measurement.md`, v0.1  
**Audit type:** Internal mathematical recomputation, dimensional review, source spot-check and simulated novice/adversarial desk review  
**Status:** One conceptual clarification applied; draft remains under review and is not approved for release  
**Policy:** No external learner testing, interviews, surveys or user-validation activity was conducted or is required.

## Scope

Inspected the full chapter draft: opening comparison and learning outcomes; entry diagnostic and repair sections; ratio, rate, unit-rate and unit-conversion explanations; map and drawing scales; common errors; all 18 closed practice tasks and their hints/solutions; five cumulative mastery items and solutions; glossary; source list; and the manuscript's existing QA/release record.

The review was performed against the stated beginner entry profile (whole-number multiplication/division, with fraction and unit-conversion repair provided in the chapter). It was an internal desk review, not a second-person review.

## Mathematical checks performed

### Recomputed examples and answer keys

Recomputed all 18 closed practice tasks and all five cumulative mastery answers from the problem statements. Key results:

| Item | Recomputed result |
|---|---|
| Task 1 | (8:12=2:3); (12:8=3:2); (8:20=2:5) |
| Task 2 | (24:36=2:3) |
| Task 3 | Scale factor (5); water (35) cups |
| Task 4 | (7:9=21:27); (4:5
e12:20) |
| Task 5 | (240/4=60) km/h |
| Task 6 | Offer A ₹240/kg; Offer B ₹230/kg |
| Task 7 | (45/3=15) pages/min |
| Task 8 | (3.25) m (=325) cm |
| Task 9 | (7200) mm (=7.2) m |
| Task 10 | (2.4) km (=2400) m |
| Task 11 | (72) km/h (=20) m/s |
| Task 12 | (4.6) cm at 1:50,000 (=2.3) km |
| Task 13 | (6.4) cm at 1:25,000 (=1.6) km |
| Task 14 | (5.2) cm at 1:100 (=5.2) m |
| Task 15 | Straight line (2.5) km; road route exceeds it by (0.7) km |
| Task 16 | Correct conversion (2.4) m (=240) cm |
| Task 17 | (6:10=3:5), while (10:14=5:7); (18:30) is an equivalent ratio |
| Task 18 | Water (8) cups; total drink (28) cups |

Cumulative answers independently recomputed: walk-to-other transport (2:3), walk-to-total (2:5); cyclist average speed (24) km/h; (0.85) km (=850) m; map distance (2.2) cm at 1:50,000 (=1.1) km; and the counterexample (2:5) versus (5:8).

Also recomputed the principal exposition examples: journeys (40) km/h and (30) km/h; unit prices ₹240/kg and ₹230/kg; (3.6) m (=360) cm; (360) cm (=3.6) m; (2.4) km (=2400) m; (4500) mm (=4.5) m; (72) km/h (=20) m/s; (1) m² (=10{,}000) cm²; (1) m³ (=1{,}000{,}000) cm³; (3.6) cm at 1:50,000 (=1.8) km; and the 1:100 drawing example (=4.7) m.

**Result:** No arithmetic discrepancy found in the recomputed closed tasks, cumulative answers or listed worked examples.

### Units and assumptions

- Checked that each conversion factor is oriented to cancel the unwanted unit.
- Checked both units in the km/h-to-m/s conversion.
- Checked that map and drawing representative fractions compare like units on both sides.
- Checked the distinction between a straight-line map measurement and a route distance.
- Checked that area and volume conversions square and cube the entire length factor.
- Checked the average-speed wording: total distance travelled divided by total elapsed time describes the journey average, not necessarily instantaneous speed.
- Checked the equivalent-ratio argument for a non-zero common scale factor in the stated positive-quantity setting.

## Conceptual/adversarial finding and correction

**Moderate conceptual clarification — meaningful zero in ratios.**

The original §1.4 said that quantities of the same kind using the same unit can be divided to obtain a dimensionless comparison. Algebraically the units can cancel, but that condition alone is not sufficient to make the quotient a meaningful “how many times as much?” comparison. Measurement scales with arbitrary zero points are a counterexample: 20°C is not twice as hot as 10°C.

The chapter's examples use counts and quantities with meaningful zero, so the worked examples were not invalidated. However, the general definition was too broad for a self-contained text. Section 1.4 was revised to explain that unit cancellation does not by itself guarantee a meaningful ratio, give the Celsius counterexample, and state the scope of the chapter's examples.

**Regression check:** Re-fetched the edited chapter and confirmed the new caveat is present in §1.4 while the rest of the notation convention remains intact.

## Source spot-check

- OpenStax, *Prealgebra 2e*, §5.6, “Ratios and Rate”: page opened and inspected. It explicitly covers ratios, rates, unit rates and unit prices, and includes a readiness check. This supports the chapter's treatment of these topics and the value of prerequisite refreshers; it does not establish that this chapter's particular sequence is effective. https://openstax.org/books/prealgebra-2e/pages/5-6-ratios-and-rate
- NIST, “SI Units – Length”: page opened; the metre definition and official unit reference were visible. https://www.nist.gov/pml/owm/si-units-length
- NIST, “Metric (SI) Prefixes”: page opened; official prefix reference inspected. https://www.nist.gov/pml/owm/metric-si-prefixes
- USGS, *USGS Maps Booklet*: the manuscript's cited URL could not be opened in this audit environment. The specific claim that this booklet gives the 1:50,000 example was therefore **not independently confirmed here**. The chapter's scale calculations themselves were recomputed from the representative-fraction definition and are arithmetically correct. Verify or replace the USGS citation before release.

## Internal simulated novice/adversarial read-through

**Reviewer role:** Internal mathematical/editorial reviewer  
**Assumed profile:** Beginner/adult returner with basic whole-number multiplication and division; may need fraction and unit-conversion refreshers  
**Method:** Read the sections in sequence while deliberately checking for undefined assumptions, hidden unit steps, misleading generalisations and plausible novice interpretations.

Findings:
1. The entry repair for multiplication/division and equivalent fractions provides enough local explanation to follow the later common-factor steps at the stated level.
2. Unit cancellation is consistently shown in the main conversion examples; the unit orientation is not left as a decimal-moving rule.
3. The phrase “same kind and same unit” in the ratio definition could invite an invalid temperature-ratio interpretation. Corrected as described above.
4. The USGS source claim needs a successful source check; no unsupported confirmation is recorded.
5. The draft still lacks exact outcome-level IDs, and the candidate concept IDs are not proof that the chapter's scope matches the workbook.

This simulation is an editorial thought exercise. It is not actual learner feedback, a usability study or empirical evidence.

## Checks not performed

- No independent human mathematics educator review or second-person answer-key recomputation.
- No cell-by-cell extraction or review of the curriculum workbook; exact outcome and prerequisite IDs remain unresolved.
- No full review of the entire chapter sequence or final Volume 01 placement.
- No full historical or domain-specialist review of every contextual claim.
- No visual design, typesetting, PDF/EPUB rendering, screen-reader or assistive-technology inspection.
- No automated link checker, build, lint, format or repository-wide regression run.
- No specialist review; seek qualified mathematics review before approval as required by the manuscript's release checklist.
- No external learner testing, interviews, surveys or user-validation activity.

## Disposition

The separate recomputation found no arithmetic error in the checked tasks and examples. One conceptual overgeneralisation about ratios was corrected in the manuscript. The USGS source attribution, outcome/prerequisite mapping, human mathematics review, second-person answer-key check, rendered accessibility and technical checks remain open.

**Permitted status wording:** “First manuscript draft with an internal arithmetic and conceptual audit; one conceptual clarification applied; independent human and release checks remain pending.”

**Not permitted:** “Learner-tested”, “user-validated”, “empirically validated”, “fully verified” or “publication-ready”.
