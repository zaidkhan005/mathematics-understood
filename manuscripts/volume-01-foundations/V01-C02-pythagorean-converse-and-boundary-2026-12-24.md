# V01-C02 extension: the converse and the boundary of the Pythagorean theorem

**Status:** Self-study content extension; internally checked, not publication-approved.  
**Parent unit:** [Pythagoras: from a pattern to a proof](V01-C02-pythagorean-theorem-discovery-to-proof.md)  
**Purpose:** Complete the converse/boundary treatment identified in the 23 December proof audit.

## 1. The question in the other direction

The Pythagorean theorem says:

> If a triangle is right-angled, then the squares of the two shorter sides add to the square of the longest side.

In symbols, if the legs are (a,b) and the hypotenuse is (c), then
[
a^2+b^2=c^2.
]

Can we reverse the reasoning? If the side lengths of a triangle satisfy this equation, must the angle opposite the longest side be a right angle?

Yes. This reverse statement is called the **converse of the Pythagorean theorem**. A theorem and its converse are different logical claims: proving the first does not automatically prove the second.

## 2. Converse theorem

**Converse.** Let a non-degenerate triangle in the Euclidean plane have side lengths (a,b,c), where (c) is the longest side. If
[
a^2+b^2=c^2,
]
then the angle opposite side (c) is (90^circ).

Here, *non-degenerate* means the three points do not lie on one straight line; the side lengths form an actual triangle. The sides are positive.

### Proof by construction and SSS congruence

1. Start with the given triangle. Its side lengths are (a,b,c), and (c) is opposite the angle we want to identify.
2. Construct a second triangle with two perpendicular sides of lengths (a) and (b). This is possible in Euclidean geometry: draw a right angle and mark the two positive lengths along its perpendicular arms.
3. Let the third side of this constructed right triangle have length (d). By the Pythagorean theorem already proved in the parent lesson,
   [
   d^2=a^2+b^2.
   ]
4. The given condition says (a^2+b^2=c^2). Therefore (d^2=c^2). Since (d) and (c) are positive lengths, (d=c).
5. The original triangle and the constructed right triangle therefore have the same three side lengths: (a,b,c). They are congruent by the **side-side-side (SSS) congruence criterion**.
6. Corresponding angles in congruent triangles are equal. The angle opposite the side of length (c) in the constructed triangle is (90^circ). Hence the angle opposite (c) in the original triangle is also (90^circ).

This proves the converse. Notice the dependency: the proof uses the forward Pythagorean theorem, positive lengths, Euclidean construction and SSS congruence. It is not a repetition of the forward area proof.

## 3. Worked example: recognise a right triangle from its sides

A triangle has side lengths (9), (12) and (15) cm. Determine whether it is right-angled.

**Step 1 — identify the candidate longest side.** The longest side is (15) cm, so it is the candidate (c).

**Step 2 — test the equality.**
[
9^2+12^2=81+144=225
]
and
[
15^2=225.
]

Thus (9^2+12^2=15^2).

**Step 3 — apply the converse.** The three lengths form a triangle because (9+12>15), and the equality holds with the longest side on its own side of the equation. The converse therefore proves that the angle opposite the (15) cm side is (90^circ).

**Conclusion:** the triangle is right-angled. The equality is not merely a numerical coincidence; the converse supplies the geometric conclusion.

## 4. Boundary: what the equation does and does not tell us

The forward theorem and its converse together give a test for right-angled triangles in ordinary Euclidean geometry:

- Right-angled triangle with legs (a,b), hypotenuse (c) ⇒ (a^2+b^2=c^2).
- Actual triangle with longest side (c) and (a^2+b^2=c^2) ⇒ the angle opposite (c) is right.

The order of the sides matters when using the test. Identify the longest side first, and compare its square with the sum of the squares of the other two.

### A valid triangle that fails the test

Consider side lengths (5,6,8). They form a triangle because (5+6>8). The longest side is (8), but
[
5^2+6^2=25+36=61
]
whereas
[
8^2=64.
]
Since 61 ≠ 64, the triangle cannot be right-angled: if it were, the forward Pythagorean theorem would require equality. The converse test therefore correctly rejects it.

### A common trap: testing the wrong side

For a proposed triple, do not choose whichever side makes the arithmetic look convenient. The side tested alone must be the longest side. For example, in a right triangle the hypotenuse is necessarily the longest side. A calculation that places a shorter side alone on the right of the equation does not establish a right angle.

### What is outside this test?

This test is stated for actual, non-degenerate triangles in the Euclidean plane. It is not a general rule for arbitrary triples of numbers, shapes on curved surfaces, or physical measurements with uncontrolled error. If lengths are measured approximately, a small numerical mismatch may reflect measurement uncertainty; it does not turn an approximate observation into an exact proof. This unit does not develop the cosine rule or classify all acute and obtuse triangles.

## 5. Practice

Try each question before reading the hints.

