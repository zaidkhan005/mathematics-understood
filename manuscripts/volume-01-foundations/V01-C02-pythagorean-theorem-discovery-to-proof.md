# Pythagoras: from a pattern to a proof

**Unit status:** Complete instructional draft; internal mathematical checks recorded below. Not approved for publication.  
**Release candidate:** Mathematics, Understood v0.1  
**Curriculum placement:** Provisional. The prototype brief proposes GEO-005; concept and outcome IDs have not been confirmed against the curriculum workbook.  
**Prerequisites:** Recognising a right angle; identifying the side opposite it; multiplying whole numbers; understanding square numbers and areas of rectangles and triangles. Local repairs are included.  
**Estimated study time:** 60–90 minutes, depending on how carefully the proof and exercises are worked.

---

## 1. What you will learn

By the end of this unit, you should be able to:

1. identify the hypotenuse and the two legs of a right triangle, even when the triangle is rotated;
2. calculate and compare square numbers;
3. state the Pythagorean theorem with its essential right-angle condition;
4. explain why numerical examples suggest a theorem but do not prove it;
5. follow an area-rearrangement proof and justify every equality;
6. use the theorem to calculate a missing side or a rectangular diagonal;
7. check whether a numerical answer is reasonable and include the correct unit.

This unit develops both calculation and proof. Being able to calculate a missing side is not the same achievement as understanding why the theorem is true.

## 2. Begin with a pattern

Calculate each pair:

- (3^2+4^2=9+16=25=5^2)
- (5^2+12^2=25+144=169=13^2)
- (6^2+8^2=36+64=100=10^2)

The three triples ((3,4,5)), ((5,12,13)), and ((6,8,10)) satisfy a common relation: the sum of the squares of the first two numbers equals the square of the third.

But not every triple does. For example,

[
2^2+3^2=4+9=13\ne16=4^2.
]

The examples suggest a question, not yet a universal conclusion:

**Could this relation hold for the side lengths of every right triangle?**

A successful example cannot prove a statement about every right triangle. There are infinitely many possible side lengths. A proof must explain why the relation follows from the defining geometry of a right triangle, not merely show that it works in selected cases.

## 3. The triangle and its names

A **right angle** measures exactly (90^circ). A **right triangle** is a triangle containing one right angle.

The two sides that meet to form the right angle are called the **legs**. The side opposite the right angle is the **hypotenuse**. The hypotenuse is the longest side of a right triangle.

Let the leg lengths be (a) and (b), and let the hypotenuse length be (c).

The labels describe roles, not positions. The hypotenuse is not always drawn horizontally, vertically, or at the bottom. Find the right angle first; the side directly opposite it is the hypotenuse.

<figure>
<pre>
             /|
          c / | b
           /  |
          /   |
         /____|
           a
          90°
</pre>
<figcaption>Text description: the two perpendicular legs have lengths a and b. The sloping side opposite the marked right angle has length c.</figcaption>
</figure>

### Quick repair: squares and areas

The square of a number is the number multiplied by itself:

[
a^2=a\times a.
]

For example, (7^2=49). The area of a square of side (7) units is (49) square units. Thus the expression (a^2) can represent the area of a square whose side length is (a).

The area of a triangle is

[
A=\frac12 bh,
]

where (b) is a chosen base and (h) is the perpendicular height to that base. In a right triangle, the two legs can serve as base and height, so its area is (\frac12 ab).

**Check yourself:** If a square has side (4) cm, its area is (16\text{ cm}^2), not (16\text{ cm}). Length and area have different units.

## 4. The Pythagorean theorem

**Theorem.** If a right triangle has perpendicular leg lengths (a) and (b), and hypotenuse length (c), then

[
\boxed{a^2+b^2=c^2}.
]

The condition “right triangle” is part of the theorem. The equation is not a general rule for the three side lengths of every triangle.

The equation compares **squared lengths**, or equivalently the areas of squares constructed on the three sides. It does not say that the two leg lengths add to the hypotenuse length.

## 5. Why the theorem is true: an area proof

We will compare the area of one large square in two ways.

### Construct the arrangement

Imagine a large square whose side length is (a+b). Place four congruent copies of the same right triangle inside it. Each small triangle has legs (a) and (b), and hypotenuse (c). Arrange them so that their hypotenuses border a central four-sided region.

