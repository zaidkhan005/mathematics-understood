# PILOT-GEO-01 — From observed pattern to proof: the Pythagorean theorem
## Design brief v0.2

**Status:** Internal design prototype brief only — not a complete lesson or externally tested material  
**Proposed stage:** Geometry and proof  
**Candidate concept ID:** GEO-005 (Pythagorean theorem and distance), subject to confirmation against the current Concept Inventory  
**Supporting knowledge:** Basic area, square numbers, arithmetic and right-triangle vocabulary; exact supporting concept IDs must be checked against the workbook before drafting.  
**World-connection ID:** WCON-016 (architecture, scale drawings and geometry)

---

## 1. Why this pilot

A reader may notice that 3² + 4² = 5² and 5² + 12² = 13² without understanding why the Pythagorean theorem is true for every right triangle. This internal prototype is designed to teach a central mathematical habit: examples can suggest a conjecture, but a proof must establish the general statement.

The design uses investigation to motivate the theorem, then switches to explicit proof instruction. It does not leave the learner to discover a proof without support.

## 2. Intended learning outcomes

The learner should be able to:

1. Identify the hypotenuse and legs of a right triangle.
2. Test numerical examples using square areas.
3. State the theorem with its right-angle hypothesis.
4. Explain why several successful examples do not prove a universal statement.
5. Follow and reconstruct an area-rearrangement proof.
6. Identify where each equality in the proof comes from.
7. Use the theorem in a new measurement problem and check whether the answer is reasonable.

## 3. Entry diagnostic and repair design

Check:

- identifying a right angle in a diagram and naming the opposite side;
- calculating simple squares and square roots;
- calculating the area of a square and triangle;
- expanding (a+b)² only if the selected proof uses algebraic expansion.

A learner who lacks a relevant skill should receive a local explanation and a changed retry task. Do not assume advanced algebra or prior proof-writing fluency as a blanket entry requirement.

## 4. Suggested opening: pattern and conjecture

Ask the learner to calculate:

- 3² + 4² and compare it with 5²;
- 5² + 12² and compare it with 13²;
- 6² + 8² and compare it with 10².

Then give a triple that does not satisfy the relation, such as 2, 3 and 4, and ask what can be concluded.

The purpose is to formulate a conjecture for right triangles—not to imply that arbitrary triples must satisfy it. Explicitly ask: “Do three examples prove the statement for every right triangle?” The answer is no.

## 5. Formal theorem

For a right triangle whose perpendicular legs have lengths a and b and whose hypotenuse has length c,

a² + b² = c².

State that the right-angle condition matters. Do not present the formula as a rule for any three sides of any triangle.

## 6. Proposed area proof

Construct a large square of side length a+b. Place four congruent right triangles inside it, each with legs a and b and hypotenuse c, so that their hypotenuses surround a central square of side c.

The area of the large square is:

(a+b)².

The total area of the four triangles is:

4 × (ab/2) = 2ab.

The central square has area:

c².

Since the four triangles and the central square exactly partition the large square:

(a+b)² = 2ab + c².

Expanding the left side gives:

a² + 2ab + b² = 2ab + c².

Subtract 2ab from both sides:

a² + b² = c².

The complete lesson must include a precise diagram or an accessible verbal/coordinate description that makes clear why the central region is a square: each side is a hypotenuse of length c, and adjacent acute angles of the original right triangles are complementary, so each central angle is 90 degrees.

The diagram must label all four triangles and the side lengths. A learner must not have to infer the partition from an unclear picture.

## 7. Historical and architectural context

Use a building diagonal, a roof brace or a rectangular floor plan to motivate why a diagonal length is useful. Do not claim that one building tradition or one named individual invented the theorem.

A historical connection can be researched later, but any chronology or priority claim requires careful sourcing. The mathematical proof should be complete without the learner needing historical background.

## 8. Practice, hints and error diagnosis

Practice sequence:

- identify the hypotenuse in rotated diagrams;
- calculate missing sides when two sides are known;
- explain why a non-right triangle does not automatically satisfy the formula;
- reconstruct the area proof with missing steps;
- critique an argument that checks only the 3–4–5 and 5–12–13 examples;
- solve a changed construction or diagonal task and state the unit.

Error codes:

| Error code | Likely difficulty | Follow-up |
|---|---|---|
| G1 | Names a leg as the hypotenuse | Rotate the diagram and locate the side opposite the right angle |
| G2 | Applies the theorem to a non-right triangle | Ask the learner to identify the theorem's hypothesis |
| G3 | Squares the wrong side | Label a, b and c before substituting |
| G4 | Treats numerical examples as a proof | Ask what all right triangles have in common and what the argument must establish |
| G5 | Cannot see why the centre is a square | Recheck side lengths and the complementary acute angles |
| G6 | Makes an invalid area equality | Identify the exact pieces that partition the large square |

Graduated hints:

- **H1:** Draw the large square and identify four equal right triangles.
- **H2:** Compare the area of the large square with the areas of the four triangles and the central region.
- **H3:** Write (a+b)² = 4(ab/2) + central area.
- **H4:** Use the central square's area c² and simplify.
- **Full solution:** Explain the geometry of the partition and each algebraic equality.

## 9. Mastery evidence

The learner should independently:

- state the theorem with its right-angle condition;
- distinguish an example from a general proof;
- explain the area partition in words or a valid diagram;
- reconstruct the algebraic steps without skipping the justification;
- solve a new application and check the result.

If the learner can calculate a missing side but cannot explain the proof, record procedural success separately from proof understanding.

## 10. Internal review questions

Apply the internal QA protocol and check:

- whether the written explanation explicitly distinguishes a numerical example from a universal proof;
- whether the verbal diagram description and accessible alternative communicate the partition unambiguously;
- whether the proof establishes why the central region is a square, including its side lengths and right angles;
- whether every equality is justified and the proof can be reconstructed from the supplied steps;
- whether the practice includes a changed orientation and a contextual diagonal problem, with complete solutions.

Use a simulated novice read-through only as an internal editorial simulation. It is not an observation of an actual learner. Apply [Self-Study Benchmark and Internal QA Protocol v1.0](../../verification/self-study-quality/SELF_STUDY_BENCHMARK_AND_INTERNAL_QA_PROTOCOL_v1.0.md).

**Unresolved:** exact supporting IDs, proof diagram and accessibility alternative, source review for any historical insert, full task/solution set, mathematical proof audit and educator/specialist review.