**1. Converse check.** A triangle has sides (8), (15) and (17) cm. Is it right-angled? If so, state which angle is right and justify the conclusion.

**2. Reject a false inference.** A triangle has sides (5), (6) and (8). A learner says it is right-angled because (5+6) is close to (8). Explain the error and perform the correct test.

**3. Find the missing side, then classify.** A triangle has side lengths (7), (24) and (x), with (x) the longest side. It is known that the triangle is right-angled. Find (x), and explain why the converse is not the result being used in the calculation.

**4. Transfer — a diagonal brace.** A rigid triangular brace has measured side lengths (10), (24) and (26) cm. Under an exact Euclidean model, determine whether the angle between the (10) cm and (24) cm sides is a right angle. State one limitation when applying this conclusion to a real manufactured brace.

## 6. Graduated hints

| Question | Hint 1 | Hint 2 | Hint 3 |
|---|---|---|---|
| 1 | Find the longest side. | Compare (8^2+15^2) with (17^2). | Both equal (289); use the converse. |
| 2 | Addition of side lengths is not the theorem. | Compare (5^2+6^2) with (8^2). | (61
e64), so the converse gives no right-angle conclusion. |
| 3 | Use the forward theorem because the triangle is already known to be right. | Write (7^2+24^2=x^2). | (49+576=625), so (x=25). |
| 4 | The longest side is the candidate hypotenuse. | Compare (10^2+24^2) with (26^2). | Both equal (676); the converse identifies the angle opposite 26 cm as right. |

## 7. Complete solutions

**1.** The longest side is (17) cm. Calculate
[
8^2+15^2=64+225=289=17^2.
]
The side lengths form a triangle because (8+15>17). By the converse, the angle opposite the (17) cm side is (90^circ).

**2.** “Close to” is not equality, and adding side lengths is not the Pythagorean test. The correct comparison is
[
5^2+6^2=25+36=61,qquad 8^2=64.
]
Since (61
e64), the converse cannot establish a right angle. The triangle is not right-angled. (The converse is an if-condition: when the equality holds, rightness follows. When it does not hold, rightness does not follow.)

**3.** The triangle is already known to be right-angled, so use the forward theorem:
[
7^2+24^2=x^2,
]
[
49+576=625=x^2,
]
[
x=sqrt{625}=25.
]
The positive root is selected because (x) is a length. The forward theorem is used because rightness is given. The converse would be used in the opposite situation: side lengths and the equality are given, and rightness is to be proved.

**4.** The two shorter sides are (10) cm and (24) cm; the longest is (26) cm.
[
10^2+24^2=100+576=676=26^2.
]
The side lengths form a triangle, since (10+24>26). By the converse, the angle opposite the (26) cm side is (90^circ). That is exactly the angle between the (10) cm and (24) cm sides. A real brace is subject to manufacturing tolerances and measurement uncertainty, so measured values may only approximate the ideal equality; the exact theorem applies to the exact mathematical model.

## 8. Self-explanation and transfer

Close the lesson by explaining, without copying the proof:

1. Why does a converse need its own proof?
2. Why do we construct a right triangle with legs (a) and (b)?
3. Where does SSS congruence enter the argument?
4. Why must the lengths be positive when we infer (d=c) from (d^2=c^2)?
5. What changes between the forward theorem and the converse: the given information or the conclusion?

Then create your own valid integer-sided right triangle, verify the squared-length equality, and write one sentence identifying the right angle by the converse. Do not use one of the examples above.

## 9. Internal mathematical QA

Checks performed for this extension:

- Proof dependency checked: construction of a Euclidean right triangle with legs (a,b>0); forward theorem gives (d^2=a^2+b^2); equality with (c^2); positivity gives (d=c); SSS gives congruence; corresponding right angle transfers.
- Hypotheses checked: an actual non-degenerate Euclidean triangle, positive side lengths, longest side (c), and exact equality.
- Worked-example arithmetic recomputed: (9^2+12^2=81+144=225=15^2).
- Practice 1 recomputed: (8^2+15^2=64+225=289=17^2); triangle inequality (8+15>17).
- Practice 2 recomputed: (5^2+6^2=61
e64=8^2); triangle inequality (5+6>8).
- Practice 3 recomputed: (7^2+24^2=49+576=625), positive root (x=25).
- Practice 4 recomputed: (10^2+24^2=100+576=676=26^2); triangle inequality (10+24>26).
- Hint-to-solution alignment checked for all four tasks.
- The distinction between forward theorem and converse was checked in the explanation and in the missing-side task.
- No acute/obtuse classification rule was asserted without introducing and proving the cosine rule.

Not performed: independent human specialist review; second-person recomputation; rendering/TeX compilation; PDF/EPUB or accessibility inspection; workbook cell-level mapping; full repository build or automated link check; external learner testing. No learner validation is claimed.

**Status:** Internally checked content extension; not publication-approved.
