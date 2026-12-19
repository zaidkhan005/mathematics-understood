# World-Connection Desk Review — Batch 04 (WCON-013 to WCON-016)

**Date:** 19 December 2026  
**Review type:** Internal mathematical, source and historical desk review  
**Status:** Preliminary review only. The four register entries remain `SOURCED`; this document does not confer specialist approval or manuscript approval. No external learner testing is conducted or required.

## Scope and evidence boundary

This review examines whether the stated mathematical structures are correct, whether cited sources support the bounded claims, and what a self-study lesson must explain or qualify. It does not establish that these contexts improve learning. Historical interpretation is not settled by a single reference page; where possible, scholarly publications and institutional sources are paired with specialist reference material.

The register remains a working planning resource, not an approved final table of contents. A desk review is not a substitute for a historian, music theorist/acoustician, or architectural historian where specialist interpretation is needed.

## WCON-013 — Brahmagupta, zero and signed quantities

**Mathematical core.** The connection concerns arithmetic rules for positive quantities, debts (negative quantities), and zero. A modern lesson can state and justify the familiar integer rules:
- (a+0=a) and (a-a=0);
- (a+(-a)=0);
- the product of two numbers with the same sign is positive, and with opposite signs is negative;
- (a\cdot0=0).

It must separately state that division by zero is undefined in ordinary real-number arithmetic. In particular, no real number (q) satisfies (0\cdot q=5), and every real (q) satisfies (0\cdot q=0), so (0/0) cannot select a unique quotient.

**Historical boundary.** MacTutor's specialist biography reports that Brahmagupta's *Brahmasphutasiddhanta* (628 CE) defined zero through subtracting a number from itself and gave rules for zero and debts/fortunes. The same source explicitly notes that his attempted division-by-zero rules do not match modern arithmetic, including the claim that zero divided by zero is zero. This is a useful historical case precisely because mathematical practice and later formal conventions are not identical.

Do not say that Brahmagupta simply "invented zero", that he established every modern rule, or that the historical record has a single inventor. The wider history of zero includes distinct developments as placeholder, numeral and number.

**Internal check.** The modern statements above follow from the field axioms / ordinary real arithmetic; the historical claims are limited to the cited account. The proposed lesson should contrast historical wording with modern notation without silently correcting the historical source.

**Sources**
- MacTutor, [Brahmagupta (598–670)](https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/).
- MacTutor, [Zero](https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/) (historical overview; use cautiously as a secondary reference, not as a substitute for primary-text scholarship).

**Uncertainty / specialist review.** A historian of Indian mathematics should check any direct quotation, translation, chronology, manuscript context and claims about transmission before publication. The current register's status should remain `SOURCED`.

## WCON-014 — Algebra's historical development and al-Khwarizmi

**Mathematical core.** Algebraic reasoning includes representing unknown quantities, transforming equations while preserving equivalence, and describing general relationships. A simple modern example is
[
3x+2=4-2x
\quad\Longleftrightarrow\quad
5x+2=4
\quad\Longleftrightarrow\quad
5x=2
\quad\Longleftrightarrow\quad
x=\frac25.
]
Each equivalence is justified by adding `2x` to both sides and then subtracting `2` from both sides, followed by division by the nonzero coefficient `5`.

**Historical boundary.** Al-Khwarizmi's ninth-century treatise on *al-jabr wa'l-muqabala* is central to the history of algebra as a systematic discipline and to the history of the word "algebra". However, algebraic problem-solving traditions predate this work, including Babylonian and other traditions. The treatise used rhetorical procedures and geometric demonstrations rather than modern symbolic notation. Its importance should be explained without calling al-Khwarizmi the sole inventor of algebra.

The Cambridge history chapter by J. L. Berggren situates medieval Islamic mathematics within multiple inherited and developing traditions and notes the sophisticated algebraic work achieved without modern symbolism. The MacTutor overview is useful for orientation, but should not be the sole authority for historiographical claims.

**Internal check.** The displayed equation chain is equivalent at every step over the real numbers; no division by zero occurs. Do not imply that the historical author wrote this modern symbolic line or used the same concept of an equation in precisely the modern sense.

