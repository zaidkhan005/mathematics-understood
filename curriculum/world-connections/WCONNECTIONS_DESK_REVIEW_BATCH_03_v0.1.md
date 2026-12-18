# World-Connection Review Batch 03 — WCON-009 to WCON-012

**Date:** 18 December 2026  
**Review type:** Preliminary mathematical and source desk review  
**Status:** Internal review only; not specialist approval or manuscript approval. No external learner testing is conducted or required.

## Evidence boundary

This review checks whether sources support the mathematical structures and bounded contextual claims. It does not establish that a connection improves learning. The register remains a working candidate map, not a mandatory table of contents.

Sources inspected:
- OpenStax, *Algebra and Trigonometry 2e*, §6.1: https://openstax.org/books/algebra-and-trigonometry-2e/pages/6-1-exponential-functions
- OpenStax, *University Physics Volume 2*, §15.3: https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac
- Engineering LibreTexts, *Sinusoidal Steady State and the Series RLC Circuit*: https://eng.libretexts.org/Bookshelves/Electrical_Engineering/Introductory_Electrical_Engineering/A_First_Course_in_Electrical_and_Computer_Engineering_(Scharf)/03%3A_Phasors/3.06%3A_Sinusoidal_Steady_State_and_the_Series_RLC_Circuit
- RFC 8017, *PKCS #1: RSA Cryptography Specifications Version 2.2* (November 2016): https://www.rfc-editor.org/rfc/rfc8017.html
- Toke Lindegaard Knudsen, “Mathematics in India until 650 CE,” *Oxford Handbook of Science and Medicine in the Classical World* (2018), pp. 83–94: https://doi.org/10.1093/oxfordhb/9780199734146.013.52
- MacTutor, “Indian numerals”: https://mathshistory.st-andrews.ac.uk/HistTopics/Indian_numerals/

These are source checks, not a systematic literature review. RFC 8017 is a technical standard; Oxford Academic is a scholarly handbook; OpenStax is an open textbook; MacTutor is a secondary history resource and does not replace specialist historiographical review.

## WCON-009 — Compound interest and repeated percentage growth

Candidate formula:
\[
A(t)=P\left(1+\frac{r}{n}\right)^{nt},
\]
where (P) is principal, (r) nominal annual rate as a decimal, (n) compounding periods per year and (t) years.

For one period the balance is multiplied by (1+r/n); repeated multiplication over (nt) periods gives the power, under the stated periodic convention. Do not confuse nominal annual rate (r) with a per-period rate (i), for which the equivalent form is (A=P(1+i)^N). OpenStax §6.1 states the formula, variable meanings and a quarterly-compounding example.

Safeguards: derive the recurrence first; keep rate and time units compatible; distinguish finite compounding from continuous compounding; label synthetic examples; state that fees, taxes, withdrawals, inflation and variable rates are omitted unless modelled. This is educational mathematics, not a financial-product recommendation.

**Disposition:** Formula supported at textbook level. Financial-domain specialist review remains appropriate. Keep status `SOURCED`.

## WCON-010 — Complex numbers and phasors in AC circuits

Under sinusoidal steady-state assumptions and a consistent phasor convention, ideal series RLC impedance can be written
\[
Z=R+j\left(\omega L-\frac{1}{\omega C}\right),\qquad j^2=-1.
\]
OpenStax §15.3 supports phasor diagrams, phase differences and the impedance magnitude ( |Z|=\sqrt{R^2+(X_L-X_C)^2} ). Engineering LibreTexts explicitly supports the complex impedance form and (V=ZI).

Distinguish a time-domain sinusoid, its amplitude/phase phasor representation, and complex impedance. A phasor is a mathematical representation, not a literal rotating physical point. Define (j) as the engineering convention for the imaginary unit; declare sine/cosine and peak/RMS conventions; derive (Z_R=R), (Z_L=j\omega L), (Z_C=1/(j\omega C)) before combining. State ideal-component and steady-state assumptions; do not imply this method alone describes arbitrary transients or nonlinear devices. Keep as an optional advanced connection, not a prerequisite for complex arithmetic.

