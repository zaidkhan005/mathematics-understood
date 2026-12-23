# V01-C02 — Exact area-partition and proof-logic audit

**Date:** 2026-12-23  
**Target manuscript:** `manuscripts/volume-01-foundations/V01-C02-pythagorean-theorem-discovery-to-proof.md`  
**Diagram:** `assets/visuals/V01-C02-FIG01-pythagorean-area-rearrangement.svg`  
**Audit type:** Internal exact-coordinate and proof-structure check  
**Status:** Targeted checks pass; this is not specialist approval or publication approval.

## 1. Claim under review

For a Euclidean right triangle with positive perpendicular legs (a,b) and hypotenuse (c), the area-rearrangement diagram supports

\[
(a+b)^2=4\left(\frac{ab}{2}\right)+c^2,
\]

and therefore

\[
a^2+b^2=c^2.
\]

The audit checks that the particular SVG coordinates encode four congruent right triangles and a central square that exactly partition the outer square. It does not treat the diagram alone as a proof; the text must also explain the right-angle and area-equality reasoning.

## 2. Coordinate model

The SVG outer square has vertices

\[
(70,55), (590,55), (590,575), (70,575).
\]

Its side length is

\[
590-70=575-55=520=312+208.
\]

The four triangle polygons are:

- ((70,55),(382,55),(70,263))
- ((590,55),(590,367),(382,55))
- ((590,575),(278,575),(590,367))
- ((70,575),(70,263),(278,575))

Each has perpendicular leg lengths (312) and (208). Thus each triangle is right-angled and congruent to the other three by SAS: the corresponding perpendicular legs are equal and the included angle is 90°.

The central polygon is

\[
(382,55), (590,367), (278,575), (70,263).
\]

## 3. Central-square check

Its consecutive side vectors are

\[
(208,312), (-312,208), (-208,-312), (312,-208).
\]

Every side has squared length

\[
208^2+312^2=43,264+97,344=140,608.
\]

The dot product of the first two consecutive side vectors is

\[
208(-312)+312(208)=0.
\]

The same equality holds at each vertex by the fourfold rotational symmetry visible in the listed vectors. Hence all four sides are equal and each interior angle is a right angle: the central quadrilateral is a square. Its side is the common hypotenuse length (c), so its area is (c^2).

An equivalent angle argument for the prose is that each central angle is the sum of the two acute angles of one of the congruent right triangles; those acute angles are complementary and sum to (90^\circ).

## 4. Exact area-partition check

One triangle has area

\[
\frac12(312)(208)=32,448.
\]

The four triangles therefore have total area

\[
4(32,448)=129,792.
\]

The central square area, independently computed from its side vectors, is

\[
140,608.
\]

Their sum is

\[
129,792+140,608=270,400.
\]

The outer square area is

\[
520^2=270,400.
\]

Thus the component areas sum exactly to the outer-square area. The SVG's four triangle polygons and central polygon share their boundary segments and lie within the outer square; the coordinate construction and exact area equality support the stated no-gap/no-overlap partition. This is a source-coordinate check, not a substitute for visual rendering.

The same identity in symbolic side lengths is

\[
(a+b)^2=4\left(\frac12 ab\right)+c^2.
\]

Expanding and subtracting (2ab) gives

\[
a^2+2ab+b^2=2ab+c^2
\quad\Longrightarrow\quad
\boxed{a^2+b^2=c^2}.
\]

## 5. Proof-logic review

The proof is valid provided the lesson makes all of these dependencies explicit:

1. (a,b>0), and the four small regions are congruent copies of the original right triangle.
2. The outer square has side (a+b), not (a+b+c).
3. Each small triangle has area (ab/2).
4. The central sides are the four hypotenuses, each of length (c).
5. The central quadrilateral is shown to have right angles; equal sides alone would establish only a rhombus, not a square.
6. The four triangles and central square partition the outer square.
7. Equating areas and simplifying yields the theorem.

The current lesson's complementary-angle explanation addresses item 5. The SVG's polygon coordinates and area check address items 1–6 at source level. The algebra in item 7 is exact.


## 6. Additional release-contract findings

Two gaps remain outside the area-partition identity itself:

1. **The converse is absent.** A search of the complete current V01-C02 manuscript found no converse statement or proof. The proposed v0.1 scope for this unit explicitly calls for a converse/boundary discussion. Add a clearly bounded treatment before claiming the chapter satisfies that scope: for a triangle with side lengths (a,b,c), with (c) the longest side, explain that (a^2+b^2=c^2) implies the angle opposite (c) is a right angle (using the converse of the Pythagorean theorem, e.g. a construction plus SSS congruence or the cosine rule, with prerequisites stated). Do not silently imply that the forward theorem alone establishes the converse.
2. **Math-markup convention is unresolved.** The manuscript source uses square-bracketed display expressions and parenthesized inline expressions around mathematical notation. No TeX/Markdown math renderer or publication build was run in this audit. Confirm the actual publication toolchain supports this convention, or normalize expressions to the project's supported math delimiters and inspect the rendered output.

These are release-scope and publication-format findings, not counterexamples to the area proof audited above.

## 7. QA performed

- Re-fetched the current manuscript and SVG from the PR #22 head branch before this audit.
- Recomputed all four triangle leg lengths from the SVG coordinates.
- Recomputed the outer-square side and area.
- Recomputed all four central side vectors, their squared lengths and an adjacent-side dot product.
- Used rotational symmetry of the explicit vertex sequence to verify the same perpendicularity at all central vertices.
- Recomputed one-triangle area, four-triangle total area and central-square area.
- Confirmed exact area conservation: (129,792+140,608=270,400=520^2).
- Re-derived the symbolic area identity and final theorem.
- Checked the lesson's stated complementary-angle justification against the diagram's geometry.

## 8. Not performed / limitations

- No browser rendering, print-size visual inspection, PDF/EPUB export or screen-reader test.
- No TeX compilation, automated link check, repository build or CI run.
- No independent human mathematics/geometry specialist review or second-person review.
- No workbook worksheet/cell-level extraction or GEO-005 outcome reconciliation.
- No external learner testing, recruitment, interview, survey or usability study; none is conducted or required by the current proposed governance.

Coordinate and area checks do not verify final rendered appearance, accessibility, or pedagogical effectiveness.

## 9. Disposition

**Targeted source-level geometry and proof-logic checks: pass.** No mathematical defect was found in the area identity or in the exact coordinate construction. The chapter remains **not publication-approved** pending rendered-format inspection, curriculum crosswalk, broader chapter QA and appropriate human specialist review.
