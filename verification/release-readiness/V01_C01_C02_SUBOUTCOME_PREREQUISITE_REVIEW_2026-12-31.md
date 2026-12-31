# V01-C01 / V01-C02 Sub-Outcome and Prerequisite Review
## Mathematics, Understood — 31 December 2026

**Status:** Internal desk review; proposed instructional decomposition; not educator-approved.  
**Scope:** The two proposed v0.1 modules only.  
**Workbook:** `Mathematics_Understood_Master_Curriculum_Map_v0.3.xlsx`  
**Workbook bytes:** 97,615  
**Workbook SHA-256:** `1db7f10b5ca6608bd22b4182c3663f89c06306921b4723d130cc4739151e1204`  
**Extraction:** Schema v2, GitHub Actions artifact ID `18204714969`, generated 30 December 2026.  
**Prior focused crosswalk:** `V0.1_WORKBOOK_TO_MANUSCRIPT_CROSSWALK_2026-12-29.md` on the PR #30 branch.

## 1. Purpose and decision boundary

The 29 December crosswalk identified two specific gaps: V01-C01 uses decimals without an explicit FND-010 entry check/repair; V01-C02 uses square roots without an explicit square-root repair and includes FND-006 as a broad prerequisite although its current theorem/proof work does not yet teach coordinate distance.

This addendum makes the dependency reasoning more precise by separating **proposed instructional sub-outcomes** from the workbook's existing concept-cluster outcomes. The labels below (C01-A, C01-B, etc.) are local review labels only. They are not official curriculum IDs and must not be copied into the workbook as approved identifiers without a later decision.

No workbook cell or manuscript was edited in this review. Existing edge classifications remain provisional. This is not a full audit of the 273 dependency edges.

## 2. Source records inspected

The schema-v2 extract was downloaded from GitHub Actions and inspected. Its source fingerprint matches the current main-branch workbook blob previously retrieved from GitHub.

| Sheet | Source rows | Relevant records |
|---|---:|---|
| Concept Inventory | 5–108 | FND-006 row 10; FND-010 row 14; FND-011 row 15; FND-013 row 17; FND-014 row 18; GEO-002 row 42; GEO-003 row 43; GEO-005 row 45 |
| Dependencies | 5–277 | EDGE-013–019 rows 17–23; EDGE-081–083 rows 85–87; EDGE-087–088 rows 91–92 |
| Dependency Review | 5–277 | Corresponding rows 85–87 and 91–92; all five remain classified UNREVIEWED in the preliminary review column |

The workbook describes:
- **FND-010:** connect decimal notation to place value and fractions; calculate and estimate with decimals.
- **FND-011:** compare quantities multiplicatively and calculate ratios, rates and unit rates with units.
- **FND-013:** convert units, track dimensions and assess unit plausibility.
- **FND-014:** interpret powers and roots and use exponent notation.
- **FND-006:** represent signed integers, opposites, order and distance from zero.
- **GEO-002:** classify polygons/triangles and use angle-sum and related relationships.
- **GEO-003:** select and justify perimeter, area, surface-area and volume formulas.
- **GEO-005:** apply and derive the Pythagorean theorem in appropriate settings and connect it to distance.

## 3. V01-C01 — Ratios, Rates and Measurement

### 3.1 Proposed instructional sub-outcomes

| Local review label | Intended reader performance | Workbook anchor | Entry/support decision |
|---|---|---|---|
| C01-A — Multiplicative comparison | Distinguish additive difference from a part-to-part or part-to-whole ratio; express and simplify ratios | FND-011, Concept Inventory row 15 | FND-004 and fraction knowledge are relevant. FND-010 is needed where decimal quantities are used, but not necessarily for every integer-only ratio example. |
| C01-B — Rates and unit rates | Interpret a rate as a quotient of differently labelled quantities; calculate and compare unit rates with units | FND-011, row 15 | FND-004 and FND-008 support the arithmetic/fraction work. Decimal arithmetic is needed for the manuscript's decimal-valued examples unless repaired locally. |
| C01-C — Measurement and conversion | Set up conversion factors, preserve units and check dimensional plausibility | FND-013, row 17 | FND-011 and FND-005 are listed supports/prerequisites in the workbook. Teach the conversion-factor method explicitly. |
| C01-D — Scale and distance interpretation | Interpret a stated map/drawing scale, calculate represented length and distinguish straight-line distance from route distance | FND-011/FND-013 plus world-connection records | Contextual transfer from ratio and measurement outcomes; do not imply map scale gives route distance. |