**Disposition:** Mathematical connection supported by open university-level sources. Electrical-engineering specialist review is required for publication, especially sign conventions and physical interpretation. Keep status `SOURCED`.

## WCON-011 — Modular arithmetic in public-key cryptography

RFC 8017 §3.1 defines RSA public-key components (n,e). Sections 5.1.1–5.1.2 specify RSA encryption/decryption primitives; RSAEP computes (c=m^e\bmod n) for an admissible message representative. Section 7.1 specifies RSAES-OAEP and its encoding construction and conditional security assumptions.

This supports a modular-exponentiation connection, not the oversimplification that deployed RSA security is simply “multiplying primes.” Distinguish the raw primitive from a complete encryption scheme. Use tiny numbers only as explicitly insecure arithmetic demonstrations. Explain that deployed schemes require encoding/padding, valid key parameters and correct implementations; never describe a toy implementation as secure.

**Curriculum gap:** the register flags that FND-007 may not explicitly include modular arithmetic. This review cannot resolve exact outcomes without the workbook. Reconcile the concept inventory first; add a defined outcome or optional extension rather than assuming unrecorded prior knowledge.

**Disposition:** Core mathematical connection supported by RFC 8017. Cryptography specialist review and curriculum outcome mapping remain required. Keep status `SOURCED`.

## WCON-012 — Development and transmission of Indian positional numerals

Teach the mathematical distinction among base-ten positional place value, zero as a placeholder, and zero as a number. Historically distinguish the development of place-value principles, numeral-symbol forms, zero's uses in texts, and later transmission/adaptation.

Knudsen's scholarly handbook chapter surveys Indian mathematics through 650 CE, including decimal place-value notation and zero. MacTutor's survey discusses competing hypotheses about Brahmi numeral-symbol origins and the limits of surviving evidence. Together these sources support the broad significance of Indian mathematics in the history of positional decimal notation; they do not justify a single-inventor or simple single-route story.

Do not collapse these questions:
1. When and where positional decimal notation is attested;
2. how digit-symbol forms developed;
3. how zero functioned as placeholder and number in different texts;
4. how numeral forms and methods travelled and were adapted.

A source on place-value history does not automatically establish the origin of every glyph. Date claims only when the source supports the date, and specify whether it concerns a text, manuscript, inscription or mathematical practice. Avoid “one person invented zero” and avoid attributing the whole modern decimal numeral system to one person or civilisation.

**Disposition:** Valuable history-of-mathematics candidate, but chronology, terminology and transmission narrative require a historian of mathematics. Keep status `SOURCED`.

## Cross-entry findings

| ID | Mathematical/source support | Remaining review |
|---|---|---|
| WCON-009 | Compound-interest recurrence and formula supported by OpenStax | Financial-domain specialist |
| WCON-010 | Phasor/impedance structure supported by OpenStax and engineering text | Electrical-engineering specialist |
| WCON-011 | Modular exponentiation and RSA primitive supported by RFC 8017 | Cryptography specialist; outcome mapping |
| WCON-012 | Broad Indian positional-decimal history supported by Oxford handbook and MacTutor | Historian of mathematics |

No candidate is promoted to `REVIEWED` or `APPROVED`; reviewer fields remain unassigned.

## Checks completed / not completed

**Completed:** formula and parameter check for WCON-009; distinction between phasor diagrams and complex impedance for WCON-010; RSA primitive/OAEP scope check against RFC 8017; bounded historical claim check for WCON-012; identified the unresolved modular-arithmetic outcome mapping.

**Not completed:** workbook-level concept-ID extraction; full dependency-graph audit; specialist human review; manuscript drafting; automated build/link/layout checks. No external learner testing was conducted or is part of policy.

## Next action

Reconcile exact concept/outcome IDs against the workbook before embedding these contexts in manuscripts. Obtain specialist review for financial, electrical-engineering, cryptography and history claims where noted.