The arrangement can be described without relying on a picture:

- The large square has side length (a+b).
- Each outer side is made up of one leg of length (a) and one leg of length (b).
- The four inner boundary segments are the hypotenuses. Each has length (c).
- At every central vertex, one acute angle and its complementary acute angle meet. If they are (\\alpha) and (\\beta), then (\\alpha+\\beta=90^\\circ), because the two acute angles of a right triangle sum to (90^\\circ). Thus every central angle is a right angle. The four inner sides all have length (c), so the central region is a square of area (c^2).

![Four congruent right triangles sit at the corners of a large square of side a+b. Their hypotenuses form a central square of side c, and each central angle is 90 degrees.](../../assets/visuals/V01-C02-FIG01-pythagorean-area-rearrangement.svg)

**Read the diagram carefully:** the four blue triangles are congruent. Their legs lie along the outer boundary, and their hypotenuses form the four sides of the yellow central square. The central square is not assumed merely because its four sides are equal: the complementary-angle argument above establishes that all four of its angles are right angles.

This angle check matters. Four equal sides alone would establish a rhombus, not necessarily a square.

### Method 1: area of the large square

The side length is (a+b), so

[
A_{\text{large}}=(a+b)^2.
]

### Method 2: add the areas of the pieces

Each right triangle has area (\frac12 ab). Four such triangles have total area

[
4(\frac12 ab)=2ab.
]

The central square has area (c^2). The four triangles and the central square exactly fill the large square without overlap, so

[
A_{\text{large}}=2ab+c^2.
]

### Equate the two expressions

Both expressions describe the same large square:

[
(a+b)^2=2ab+c^2.
]

Expand the left side:

[
a^2+2ab+b^2=2ab+c^2.
]

Subtract (2ab) from both sides:

[
\boxed{a^2+b^2=c^2}.
]

That is the Pythagorean theorem.

### What made this a proof?

The argument did not depend on choosing particular numerical side lengths. It used only facts that hold for every right triangle:

1. the four copies are congruent;
2. each triangle has area (\frac12 ab);
3. the central square has side length (c) and right angles;
4. the pieces partition a square of side (a+b);
5. equal areas can be expressed and equated.

The numerical triples at the start helped us notice the pattern. The area argument establishes the general result.

## 6. Using the theorem

### Example 1: find the hypotenuse

A right triangle has legs (6) cm and (8) cm. Find its hypotenuse.

**Step 1 — identify the known sides.** The legs are (a=6) cm and (b=8) cm. The unknown hypotenuse is (c).

**Step 2 — substitute.**

[
6^2+8^2=c^2.
]

**Step 3 — calculate.**

[
36+64=100=c^2.
]

**Step 4 — take the positive square root.**

[
c=\sqrt{100}=10\text{ cm}.
]

A side length is positive, so we take the positive root. The answer is (10) cm.

**Reasonableness check:** the hypotenuse must be longer than either leg. (10) cm is longer than both (6) cm and (8) cm.

### Example 2: find a leg

A right triangle has hypotenuse (13) m and one leg (5) m. Find the other leg (b).

[
5^2+b^2=13^2
]

[
25+b^2=169
]

[
b^2=144
]

[
b=\sqrt{144}=12\text{ m}.
]

We use the positive root because a length is positive. Check: (5^2+12^2=25+144=169=13^2).

### Example 3: a rectangular diagonal

A rectangular garden is (9) m long and (12) m wide. A straight path crosses the rectangle from one corner to the opposite corner. Find the path length.

The length and width meet at a right angle. The diagonal is opposite that right angle, so it is the hypotenuse.

[
d^2=9^2+12^2=81+144=225.
]

[
d=\sqrt{225}=15\text{ m}.
]

The straight diagonal is (15) m. This is not necessarily the length of a path that follows the garden's edges: that route would be (9+12=21) m.

## 7. Common errors and how to repair them

| Error | Why it fails | Repair |
|---|---|---|
| Choosing the visually sloping side as the hypotenuse | A rotated triangle may have a different orientation | Locate the right angle; choose the opposite side |
| Using (a+b=c) | The theorem relates squares, not the unsquared lengths | Write (a^2+b^2=c^2) before substituting |
| Applying the formula to any triangle | The proof depends on perpendicular legs | Verify the included angle is (90^circ) |
| Squaring the hypotenuse and a leg but adding them | The equation has the hypotenuse square alone on one side | Label the hypotenuse (c), then isolate the unknown square |
| Giving square units for a length | A square root of an area-like squared length returns a length | State cm, m, etc., not cm² or m² |
| Treating examples as proof | Finite examples cannot establish a universal statement | Identify the general structure and justify why it always holds |