**Sources**
- J. L. Berggren, “Islamic Mathematics,” *The Cambridge History of Science* (2013), [DOI 10.1017/CHO9780511974007.004](https://doi.org/10.1017/CHO9780511974007.004).
- MacTutor, [Al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/).
- UNESCO Silk Roads, [Algebra](https://en.unesco.org/silkroad/sites/default/files/knowledge-bank-article/vol_IVb%20silk%20road_mathematical%20sciences.pdf).

**Uncertainty / specialist review.** A historian of mathematics should review transliteration, translation of *al-jabr* and *al-muqabala*, dating, and any statement about precedence or influence. Avoid a linear "Babylonian → Greek → Arab → European" account that erases parallel traditions and exchanges.

## WCON-015 — Frequency ratios and musical intervals

**Mathematical core.** For two steady tones with frequencies (f_1) and (f_2), their frequency ratio can be written (f_2/f_1). In an octave, the upper frequency is twice the lower frequency: (f_2/f_1=2). A perfect fifth in a just-intonation example has ratio (3/2). In twelve-tone equal temperament, each semitone multiplies frequency by (2^{1/12}), so an octave comprises twelve equal logarithmic steps:
[
f_k=f_0,2^{k/12},\
qquad k=0,1,\ldots,12.
]
The ratio after twelve steps is (2), since ((2^{1/12})^{12}=2).

**Critical qualification.** These are mathematical descriptions of specified tuning systems, not universal laws governing all musical cultures or all instruments. Just intonation and equal temperament are different ways of organising intervals. The numerical ratio alone does not explain musical beauty, consonance, preference or cultural meaning. Timbre, performance, context, tuning practice and auditory perception matter.

**Internal check.** The equal-tempered formula is internally consistent: adjacent notes have the same frequency multiplier and twelve semitones produce an octave. If cents are introduced, define them as (1200\log_2(f_2/f_1)); do not mix a linear frequency difference with a logarithmic interval.

**Sources**
- University of Maryland, [Piano and Music](https://physics.umd.edu/hep/drew/music/) (introductory physics explanation; useful for string-frequency relationships, not a comprehensive musicological account).
- Yale University, [The Mathematics of Music](https://www.stat.yale.edu/~zf59/MathematicsOfMusic.pdf) (mathematical exposition; check the precise section and tuning assumptions before quoting).
- For a published cross-cultural caution, the manuscript must add an appropriate peer-reviewed music cognition / ethnomusicology source before making claims about universality or preference. No such broad claim is approved by this desk review.

**Uncertainty / specialist review.** A music theorist or acoustician should review tuning terminology, examples, instrument assumptions and the distinction between physical frequency, perceived pitch and musical interval. An ethnomusicologist is needed for claims comparing musical cultures.

## WCON-016 — Architecture, scale, symmetry and proportion

**Mathematical core.** A scale drawing uses a constant ratio between drawing length and represented length. For example, at scale (1:100), a (3.6\text{ cm}) segment represents (360\text{ cm}=3.6\text{ m}), provided both lengths use compatible units. Symmetry can be described by transformations (such as reflection, rotation and translation) that preserve specified geometric properties. Tessellation asks whether shapes cover a plane without gaps or overlaps.

**Historical and cultural boundary.** The Metropolitan Museum of Art describes geometric decoration in Islamic art through repetition, symmetry and grids, while also tracing shapes and patterns to earlier Byzantine, Sasanian, Greek and Roman traditions and subsequent adaptation. This prevents the simplistic claim that geometric ornament originated in one culture or was caused by one religious rule. Peter Lu and Paul Steinhardt's 2007 *Science* paper argues for the use of girih-tile constructions in some medieval Islamic patterns and identifies quasi-crystalline-like examples. That is a specific scholarly argument about particular evidence, not proof that all such patterns used one method or that artisans possessed modern crystallographic theory.

**Internal check.** The scale calculation is dimensionally consistent. A lesson must distinguish similarity (preserved angles and proportional lengths) from congruence (same size and shape), and distinguish a mathematical symmetry of an ideal pattern from the tolerances and material constraints of a built object.

**Sources**
- The Metropolitan Museum of Art, [Primary Characteristics of Islamic Geometric Decoration](https://www.metmuseum.org/learn/educators/curriculum-resources/art-of-the-islamic-world/unit-three/primary-characteristics-of-islamic-geometric-decoration).
- The Metropolitan Museum of Art, [Geometric Patterns in Islamic Art](https://www.metmuseum.org/essays/geometric-patterns-in-islamic-art).
- Peter J. Lu and Paul J. Steinhardt, “Decagonal and quasi-crystalline tilings in medieval Islamic architecture,” *Science* 315 (2007), 1106–1110, [DOI 10.1126/science.1135491](https://doi.org/10.1126/science.1135491).
- Felix Arnold, “Mathematics and the Islamic Architecture of Córdoba,” *Arts* 7(3) (2018), 35, [DOI 10.3390/arts7030035](https://doi.org/10.3390/arts7030035).

**Uncertainty / specialist review.** An architectural historian should review regional, chronological and craft claims. A geometer should check any detailed reconstruction of a pattern. Do not label a pattern "golden ratio" without measurement and source evidence.

## Batch-level disposition

| ID | Mathematical desk check | Source / context check | Disposition |
|---|---|---|---|
| WCON-013 | Modern integer and zero rules checked; historical arithmetic distinguished | Secondary historical references located | Retain `SOURCED`; historian review needed |
| WCON-014 | Equation-equivalence example checked | Cambridge / UNESCO / MacTutor sources located | Retain `SOURCED`; historian review needed |
| WCON-015 | Frequency-ratio and equal-temperament identities checked | Introductory physics / mathematics sources located | Retain `SOURCED`; music specialist review and better perception source needed |
| WCON-016 | Scale calculation and geometric distinctions checked | Museum, peer-reviewed article and architectural study located | Retain `SOURCED`; architectural / geometry review needed |

### Checks performed in this batch

- Read the four existing register records and their concept-ID assignments.
- Checked the modern arithmetic, equation-equivalence, frequency-ratio and scale examples stated above.
- Compared historical and contextual claims with the listed secondary, scholarly and institutional sources.
- Identified unsupported universal or single-inventor formulations to avoid.
- Recorded where specialist review is still required.

### Checks not performed

- No primary manuscript collation or original-language translation review.
- No independent specialist review.
- No validation of the register's concept IDs against the current curriculum workbook.
- No manuscript integration, learner study, external usability study or learner testing.
- No automated repository-wide link checker, full build or rendered-book regression test.

**Release implication:** none of these four connections is approved for final manuscript use solely by this desk review. Keep register status at `SOURCED` until the required domain and mathematical reviews are recorded.
