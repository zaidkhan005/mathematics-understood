# PILOT-ALG-01 — A ball in flight: constructing and critiquing a quadratic model
## Design brief v0.2

**Status:** Internal design prototype brief only — not a complete lesson or externally tested material  
**Proposed stage:** Algebra, functions and modelling  
**Candidate concept IDs:** ALG-014 (quadratic equations and graphs), ALG-006 (coordinate plane and plotting points), FND-013 (measurement, units and dimensional sense); confirm exact outcomes and dependencies against the workbook before drafting.  
**World-connection ID:** WCON-004

---

## 1. Why this pilot

This internal prototype is designed to teach readers to move from a physical situation to variables, assumptions, equations, a graph and an interpreted result. It is not merely an exercise in solving a quadratic equation already supplied by the author.

The lesson must make clear that a mathematical model is a deliberate simplification of reality. Solving the equation exactly does not make every assumption true.

## 2. Intended learning outcomes

The learner should be able to:

1. Identify quantities, variables, parameters and units in a physical situation.
2. State assumptions before constructing an equation.
3. Represent idealised projectile motion with horizontal and vertical components.
4. Eliminate time to obtain a quadratic height-versus-horizontal-distance relation when horizontal velocity is non-zero and constant.
5. Interpret the vertex as the maximum height in the stated idealised interval.
6. Interpret a physically relevant root as a possible landing time or range, with domain restrictions.
7. Check units, signs and plausibility.
8. Explain how air resistance, wind, spin, terrain or measurement uncertainty can make a real trajectory differ from the ideal model.

## 3. Context and assumptions

Start with a ball launched from a known height. State that the first model neglects air resistance and wind, assumes constant gravitational acceleration, a locally flat landing surface and constant horizontal velocity, and ignores spin or lift.

Do not present these as facts about every real ball. They are assumptions chosen to make a first model manageable.

Use synthetic parameters for the worked example and label them clearly as illustrative rather than measured data:

- initial height y₀ = 1 m;
- horizontal velocity vₓ = 12 m/s;
- initial vertical velocity vᵧ = 8 m/s;
- gravitational acceleration g = 9.8 m/s².

A later lesson may replace synthetic values with a properly sourced measured dataset and uncertainty analysis.

## 4. Build the model

Let t be elapsed time in seconds. Under the stated assumptions:

x(t) = vₓt

y(t) = y₀ + vᵧt − (1/2)gt².

Substitute the illustrative values:

x(t) = 12t

y(t) = 1 + 8t − 4.9t².

Because vₓ is non-zero, t = x/vₓ. Substitute this into the vertical equation:

y(x) = y₀ + (vᵧ/vₓ)x − [g/(2vₓ²)]x².

For the illustrative values:

y(x) = 1 + (2/3)x − (9.8/288)x²,

where x and y are measured in metres and t in seconds.

This is a quadratic function of horizontal distance. The quadratic form follows from the assumptions and the elimination of time; it is not a claim that every real projectile follows this exact curve.

## 5. Interpret the vertex and roots

In the time model y(t)=1+8t−4.9t², the vertex occurs at:

t = −8/[2(−4.9)] = 8/9.8 ≈ 0.816 s.

The corresponding model height is:

y ≈ 1 + 8²/(2×9.8) ≈ 4.27 m.

For a landing at y=0, solve:

1 + 8t − 4.9t² = 0.

The positive root is approximately 1.75 s. The corresponding horizontal range is about 12 × 1.75 = 21.0 m.

Make the domain explicit: negative time is outside the intended launch-to-landing model. The positive root is a landing time only if the assumed ground is at y=0 and the model remains appropriate until landing.

The final lesson should verify rounded values with an independent calculator or symbolic/numerical check. Show enough precision to explain rounding.

## 6. Instructional route

1. Ask the learner to describe what changes and what remains fixed.
2. Identify horizontal and vertical quantities separately.
3. State assumptions and units.
4. Construct the component equations from constant-velocity and constant-acceleration reasoning.
5. Eliminate time to obtain the quadratic relation.
6. Plot a labelled graph and identify the meaningful domain.
7. Interpret the vertex and positive root.
8. Critique the model and consider what extra data or terms a more realistic model needs.

Avoid a long open-ended discovery task before the learner has the necessary physics ideas. Give a short explanation of the motion assumptions and a worked example.

## 7. Error diagnosis

| Error code | Likely difficulty | Follow-up |
|---|---|---|
| Q1 | Confuses time t with horizontal distance x | Label each variable and its unit |
| Q2 | Uses positive g in the vertical acceleration term | Draw the chosen vertical direction and explain the sign |
| Q3 | Mixes metres, seconds and m/s | Check the dimensions of each term in the equation |
| Q4 | Treats the negative root as a physical landing time | Identify the time interval beginning at launch |
| Q5 | Treats the vertex as a landing point | Ask what maximum height means in the context |
| Q6 | Calls the model exact for a real ball | List the assumptions and omitted effects |
| Q7 | Uses a graph outside the model's valid domain | State the meaningful interval and the event that ends it |

## 8. Graduated hints

- **H1:** Separate horizontal and vertical motion. Which component has constant velocity in this model?
- **H2:** Write one equation for x(t) and another for y(t).
- **H3:** Solve x(t)=vₓt for t and substitute into y(t).
- **H4:** To interpret maximum height, use the vertex; to find ground contact, set y(t)=0 and choose a physically meaningful root.
- **Full solution:** Show derivation, units, domain and interpretation, then discuss the assumptions.

## 9. Transfer and comparison

Use a second context only after the learner understands the projectile model. A parabolic reflector or dish has a cross-section described by a quadratic curve, but it is a geometric design, not the same physical mechanism as a projectile. Ask:

- What mathematical feature is shared (a quadratic relation and a parabolic graph)?
- What is different (the variables, parameters, physical mechanism, useful domain and interpretation)?

This comparison explicitly teaches transfer without claiming that every parabola has the same origin or practical meaning.

## 10. Mastery evidence

The learner should independently:

- state the assumptions and identify model variables;
- derive the quadratic relation from component equations;
- identify the vertex and relevant root;
- include units and a meaningful domain;
- explain what the model predicts and what it cannot establish about a real ball;
- distinguish the mathematical shape from the physical mechanism in a second context.

Correctly solving a supplied quadratic is not sufficient evidence that the learner can construct or critique a model.

## 11. Sources and review

Candidate source: OpenStax Precalculus 2e §3.2, Quadratic Functions:
https://openstax.org/books/precalculus-2e/pages/3-2-quadratic-functions

Before a full lesson is drafted, obtain mathematical review of the derivation and numerical values, and physics review of assumptions and interpretation. Check all graphs, axes, signs, units and rounded answers.

**Unresolved:** exact outcome IDs; level of prior physics required; source review; graph and accessible description; complete exercises, hints and solutions; internal simulated novice review; mathematical and physics specialist review.