## 8. Practice

Try each question before opening its hints. Write enough working that another reader could follow your reasoning.

### Questions

**1. Identify the hypotenuse.** A right triangle is rotated so that its right angle is at the top. Its three sides are labelled (p), (q), and (r). Side (r) is opposite the right angle. Which side is the hypotenuse?

**2. Test a triple.** Do (7), (24), and (25) satisfy the Pythagorean relation with (25) as the hypotenuse? Show the calculation.

**3. Find a hypotenuse.** A right triangle has legs (9) cm and (12) cm. Find the hypotenuse.

**4. Find a missing leg.** A right triangle has hypotenuse (17) cm and one leg (8) cm. Find the other leg.

**5. Diagnose an error.** A student writes (6+8=10) for a right triangle with legs (6) and (8), claiming that the hypotenuse is (10). Explain why the conclusion happens to be correct but the reasoning is invalid. Give the valid calculation.

**6. Reconstruct the proof.** Complete the reasoning:
- The large square has area ______.
- Each of the four triangles has area ______, so together they have area ______.
- The central square has area ______.
- Equating the two large-square area expressions gives ______.
- Simplifying gives ______.

**7. Transfer: diagonal of a screen.** A rectangular display is (48) cm wide and (36) cm high. Find its diagonal length. Explain why the theorem applies.

**8. Critique a claim.** Someone says: “I checked three right triangles and the equation worked, so I have proved the theorem.” What is missing from the argument? Describe the role of the area proof.

## 9. Graduated hints

Use only as much help as you need.

| Question | Hint 1 | Hint 2 | Hint 3 |
|---|---|---|---|
| 1 | Ignore the rotation. | Find the side opposite the (90^circ) angle. | The hypotenuse is (r). |
| 2 | Square all three numbers. | Compare (7^2+24^2) with (25^2). | Both equal (625). |
| 3 | Let the hypotenuse be (c). | Calculate (9^2+12^2). | Take the positive square root of (225). |
| 4 | Put the unknown leg in (a^2+8^2=17^2). | Subtract (64) from (289). | Take the positive square root of (225). |
| 5 | The arithmetic (6+8) is not the theorem. | Check (6^2+8^2). | The valid equation is (36+64=100). |
| 6 | Use the area of a square and a right triangle. | Add four triangle areas and the central area. | Equate ((a+b)^2) with (2ab+c^2). |
| 7 | The width and height meet at (90^circ). | Use (d^2=48^2+36^2). | The square root is (60). |
| 8 | Three examples are only three cases. | Ask what guarantees the result for every right triangle. | The area proof works for arbitrary positive leg lengths (a,b). |

## 10. Complete solutions

**1.** Side (r) is the hypotenuse because it is opposite the right angle. The orientation of the triangle does not change the definition.

**2.**

[
7^2+24^2=49+576=625
]

and

[
25^2=625.
]

The relation holds. The triple satisfies the numerical equation. This calculation alone does not prove the general theorem.

**3.** Let (c) be the hypotenuse:

[
c^2=9^2+12^2=81+144=225.
]

Thus (c=\sqrt{225}=15) cm. The positive root is used because (c) is a length.

**4.** Let (b) be the missing leg:

[
b^2+8^2=17^2
]

[
b^2=289-64=225
]

[
b=15\text{ cm}.
]

The check is (15^2+8^2=225+64=289=17^2).

**5.** The conclusion (10) is correct, but (6+8=14), not (10), and adding the legs is not the Pythagorean theorem. The valid calculation is

[
6^2+8^2=36+64=100=10^2.
]

Therefore the hypotenuse is (\sqrt{100}=10).

**6.** The completed proof structure is:

- Large square: ((a+b)^2).
- One triangle: (\frac12 ab); four triangles: (2ab).
- Central square: (c^2).
- Equate: ((a+b)^2=2ab+c^2).
- Expand and subtract (2ab): (a^2+b^2=c^2).

