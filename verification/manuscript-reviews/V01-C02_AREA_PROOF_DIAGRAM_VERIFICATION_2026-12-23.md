# Internal visual and geometric verification — V01-C02 area-rearrangement proof

**Review date:** 23 December 2026  
**Target manuscript:** `manuscripts/volume-01-foundations/V01-C02-pythagorean-theorem-discovery-to-proof.md`  
**Asset:** `assets/visuals/V01-C02-FIG01-pythagorean-area-rearrangement.svg`  
**Review type:** Internal source-level geometry and accessibility-description check  
**Status:** Diagram source integrated; rendered-format and specialist review remain outstanding.

## 1. Purpose

The 16 December source audit and the 22 December answer-key recomputation both identified the area-rearrangement proof's missing diagram/representation as a publication blocker. This unit adds one labelled, editable SVG diagram and integrates it into the proof. It does not claim specialist approval or rendered-output verification.

## 2. Construction encoded in the SVG

The outer square has vertices `(70,55)`, `(590,55)`, `(590,575)`, and `(70,575)`, so its side length in drawing coordinates is 520 units.

The four right triangles are represented by these vertex triples:

- `(70,55), (382,55), (70,263)`
- `(590,55), (590,367), (382,55)`
- `(590,575), (278,575), (590,367)`
- `(70,575), (70,263), (278,575)`

Every triangle has perpendicular legs of 312 and 208 drawing units. The outer side is therefore (312+208=520). The four triangles are congruent: each is a rotation of the same right triangle.

Their hypotenuses form the central quadrilateral with vertices:

`(382,55), (590,367), (278,575), (70,263)`.

The consecutive side vectors, in order, are `(208,312)`, `(-312,208)`, `(-208,-312)`, and `(312,-208)`. Each has squared length:

[
208^2+312^2=43{,}264+97{,}344=140{,}608.
]

Adjacent side vectors have dot product zero, for example:

[
(208)(-312)+(312)(208)=0.
]

The same calculation holds at each vertex by rotation. Thus the central quadrilateral has four equal sides and four right angles: it is a square. Its side is the common hypotenuse (c), so its area is (c^2).

This coordinate check validates the geometry encoded by the SVG source. It is not a substitute for inspecting the rendered diagram at publication size.

## 3. Partition and area reasoning

The four triangles are placed at the four outer corners. Their legs lie on the boundary of the outer square; their hypotenuses are the four inner edges. The central square occupies the remaining central region. The intended partition has no overlap and leaves no gap.

The area identity represented by the diagram is:

[
(a+b)^2=4left(\fracrac12 abight)+c^2
=2ab+c^2.
]

Expansion and cancellation then give:

[
a^2+2ab+b^2=2ab+c^2
quadLongrightarrowquad
a^2+b^2=c^2.
]

The diagram is illustrative: the drawing uses leg proportions 312:208 (3:2), but the proof applies to arbitrary positive leg lengths (a,b). The manuscript's complementary-angle argument, not the particular drawing proportions, establishes the central right angles for the general construction.

## 4. Accessibility and source checks

- The SVG includes a `title` and a `desc` identifying the four congruent right triangles, the outer square and the central square.
- The Markdown image has alternative text describing the mathematical arrangement.
- Leg labels (a) and (b), hypotenuse label (c), central-square area (c^2), outer side (a+b), and right-angle labels are included.
- The diagram source is plain SVG and remains editable as text.
- The manuscript now points to the SVG using a repository-relative path.
- The duplicated sentence that previously repeated the central-square conclusion has been removed from the construction bullets.

## 5. Exact checks performed

- Re-fetched the SVG and manuscript from the dated review branch after the edits.
- Checked that the SVG contains four triangle polygons and one central-square polygon.
- Checked all four triangle vertex triples and their leg lengths.
- Recomputed the central side-length square and adjacent-side dot product.
- Checked that the outer side equals the sum of the two leg lengths in drawing coordinates.
- Checked the SVG title/description and Markdown alternative text.
- Checked that the manuscript embeds the exact asset path.
- Checked that the proof still states the complementary-angle justification and proceeds to both area expressions and the algebraic conclusion.

## 6. Not performed

- No SVG rendering or visual inspection in a browser, PDF or EPUB.
- No print-size legibility, colour-contrast or screen-reader test.
- No TeX compilation or full publication build.
- No independent human geometry-specialist review.
- No workbook-level GEO-005/outcome mapping.
- No external learner testing, interviews, surveys or usability study.

## 7. Disposition

The SVG source's coordinate geometry is internally consistent with the intended four-triangle rearrangement, and it is integrated into the manuscript. The diagram remains **not publication-approved** until rendered-format, accessibility and specialist checks are completed and the curriculum placement is confirmed. This is an internal source-level check only.
