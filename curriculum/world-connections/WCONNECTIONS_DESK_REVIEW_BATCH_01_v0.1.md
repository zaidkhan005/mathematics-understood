# World-Connection Review Batch 01 — WCON-001 to WCON-004

**Project:** Mathematics, Understood  
**Version:** 0.1  
**Date:** 6 December 2026  
**Review type:** Preliminary source-and-mathematics desk review  
**Status:** Not specialist-approved; reviewer fields in the source register remain unassigned.

## 1. Scope and evidence boundary

This review covers the first four candidate records in `connection-register.csv`: SI units/dimensional sense, topographic-map scale and contours, motion graphs, and a projectile as a quadratic model.

The review checked whether the cited sources support the central claims and whether the stated mathematical structure and assumptions are coherent. This is not a formal specialist review, a full chapter review, or evidence that a future reader has used the material successfully. No participants were recruited and no external learner testing was conducted.

The CSV entries remain marked `SOURCED`. The desk review below does not automatically promote them to `REVIEWED`, `PROTOTYPED` or `APPROVED`.

## 2. Record-by-record findings

### WCON-001 — Measurement, SI units and dimensional sense

**Candidate concepts:** FND-013  
**Desk-review finding:** The NIST source is appropriate for the seven SI base units and their definitions. In the revised SI, the units are defined by fixed numerical values of defining constants; base and derived units remain useful categories, and derived units can be expressed as products or powers of base units. The record correctly distinguishes exact unit definitions from measured values.

**Mathematical check:** Dimensional consistency is a necessary check on a physical equation, not a proof that the equation is correct. A dimensionally consistent but physically false relation is possible. In teaching examples, show conversion factors explicitly and cancel units rather than relying on unexplained decimal movement.

**Required before approval:** Check every conversion example, derived-unit expression and dimensional argument. Distinguish the exact definition of a unit from the uncertainty of a measurement made with an instrument. A measurement may be uncertain even when its unit is defined exactly.