### 3.2 FND-010 decimal dependency

The workbook lists FND-010 as a core prerequisite of FND-011 through EDGE-015 (Dependencies row 19). The chapter uses decimal quantities in its rate and measurement examples. Therefore the full chapter route must either:

1. provide a short entry diagnostic for decimal place value and decimal multiplication/division, followed by a self-contained repair for any gap; or
2. constrain the initial examples and stated entry assumptions so no unrepaired decimal operation is required.

The first option is the stronger independent-study design because the existing chapter intentionally includes decimal-valued quantities. The repair should include:
- interpreting tenths/hundredths as place-value and fractional quantities;
- multiplying/dividing decimal quantities, with an estimate before calculation;
- keeping units attached to the measured quantity;
- checking the result's magnitude and unit.

A diagnostic answer key must route errors to the relevant explanation; it must not merely score the reader. A complete worked example and a fresh retry task should follow the repair.

### 3.3 Dependency disposition

| Edge | Current relation | Desk-review disposition | Reason |
|---|---|---|---|
| EDGE-013: FND-004 → FND-011 | Core / presumed | Retain provisionally | Whole-number operations support ratio/rate calculations. |
| EDGE-014: FND-008 → FND-011 | Core / presumed | Retain provisionally | Fraction equivalence and division are used in ratio/rate work; local review should specify the minimum fraction outcomes. |
| EDGE-015: FND-010 → FND-011 | Core / presumed | Retain for the full decimal-inclusive module; allow local repair | Decimal-valued quantities appear in the chapter. The entry diagnostic/repair closes the self-study gap without requiring the reader to leave the chapter. |
| EDGE-018: FND-011 → FND-013 | Core / presumed | Retain provisionally | Rates and multiplicative comparison support conversion-factor and unit-rate reasoning. |
| EDGE-019: FND-005 → FND-013 | Core / presumed | Retain provisionally | Estimation and error sense support plausibility checks; the chapter should show the estimate before exact conversion. |

These are reasoned recommendations, not approved changes to the dependency graph. A specialist curriculum reviewer should confirm whether the edge types should remain core or be split by sub-outcome.

## 4. V01-C02 — Pythagoras: From a Pattern to a Proof

### 4.1 Proposed instructional sub-outcomes

| Local review label | Intended reader performance | Workbook anchor | Entry/support decision |
|---|---|---|---|
| C02-A — Recognise and state | Identify a right triangle, its legs and hypotenuse; state the theorem with the right-angle condition | GEO-005, row 45; GEO-002, row 42 | Basic triangle classification and angle language are relevant. State all hypotheses explicitly. |
| C02-B — Understand and prove | Explain the area relationship and follow/reconstruct a valid area-rearrangement proof | GEO-005 proof expectation; GEO-003 area support, row 43 | GEO-003 can be taught as a local bridge: square and triangle area formulas must be explained before the proof. It need not be a hard entry gate if the lesson supplies that bridge. |
| C02-C — Find a missing side | Apply the theorem to a right triangle and interpret the positive length solution | GEO-005, row 45 | Add a local square-root repair from FND-014, row 18, before asking readers to invert a square. |
| C02-D — Prove the converse | Use the side-length equality to establish that a non-degenerate triangle is right-angled, with all hypotheses stated | GEO-005, row 45 | Requires the relevant triangle/congruence reasoning to be taught or repaired locally; do not assume that a numerical pattern proves the converse. |
| C02-E — Coordinate distance (future scope) | Calculate distance between points using signed coordinate differences and the Pythagorean theorem | GEO-005's broader distance wording; later coordinate-geometry material | This is not demonstrated by the current theorem/converse module. Treat as a separately scoped extension, not silently included in C02-A–D. |

### 4.2 FND-006 is sub-outcome-specific, not a blanket gate

EDGE-088 (FND-006 → GEO-005; Dependencies row 92) is currently a core/presumed prerequisite. FND-006 concerns signed integers, opposites, order and distance from zero.

For C02-A through C02-D as scoped above, the calculations use positive side lengths. The area proof, missing-side tasks and converse test do not intrinsically require signed-coordinate subtraction. Thus the current evidence does not justify FND-006 as a hard entry gate for the theorem/proof/converse route.

FND-006 becomes relevant to C02-E, where coordinate differences may be negative before their squared contributions are combined. The distance formula itself also requires coordinate-plane conventions and the right-triangle construction.

