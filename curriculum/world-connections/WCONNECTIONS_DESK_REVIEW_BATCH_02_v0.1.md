# World-Connection Review Batch 02 — WCON-005 to WCON-008

**Project:** Mathematics, Understood  
**Version:** 0.1  
**Date:** 6 December 2026  
**Review type:** Preliminary source-and-mathematics desk review  
**Status:** Not specialist-approved; reviewer fields in the source register remain unassigned.

## 1. Scope and evidence boundary

This review covers four candidate connections in `connection-register.csv`: waves; tides as a sum of periodic components; radioactive decay and half-life; and population growth as an exponential model.

The review checks whether inspected sources support the central mathematical and contextual claims, whether the equations are dimensionally and conceptually coherent, and whether the stated assumptions are narrow enough for a self-contained lesson. It is not a formal specialist review, a complete lesson review, or evidence of learning effectiveness. No participants were recruited and no external learner testing was conducted.

All four CSV entries remain `SOURCED`. This desk review does not promote any record to `DESK-REVIEWED`, `REVIEWED`, `PROTOTYPED` or `APPROVED`; the register's status and reviewer fields are intentionally left unchanged.

## 2. Record-by-record findings

### WCON-005 — Waves: period, frequency, wavelength and speed

**Candidate concepts:** TRI-002, FND-011, FND-013

**Desk-review finding:** OpenStax *University Physics Volume 1* §16.2 directly supports a sinusoidal travelling-wave model and the relationship among wavelength, period and propagation speed. It defines wave number as (k=2\pi/\lambda), angular frequency as (omega=2\pi/T), and gives the propagation speed as (v=\lambda/T=\omega/k). Since (f=1/T), this is equivalently (v=f\lambda).

**Mathematical and conceptual check:**

For a sinusoidal component travelling in the positive x-direction, a suitable representation is:

```text
y(x,t) = A sin(kx - ωt + φ)
k = 2π/λ
ω = 2π/T
f = 1/T
v_phase = λ/T = fλ = ω/k
```

The units are consistent: frequency has units s⁻¹ (hertz), wavelength has units m, and their product has units m/s. For example, illustrative values (f=2\,\text{Hz}) and (\lambda=0.75\,\text{m}) give a phase speed of (1.5\,\text{m/s}). These are arithmetic teaching values, not measurements from an experiment.

An important distinction is that the wave pattern's propagation speed is not generally the speed of the material particles in the medium. In OpenStax's transverse-string example, the pattern travels horizontally while string elements oscillate vertically around equilibrium. A graph of the wave shape at an instant is therefore not the physical path followed by a particle.

**Required before approval:**
- State what the plotted displacement represents and label the axes, units, amplitude, wavelength and direction of propagation.
- Distinguish period (T) from frequency (f), and define (f=1/T) before using (v=f\lambda).
- Call this (v_{\text{phase}}) or otherwise identify it as the speed of a sinusoidal phase pattern when precision is needed.
- Do not imply that all frequency components in every medium travel at the same speed. In a dispersive medium, phase speed can depend on frequency; a group or pulse speed is a different idea.
- Do not suggest that the medium as a whole travels from source to receiver with the wave. Explain the local oscillation of the medium and the propagation of the disturbance.
- Keep sound, string and electromagnetic examples distinct about whether a material medium is required.