The central region is a square because all four of its sides are hypotenuses of length (c), and each central angle is the sum of two complementary acute angles, hence (90^circ).

**7.** The display's width and height form perpendicular sides of a right triangle; the diagonal is the hypotenuse.

[
d^2=48^2+36^2=2304+1296=3600.
]

[
d=\sqrt{3600}=60\text{ cm}.
]

The result is longer than either side, as expected.

**8.** The claim confuses evidence from examples with a proof of a universal statement. Three calculations verify only three selected cases. The area proof starts with arbitrary positive leg lengths (a) and (b), constructs a square arrangement, and derives (a^2+b^2=c^2) using area equality. Because no particular numerical values were assumed, the argument applies to every right triangle.

## 11. A final self-check

Without looking back, try to explain these in your own words:

- What makes a side the hypotenuse?
- Why is the right-angle condition necessary in the theorem's statement?
- Which exact geometric fact makes the central region in the proof a square?
- Why does checking many numerical examples still differ from proving a universal statement?
- How would you decide whether a diagonal problem can be modelled by a right triangle?

If you can calculate missing sides but cannot yet explain the area proof, revisit Section 5. If the proof is clear but substitutions are difficult, redo Questions 3, 4 and 7 while labelling the legs and hypotenuse before calculating.

## 12. Notation and glossary

- **Right angle:** an angle of (90^circ).
- **Right triangle:** a triangle with one right angle.
- **Legs:** the two sides that meet at the right angle.
- **Hypotenuse:** the side opposite the right angle.
- **Square number:** a number of the form (n^2=n\times n).
- **Conjecture:** a mathematical statement proposed because of evidence or a pattern, but not yet proved.
- **Proof:** a logically connected argument establishing that a mathematical statement follows from accepted definitions and results.
- **Area:** a measure of two-dimensional extent, expressed in square units.

## 13. Scope and limitations

This unit proves and applies the Pythagorean theorem for Euclidean right triangles. It does not develop trigonometry, the cosine rule, coordinate geometry in general, or non-Euclidean geometry. The rectangular-diagonal examples assume ordinary flat Euclidean geometry and exact rectangular corners. Real construction measurements may be approximate and affected by measurement uncertainty.

No historical priority or invention claim is made. The mathematical argument stands independently of historical attribution.

**Converse extension:** The companion lesson [V01-C02 extension: the converse and the boundary of the Pythagorean theorem](V01-C02-pythagorean-converse-and-boundary-2026-12-24.md) proves the converse by construction and SSS congruence, then supplies a boundary discussion, worked example, graduated hints, complete solutions and transfer tasks. Read it after this unit's forward theorem and area proof.\n\n## 14. Internal QA record

**Checks performed for this draft:**

- Re-derived the area proof symbolically: ((a+b)^2=4(ab/2)+c^2), then simplified to (a^2+b^2=c^2).
- Checked the central-square justification: all four sides have length (c); each central angle is the sum of the two acute angles of a right triangle and is therefore (90^circ).
- Recomputed all numerical examples and exercise answers:
  - (3^2+4^2=5^2);
  - (5^2+12^2=13^2);
  - (6^2+8^2=10^2);
  - (7^2+24^2=25^2);
  - (\sqrt{9^2+12^2}=15);
  - (\sqrt{17^2-8^2}=15);
  - (\sqrt{48^2+36^2}=60).
- Checked that all missing-side solutions select the positive root because lengths are positive.
- Checked the distinction between length units and area units in the exposition and solutions.
- Included a rotated-triangle identification task, a non-example/error diagnosis, a proof-reconstruction task and contextual transfer.\n- Added a separately linked converse proof, exact hypothesis/boundary statement, four practice tasks, graduated hints and complete solutions; see the companion extension.

**Not performed:**

- No independent human mathematics or geometry specialist review.
- No second-person answer-key recomputation.
- No exact concept/outcome/prerequisite mapping against the curriculum workbook; GEO-005 remains provisional.
- No historical research or historical claims.
- No diagram asset, rendered PDF/EPUB, accessibility technology test, automated link/build/regression check or offline-package test.
- No external learner testing, interviews, surveys, recruitment or usability study; none is required.

**Current status:** Complete instructional draft with internal mathematical checks; not publication-approved. A geometry educator should review the proof's diagram-free description and the lesson's progression before release.