**Sources inspected:**
- NIST, [Definitions of SI Base Units](https://www.nist.gov/si-redefinition/definitions-si-base-units).
- NIST, [SI Units overview](https://www.nist.gov/pml/owm/metric-si/si-units).

**Status recommendation:** Keep `SOURCED`; suitable for a complete internal lesson after the worked conversions and dimensional examples are checked.

### WCON-002 — Topographic maps, scale and contour lines

**Candidate concepts:** FND-011, FND-013, ALG-006, ALG-007  
**Desk-review finding:** The USGS source supports the basic definition of map scale as the relationship between map distance and ground distance. Its map booklet includes a 1:50,000 example in which 1 cm represents 0.5 km. The source also explains that contour intervals vary with map scale and terrain; a separate USGS symbol guide explains that contour lines join points of equal elevation.

**Worked scale check:**

[
1:50{,}000
]

means 1 cm on the map represents 50,000 cm on the ground. Since 100 cm = 1 m,

[
50{,}000	ext{ cm}=500	ext{ m}=0.5	ext{ km}.
]

Thus 3.6 cm on the map represents 1.8 km in straight-line ground distance under this scale.

**Required before approval:** Label straight-line map distance separately from a road, walking or hiking route. Use the scale bar or the scale printed on the actual map; verify that the chosen image has not been cropped or distorted. Explain contour interval and the fact that closely spaced contours indicate a steeper slope. Check rights and attribution for any particular map image; the general USGS page does not establish reuse rights for every map product or third-party image.

**Sources inspected:**
- USGS, [USGS Maps Booklet](https://pubs.usgs.gov/gip/usgsmaps/usgsmaps.html).
- USGS, [US Topo Map Symbol Guide](https://www.usgs.gov/ngp-standards-and-specifications/us-topo-map-symbol-guide).

**Status recommendation:** Keep `SOURCED`; the core proportional-scale example is source-supported, but the chosen map image and its rights still need a separate check.

### WCON-003 — Motion graphs and the meaning of slope

**Candidate concepts:** FND-006, ALG-006, ALG-007, ALG-008, ALG-010  
**Desk-review finding:** The OpenStax sources support the intended distinction. Average velocity is displacement divided by elapsed time. On a one-dimensional position-versus-time graph, the slope of a secant between two times represents average velocity; the slope of the tangent at one time represents instantaneous velocity. The tangent-slope account is explicitly connected to the derivative in the university-physics text.

**Required precision:** Use *position* or *displacement* on the vertical axis, not an ambiguous “distance” label, when interpreting a signed slope as velocity. Distance travelled divided by time gives average speed; it is not generally the same as average velocity. State axis units and the sign convention. Keep the discussion one-dimensional unless vector components are introduced.

**Sources inspected:**
- OpenStax, *University Physics Volume 1*, [§3.1 Position, Displacement, and Average Velocity](https://openstax.org/books/university-physics-volume-1/pages/3-1-position-displacement-and-average-velocity).
- OpenStax, *University Physics Volume 1*, [§3.2 Instantaneous Velocity and Speed](https://openstax.org/books/university-physics-volume-1/pages/3-2-instantaneous-velocity-and-speed).

**Status recommendation:** Keep `SOURCED`; this is a good conceptual bridge, provided the lesson preserves the difference among distance, displacement, speed and velocity.

### WCON-004 — A projectile path as a quadratic model

**Candidate concepts:** ALG-014, ALG-006, FND-013  
**Desk-review finding:** The existing OpenStax Precalculus §3.2 source supports quadratic functions, including their graphs and vertex-related interpretation. It does not, by itself, support the physical assumptions of projectile motion. An appropriate complementary source is OpenStax *University Physics Volume 1* §4.3, which treats horizontal and vertical motions as independent in the ideal model, neglects air resistance, takes horizontal acceleration as zero and vertical acceleration as (-g), and derives the corresponding kinematic equations.

Under the stated idealisations and a non-zero constant horizontal velocity (v_x),

[
x(t)=v_x t,qquad
y(t)=y_0+v_y t-rac12gt^2,
]

so (t=x/v_x) and

[
y(x)=y_0+rac{v_y}{v_x}x-rac{g}{2v_x^2}x^2.
]

The result is quadratic in (x). The model is an idealisation, not a universal claim about every real ball.

**Required before approval:**
- Add the projectile-motion physics source to the source field alongside the Precalculus quadratic-functions source.
- State the positive vertical direction and define (g) as the positive magnitude of gravitational acceleration; then write vertical acceleration as (-g).
- State that (v_x
e0) is required to eliminate time in this way.
- Define the ground reference height. A root of (y(t)=0) is a landing time only when (y=0) represents the relevant ground level and the root lies in the model's physical time interval.
- Label synthetic values as synthetic, show units and rounding, and include model limitations such as drag, wind, spin/lift and measurement uncertainty. Obtain physics review of which omitted effects matter for the chosen example.
- Do not present a parabolic graph alone as evidence that a real projectile follows the ideal model.

**Sources inspected:**
- OpenStax, *Precalculus 2e*, [§3.2 Quadratic Functions](https://openstax.org/books/precalculus-2e/pages/3-2-quadratic-functions).
- OpenStax, *University Physics Volume 1*, [§4.3 Projectile Motion](https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion).

**Status recommendation:** Keep `SOURCED`; add the missing physics source to the register before drafting a complete lesson. Mathematics and physics specialist review remain outstanding.

## 3. Batch summary

| Connection | Source support | Main editorial risk | Status |
|---|---|---|---|
| WCON-001 — SI units | NIST official source supports SI base-unit definitions | Confusing exact unit definitions with measurement uncertainty; treating dimensional consistency as proof | SOURCED; desk review recorded |
| WCON-002 — Map scale/contours | USGS supports scale relationship and contour interpretation | Confusing straight-line map distance with route distance; map-image scaling and reuse rights | SOURCED; desk review recorded |
| WCON-003 — Motion graphs | OpenStax supports secant/tangent slope and velocity distinctions | Confusing distance with displacement or speed with velocity | SOURCED; desk review recorded |
| WCON-004 — Projectile model | Precalculus source supports quadratic function; University Physics supports ideal projectile assumptions | Existing source field is incomplete for the physics model; domain assumptions need review | SOURCED; add physics source |

## 4. What was and was not checked

**Checked:** the cited source pages for the claims above; the unit conversion in the WCON-002 worked example; the algebraic elimination of time in the WCON-004 model; and the stated conceptual distinctions for average and instantaneous velocity.

**Not checked:** workbook-level concept-ID validity against the actual spreadsheet; the accuracy/completeness of every concept outcome; licensing of a particular map/image; rendered figures or accessible descriptions; full exercises/answer keys for eventual chapters; specialist human sign-off; or any external learner activity.

## 5. Next batch

Proceed to WCON-005 to WCON-008 (waves, tides, radioactive decay and population models), with particular attention to the scope of the physical models, source-specific claims, and the distinction between synthetic and measured data.
