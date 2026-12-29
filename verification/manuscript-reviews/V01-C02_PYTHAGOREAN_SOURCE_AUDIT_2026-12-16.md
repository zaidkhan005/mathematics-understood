# Internal source-level audit — V01-C02 Pythagorean theorem manuscript

**Review date:** 16 December 2026  
**Target:** Pull request #14, branch `release/v01-pythagorean-proof-lesson-2026-12-15`  
**Reviewed file:** `manuscripts/volume-01-foundations/V01-C02-pythagorean-theorem-discovery-to-proof.md`  
**Reviewed blob:** `8c294072eb524eba3da23e0fda65c2bf0246bbf2`  
**Review type:** Internal mathematical and source-notation desk audit  
**Status:** Preliminary review; publication blocked pending correction and specialist review

## 1. Scope and method

Fetched the complete 429-line manuscript from the exact PR #14 head branch and inspected the source text, proof sequence, numerical examples, exercise answers, and notation tokens. Recomputed the numerical examples and checked the algebraic area argument independently.

This is a source-level review. It does not establish how the file renders in a particular Markdown, PDF, EPUB, or website pipeline. No specialist human review, second-person recomputation, or accessibility/rendering test was performed in this audit.

## 2. Findings

### MATH-TEX-001 — malformed non-example equation

**Severity:** Major editorial/notation defect  
**Location:** Section 2, source line 39

The source contains:

`e16=4^2.`

This is not a valid mathematical expression for the intended non-example. The surrounding explanation says the relation does not hold for every triple, and the likely intended comparison is `(2^2+3^2\\ne4^2)`. The author must correct the source explicitly; do not silently infer the intended expression in the published text.

### MATH-TEX-002 — missing TeX command introducer

**Severity:** Major rendering/notation defect  
**Location:** Section 5, source line 134

The source contains:

`4left(\\frac12 ab\\right)=2ab.`

The command is written as `left` rather than `\\left`. A robust alternative is simply `4(\\frac12 ab)=2ab`, which avoids unnecessary sizing commands.

### MATH-TEX-003 — square-root commands are plain text

**Severity:** Major rendering/notation defect  
**Locations:** Sections 6 and 10; source lines 200, 224, 240, 322, 346, 365, 412–414

Examples include `sqrt{100}`, `sqrt{144}`, `sqrt{225}`, and `sqrt{3600}` without the required TeX command backslash. These should be written as `\\sqrt{...}` in math-delimited contexts or expressed in a renderer-safe equivalent. The answer-key and internal-QA list repeat this issue.

### MATH-CONTENT-001 — central-square argument is plausible but needs diagram/proof review

**Severity:** Review required; no demonstrated mathematical error found

The manuscript argues that each central angle is the sum of the two acute angles of neighbouring congruent right triangles and is therefore `90^\\circ`. This is the standard rearrangement argument when the triangles are oriented so that one acute angle of each complementary pair meets at each central vertex. The prose should make the orientation explicit or include a labelled diagram. The present text description is not yet a substitute for inspecting the actual diagram geometry, which is not supplied as an asset in this PR.

## 3. Mathematical checks performed

- Re-expanded `(a+b)^2=a^2+2ab+b^2`.
- Recomputed `4(\\frac12 ab)=2ab`.
- Re-derived `(a+b)^2=2ab+c^2\\Rightarrow a^2+b^2=c^2`.
- Rechecked the numerical triples `(3,4,5)`, `(5,12,13)`, `(6,8,10)`, and `(7,24,25)`.
- Recomputed the missing-side and diagonal examples: `\\sqrt{9^2+12^2}=15`, `\\sqrt{17^2-8^2}=15`, and `\\sqrt{48^2+36^2}=60`.
- Confirmed the positive-root choice is appropriate for positive lengths.
- Confirmed the manuscript states the right-angle hypothesis and distinguishes lengths from square units.

These checks support the algebra and arithmetic reviewed; they do not establish complete publication readiness.

## 4. Required corrections before approval

1. Correct the malformed non-example equation in Section 2.
2. Correct all missing TeX command backslashes, including every square-root occurrence in examples, solutions, and QA notes.
3. Inspect the complete rendered lesson after correction in the intended publication format; verify that all equations display correctly.
4. Add or commission a labelled diagram for the area rearrangement, or strengthen the prose enough that the central-angle orientation is unambiguous without one.
5. Obtain an independent geometry specialist review and a second-person answer-key recomputation.
6. Verify the proposed GEO-005 concept ID, exact learning outcomes, and prerequisites against the complete working curriculum workbook before fixing placement.

## 5. Evidence boundary

No external learner testing, interviews, surveys, recruitment, or usability study was conducted or requested. None is required by current project policy. This audit is an internal source-level mathematical/notation check, not learner validation and not specialist approval.

**Disposition:** Do not approve PR #14 for publication in its current source form. The core area-proof algebra and checked numerical results appear correct, but the notation defects are visible and the diagram/progression review remains incomplete.