**Recommendation:** retain EDGE-088 as provisional in the workbook until a curriculum decision can split GEO-005's broad outcome. Then attach FND-006 to the coordinate-distance sub-outcome, or make it a local bridge where the coordinate extension is taught. Do not remove the relationship from the workbook solely because it is unnecessary for the narrower current manuscript.

### 4.3 Square-root support from FND-014

The current workbook does not list FND-014 as a GEO-005 core prerequisite. However, C02-C uses the inverse operation of squaring. The manuscript's quick repair currently addresses squares and areas but does not fully teach square-root interpretation/calculation.

**Recommendation:** provide a local FND-014 bridge before missing-side tasks. It should explain:
- (x^2=n) and the meaning of (sqrt n);
- why a side length is non-negative and therefore uses the principal non-negative square root;
- exact square roots and a sensible estimate for a non-square value;
- checking a proposed root by squaring it.

This is a co-taught repair/support relationship, not yet a reason to add FND-014 as a global hard prerequisite. The lesson should include a complete worked example and a fresh self-check with a full solution.

### 4.4 GEO-002 and GEO-003

- **GEO-002 → GEO-005 (EDGE-087):** keep provisional. Recognising triangles and the right-angle condition is necessary for a correct theorem statement. Whether the entire GEO-002 cluster is necessary for every C02 sub-outcome depends on the exact sub-outcomes and the local teaching supplied. A broad cluster should not be used as a gate if only a small subset of its outcomes is required.
- **GEO-003 → GEO-005 (not currently listed as an edge):** use as a local bridge/support for the area-rearrangement proof. The parent lesson's area repair is the appropriate self-study route. This does not imply all perimeter, surface-area and volume outcomes are prerequisites for Pythagoras.

## 5. Proposed map treatment

Do not edit the v0.3 workbook until the sub-outcome decomposition is accepted. At the next curriculum-map revision:

1. retain FND-010 → FND-011 as a core relationship for the decimal-inclusive C01 route, while allowing a local diagnostic/repair path;
2. record FND-014 as a local bridge/support for C02 missing-side calculations rather than automatically adding a global prerequisite edge;
3. split GEO-005 into theorem/proof/converse and coordinate-distance outcomes before deciding the scope of EDGE-088;
4. retain GEO-002 provisionally but review its minimum necessary triangle/angle outcomes;
5. record GEO-003 as a local bridge for the area proof, not a global prerequisite for every GEO-005 outcome;
6. assign stable outcome IDs only after the outcome wording and scope are accepted.

The learning map should distinguish **hard prerequisite**, **locally repaired prerequisite**, **co-taught support**, and **helpful/contextual connection**. A single broad concept cluster may contain outcomes with different dependency profiles.

## 6. Internal QA performed

- Downloaded the 30 December GitHub Actions artifact and inspected its schema-v2 JSON and Markdown reports.
- Confirmed the source workbook fingerprint in the artifact: 97,615 bytes; SHA-256 `1db7f10b5ca6608bd22b4182c3663f89c06306921b4723d130cc4739151e1204`.
- Rechecked the current main-branch workbook blob SHA from GitHub: `de31b4ca1f3c80e499beaa2fa2fae59f4abbc144`, matching the workbook identity previously used by the extraction run.
- Inspected the relevant Concept Inventory, Dependencies and Dependency Review rows listed in §2.
- Checked that the five dependency-review rows (EDGE-081–083, EDGE-087–088) are still marked UNREVIEWED in the preliminary classification field.
- Compared the proposed sub-outcome decomposition with the 29 December crosswalk's recorded manuscript scope and gaps.
- Checked that the recommendations do not silently change the workbook or promote AI-assisted preliminary classifications to educator-approved status.

## 7. Not performed / remaining uncertainty

- No complete re-read or new mathematical recomputation of the two manuscripts was performed in this unit.
- No workbook formula recalculation or workbook edit.
- No complete audit of all 273 edges.
- No second-person or specialist mathematics-educator review.
- No rendered PDF/EPUB, accessibility, automated link/build/regression or offline-package checks.
- No external learner testing, recruitment, interview, survey, observation or usability study; none is required.
- No claim of learner validation, educational effectiveness or final curriculum approval.

**Disposition:** The sub-outcome-specific dependency questions are now explicit enough for focused review. C01's decimal repair is a clear self-study completeness requirement. C02's FND-006 dependency should be scoped to coordinate distance, while FND-014 should be supplied as a local square-root bridge for the current missing-side work. All map changes remain proposals pending qualified curriculum review.