**Sources inspected:**
- OpenStax, *University Physics Volume 1*, [§16.2 Mathematics of Waves](https://openstax.org/books/university-physics-volume-1/pages/16-2-mathematics-of-waves).
- OpenStax, *University Physics Volume 1*, [Chapter 16 Key Equations](https://openstax.org/books/university-physics-volume-1/pages/16-key-equations).

**Status recommendation:** Keep `SOURCED`. The basic periodic-wave relationship is source-supported; a specialist physics review is still needed before a complete lesson is approved, especially if dispersion, sound or electromagnetic waves are treated beyond simple examples.

### WCON-006 — Tides as a sum of periodic components

**Candidate concepts:** TRI-002, ALG-009, ALG-010

**Desk-review finding:** NOAA's explanation of harmonic constituents supports the central idea: a complex local tidal curve can be represented as a sum of periodic components with different amplitudes and phases. NOAA reports that 37 constituents normally have the greatest effect and are used in its location-specific tidal predictions. The number 37 must not be presented as the total number of possible astronomical periodic motions; NOAA itself notes that hundreds are identified.

A simplified teaching representation is:

```text
h(t) = h₀ + Σⱼ Aⱼ cos(ωⱼ t + φⱼ)
```

Here (h_0) is a reference level, (A_j) is a constituent amplitude, (omega_j) is an angular frequency and (phi_j) is a phase offset. This is a deliberately simplified sum, not a replacement for NOAA's full prediction formula and time-dependent corrections.

NOAA states that harmonic constants are derived from tidal observations at a particular location. Its guidance says at least 30 days of observations are used to capture most lunar and solar cycles, while a year is necessary to observe all 37 constituents directly. This supports treating amplitudes and phases as station-specific rather than universal.

**Mathematical and contextual check:** The sum is meaningful only when all terms use compatible time units, angular-frequency units and a common reference for time and water-level datum. Every amplitude and the resulting height must use the same height unit. The constituent phases are not interchangeable across stations.

**Required before approval:**
- Teach the cosine components as a model of periodic contributions; explain why adding components can produce a curve more complicated than any one component.
- Treat the 37 constituents as NOAA's commonly most influential set for its prediction method, not as an exhaustive list of all astronomical constituents.
- State that the harmonic constants depend on observations at a location. Do not transfer coefficients from one station to another without justification.
- Separate predicted astronomical tide from observed water level. NOAA explains that wind, rain, freshwater runoff and other short-term meteorological events can cause observed levels to differ from tide predictions.
- Do not use a tide-height prediction as if it were a tidal-current prediction. NOAA states that the times and speeds of currents require separate, location-specific predictions.
- If using real data, identify the station, datum, units, date range and whether values are observed, predicted or forecast guidance. Do not invent a data series or describe synthetic values as observed.

**Sources inspected:**
- NOAA Tides & Currents, [About Harmonic Constituents](https://tidesandcurrents.noaa.gov/about_harmonic_constituents.html).
- NOAA Tides & Currents, [Frequently Asked Questions — prediction accuracy and observed water levels](https://tidesandcurrents.noaa.gov/faq.html).

**Status recommendation:** Keep `SOURCED`. The superposition idea is supported, but a marine-science/oceanography specialist should review the selected station, water-level datum, real-data interpretation and any local claims before approval.

### WCON-007 — Radioactive decay and half-life

**Candidate concepts:** ALG-017, FND-014, FND-013

**Desk-review finding:** OpenStax *University Physics Volume 3* §10.3 supports the exponential law for the number of undecayed nuclei and derives the half-life relation. It also defines activity as the magnitude of the decay rate. A second OpenStax source, *Physics* §22.3, explains the statistical character of individual nuclear decays and the half-life interpretation.

The record's current formula is potentially ambiguous because the symbol (A) is commonly used for activity, while (N) denotes the number of undecayed nuclei. Both decrease exponentially for a single nuclide with constant decay constant, but they are different quantities:

```text
N(t) = N₀ e^(−λt)
T₁/₂ = ln(2)/λ
Activity: 𝒜(t) = −dN/dt = λN(t) = 𝒜₀ e^(−λt)
```

Use a distinct symbol such as `𝒜` for activity so it is not confused with an arbitrary amplitude or the symbol (A) in other chapters. The decay constant (\lambda) has units of inverse time; therefore (\lambda t) is dimensionless. Activity is measured in becquerels (Bq), where 1 Bq means one decay per second. The number (N) is a count of nuclei, not an activity measurement.

**Mathematical and conceptual check:** Setting (N(T_{1/2})=N_0/2) gives (e^{-\lambda T_{1/2}}=1/2), hence (T_{1/2}=\ln 2/\lambda). Activity is proportional to (N) only when the decay constant is fixed for the nuclide being modelled.

**Required before approval:**
- Revise the mathematical description to show both (N(t)) and activity (𝓜(t)), and define every symbol and unit.
- Explain that a half-life is the statistical timescale for a large population of identical unstable nuclei; an individual nucleus does not decay on a predictable schedule.
- Explain that actual decay events are random. A smooth exponential curve describes the expected ensemble behaviour; measured counts fluctuate, especially for small samples or short counting intervals.
- Keep the model to one specified nuclide unless a mixture or decay chain is explicitly introduced. Mixtures with different decay constants generally require a sum of exponentials; daughter products may require additional equations.
- Distinguish activity from detector count rate. A measured count rate can depend on detection efficiency, geometry, background and other measurement factors.
- Use this as a mathematical/scientific example only. Do not imply that the model provides a medical diagnosis, radiation-safety judgement or treatment recommendation.
- The existing DOE handbook link in the candidate register was not inspected in this pass. OpenStax §10.3 and §22.3 were inspected and provide accessible supplementary support for the mathematical core; a nuclear-physics specialist should review the handbook and any applied radiation context before approval.

**Sources inspected:**
- OpenStax, *University Physics Volume 3*, [§10.3 Radioactive Decay](https://openstax.org/books/university-physics-volume-3/pages/10-3-radioactive-decay).
- OpenStax, *Physics*, [§22.3 Half-Life and Radiometric Dating](https://openstax.org/books/physics/pages/22-3-half-life-and-radiometric-dating).

**Status recommendation:** Keep `SOURCED`. Add the two OpenStax sources to the candidate register in a later register revision; verify the existing DOE reference separately. Nuclear-physics specialist review remains outstanding.

### WCON-008 — Population growth as an exponential model

**Candidate concepts:** ALG-017, FND-014

**Desk-review finding:** OpenStax *College Algebra* §6.1 defines exponential growth as a constant multiplicative (constant percentage) change over equal time intervals and gives the continuous-growth form. OpenStax §6.7 explicitly cautions that exponential models are often useful only over a limited horizon and discusses logistic growth when a limiting value is relevant.

Two common forms should be distinguished:

```text
Discrete equal-period model:  Pₙ = P₀(1 + g)ⁿ
Continuous model:            P(t) = P₀ e^(rt)
```

In the first form, (g) is the proportional change per period and (n) counts periods. In the second, (r) is a continuous net proportional growth rate per unit time and (t) is elapsed time. The parameters have different interpretations and should not be interchanged without deriving the relationship between them.

**Mathematical and modelling check:** For the continuous model, (rt) must be dimensionless, so (r) has units of inverse time. The model assumes a constant net proportional growth rate over the interval being modelled. A constant annual percentage change leads to a discrete multiplicative model; a constant continuous rate leads to the exponential form. A population count is a whole-number quantity even though the model curve is continuous, so approximate predicted counts should be rounded and explained.

**Required before approval:**
- State whether the lesson uses the discrete model or the continuous model, and define the time unit and rate convention.
- Explain that population change reflects births, deaths and migration within the chosen population boundary; a fitted net rate does not, by itself, explain those causes.
- Limit exponential extrapolation to a justified time horizon. It cannot describe unlimited growth forever.
- Introduce a logistic model only when its carrying-capacity assumptions are relevant and supportable; do not treat the logistic curve as automatically correct for every population.
- If real census or demographic data are used, state the source, population definition/boundary, reference dates, units, revisions and relevant uncertainty. Check whether the time series is comparable across boundaries and definitions.
- If using synthetic data for practice, label every table and graph as synthetic and do not imply that it describes an actual city, country or community.

**Sources inspected:**
- OpenStax, *College Algebra*, [§6.1 Exponential Functions](https://openstax.org/books/college-algebra/pages/6-1-exponential-functions).
- OpenStax, *College Algebra*, [§6.7 Exponential and Logarithmic Models](https://openstax.org/books/college-algebra/pages/6-7-exponential-and-logarithmic-models).

**Status recommendation:** Keep `SOURCED`. The algebraic model is source-supported; a demography/ecology specialist should review any chosen real-world data, population boundary and interpretation before approval.

## 3. Batch summary

| Connection | Source support | Main editorial risk | Status |
|---|---|---|---|
| WCON-005 — Waves | OpenStax supports sinusoidal wave equations and phase speed | Confusing wave-pattern speed with medium-particle motion; overlooking dispersion | SOURCED; desk review recorded |
| WCON-006 — Tides | NOAA supports local harmonic constituents and their summation | Treating one sine wave or one station's constants as universal; confusing tide predictions with observed levels or currents | SOURCED; desk review recorded |
| WCON-007 — Radioactive decay | OpenStax supports the decay law, half-life and activity | Conflating nuclei count with activity; hiding statistical variation or measurement limits | SOURCED; desk review recorded |
| WCON-008 — Population growth | OpenStax supports exponential and logistic models | Extrapolating exponential growth indefinitely; confusing synthetic examples with demographic evidence | SOURCED; desk review recorded |

## 4. What was and was not checked

**Checked:** the cited OpenStax and NOAA pages; the relationships (v=f\lambda), (T_{1/2}=\ln 2/\lambda) and (\mathcal{A}=\lambda N); dimensions of the principal variables and rates; the conceptual distinction between predicted astronomical tides and observed water levels; and the distinction between exponential and logistic growth models.

**Not checked:** whether the four concept-ID sets exist or map to the intended outcomes in the actual workbook; whether every concept or outcome is covered; the DOE PDF listed in the WCON-007 register row; a particular tide-station dataset or demographic dataset; specialist human review; a complete lesson, diagrams, exercises or answer keys; accessibility/rendering; automated build or regression checks; or any external learner activity.

## 5. Overall action before approval

Keep WCON-005 to WCON-008 in `SOURCED`. The register's reviewer fields remain unassigned. Before manuscript approval, update the WCON-007 and WCON-008 source fields with the supplementary OpenStax references, inspect the existing DOE handbook reference, validate concept and outcome IDs against the workbook, obtain relevant physics/oceanography/nuclear-physics/demography review, and complete the project's internal mathematical and editorial QA. No external learner testing is required or proposed.
