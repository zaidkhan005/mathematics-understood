# Self-Study Benchmark and Internal QA Protocol

**Project:** Mathematics, Understood  
**Version:** 1.0  
**Status:** Current operating protocol  
**Adopted:** 6 December 2026  
**Governing documents:** Project Bible v1.6; Independent Learning Architecture v1.3

## 1. Purpose

This protocol provides a repeatable way to discover strong independent-study resources and review the project's own mathematics and instructional materials without conducting external learner testing.

It has two distinct streams: (1) a resource benchmark that examines community recommendations and established self-study materials to discover formats and features readers repeatedly seek; and (2) internal quality assurance that verifies mathematical, instructional, factual, source, accessibility and technical quality. Do not combine these into a single “effectiveness” score.

## 2. Explicit boundary: no external learner testing

The project does not recruit participants, interview learners, run surveys, observe external learners using draft chapters, collect research data from readers or conduct external usability studies. None of these activities is a release gate.

Diagnostics, exercise sets, quizzes, formative checks, self-assessment, hints, answer keys, full worked solutions, changed-context tasks and progress records remain in the books as learning materials for future readers to use privately. They are not participant-study instruments. Do not request that readers send their scores, work samples or progress records to the project.

An internal reviewer may perform a **simulated novice read-through** by adopting an assumed prerequisite profile and looking for missing definitions, hidden steps, ambiguous instructions or navigation failures. This is an editorial simulation only, not a real learner, usability study, independent sample or empirical evidence.

Do not use terms such as “learner-tested”, “user-validated”, “empirically validated” or “proven effective” unless actual suitable evidence exists and supports the exact statement. State precisely what was and was not checked.

## 3. Resource benchmark

### 3.1 Resource types

Scan complementary formats: complete textbooks; written notes and tutorials; worked examples and exercises with answers/full solutions; video explanations; visualisation and graphing tools; proof and problem-solving texts; complete university course materials; diagnostic and cumulative practice resources; and reference works or mathematical histories.

### 3.2 Discovery sources

Use repeated recommendations in relevant independent-learning communities, curated lists from universities/libraries/mathematics departments, established textbooks, public course materials, scholarly reviews and direct inspection of candidate resources.

Record the access date. For community sources, note the community, post date, visible engagement snapshot if useful and exact recommendation. Posts and votes are self-selected, anecdotal signals—not representative survey results. Repeated recommendations indicate visibility or interest, not efficacy.

### 3.3 Candidate review fields

| Field | What to record |
|---|---|
| Identity | Title, author/organisation, stable URL, version/edition |
| Discovery signal | Community recommendation, curated listing, scholarly reference or direct discovery |
| Intended audience | Level, assumed background, target topics |
| Scope and sequence | Coverage, progression, prerequisite transparency |
| Instruction | Explanations, definitions, examples, proofs, derivations, modelling |
| Practice | Exercise range, difficulty progression, mixed practice, problem posing |
| Feedback | Answers, full solutions, hints, error explanations, automated feedback |
| Representation | Text, diagrams, graphs, animations, manipulatives, code |
| Independent support | Navigation, glossary, worked examples, repair routes, study guidance |
| Accessibility | Language, readability, alternative representations, assistive compatibility where known |
| Access | Cost, account requirements, internet dependence, downloadable/offline materials |
| Rights | Licence, reuse terms, attribution and restrictions |
| Strengths and limits | Topic-specific benefits, omissions, assumptions and barriers |
| Evidence type | Popularity signal, expert/resource judgment, learning-science evidence, mathematical review |
| Confidence | High / medium / low, with reason and open questions |

Recheck price, access, licence and account requirements before public recommendation or reuse. Do not copy proprietary content without rights.

### 3.4 Design-pattern synthesis

Identify recurring useful features rather than copying a brand or its content. Possible patterns include coherent course structure, detailed worked examples, exercises paired with solutions, explicit prerequisite assumptions, alternative explanations, visual intuition, proofs, cumulative review and downloadable materials. Record trade-offs as well as strengths.

## 4. Evidence discipline

Keep these categories separate:

- **Popularity/discovery:** repeated mentions or visibility in the sampled communities and resource collections.
- **Resource inspection:** direct inspection of what a resource contains.
- **Mathematical verification:** a result, proof, solution or representation checked by an appropriate method.
- **Learning-science evidence:** research supporting a defined design principle for the studied population, domain and conditions.
- **Project inference:** a proposed application to this series; a design judgment, not established efficacy.
- **Unknown:** evidence does not answer the question.

Do not treat sentiment, votes, downloads, page views, rankings or testimonials as causal learning evidence. For research, record publication date, design, population, mathematical domain, intervention, outcomes, limitations and implications. Prefer original papers, systematic reviews, meta-analyses and authoritative consensus reports. Do not generalise results across age groups, subjects or classroom/independent-study settings without justification.

See Project Bible v1.6 §15 and the evidence register in Independent Learning Architecture v1.3 §12. For dated benchmark records, see the [initial resource scan — 6 December 2026](COMMUNITY_AND_OPEN_RESOURCE_SCAN_2026-12-06.md) and the [refreshed community and open-resource scan — 25 December 2026](COMMUNITY_AND_OPEN_RESOURCE_SCAN_2026-12-25.md). For the 24 December 2026 mathematics-specific synthesis of spacing/retrieval and worked examples, see [Mathematics Learning Evidence Note — 24 December 2026](MATHEMATICS_LEARNING_EVIDENCE_NOTE_2026-12-24.md). For the 1 January 2027 update covering mathematics-specific spacing/retrieval, a cross-domain school-classroom meta-analysis and an undergraduate STEM implementation review, see [Mathematics Learning Evidence Update — 1 January 2027](MATHEMATICS_LEARNING_EVIDENCE_UPDATE_2027-01-01.md). For the 2 January 2027 note on a self-paced online mathematics course for NEET learners in Finland, see [Mathematics Learning Evidence Update — 2 January 2027](MATHEMATICS_LEARNING_EVIDENCE_UPDATE_2027-01-02.md); its findings are programme- and population-specific and are not evidence of this series' efficacy.

## 5. Internal QA workflow

### 5.1 Scope and curriculum

Identify reader, entry point, outcomes, scope and boundaries. Check prerequisite edges and explain the dependency mechanism. Distinguish core prerequisite knowledge from helpful, contextual and co-requisite knowledge. Check repair routes, navigation, conventions, domains and assumptions.

### 5.2 Mathematical audit

- Re-derive important identities, theorems, formulas and worked results.
- Check definitions, hypotheses, quantifiers, implication direction, domains and hidden assumptions.
- Verify that each proof establishes the precise claim stated.
- Recompute every answer key and worked solution; check intermediate steps, units, signs, rounding and domains.
- Check examples, counterexamples, boundary cases, degenerate cases and limiting cases.
- Use substitution, dimensional analysis, numerical checks, symbolic algebra or code when useful. Numerical sampling can detect errors but cannot prove a general theorem.
- Check diagrams, axes, scales, geometric relationships, labels and conventions.

### 5.3 Instructional/self-study audit

Check terminology before use, notation consistency, visible reasoning, representative examples, deliberate practice progression, graduated hints, complete solution reasoning, error diagnosis and specific repair routes. Check mastery criteria for relevance and false precision. Teach transfer through explicit comparison of mathematical structures rather than merely adding a word problem.

### 5.4 Simulated novice and adversarial reviews

Assume the reader knows only the stated prerequisites. Look for undefined terms, skipped algebraic/logical/geometric steps, plausible misinterpretations, ambiguous instructions, missing help routes, solutions that answer the wrong question, counterexamples, boundary cases and unproven assumptions.

Record reviewer role, assumed prerequisite profile, files/sections inspected and issues found. Label the record “internal simulation”; never describe it as learner feedback.

### 5.5 Source, factual and contextual audit

Link significant non-obvious factual claims to suitable sources. Verify dates, authorship, DOI/URL and exact support. Check units, uncertainty and model limitations. Separate theorem from empirical fact, assumption, estimate and interpretation. Verify historical/cultural attributions using scholarly or archival sources. Recheck rights and attribution. Avoid simplistic historical conspiracy claims.

### 5.6 Accessibility and technical audit

Inspect reading order, headings, notation, tables, alternative text, accessible alternatives, colour dependence, figures at publication size, labels, scales and contrast. Render the target format. Run link, build, formatting, lint and regression checks where tooling exists; record what could not be run and why.

### 5.7 Specialist review

Request qualified human review when mathematics, proof technique, scientific application, historical attribution, accessibility or licensing exceeds the team's ability to check responsibly. Record the reviewer's actual role and scope. Never imply approval that did not occur.

## 6. Defect severity and release rules

| Severity | Typical examples | Release treatment |
|---|---|---|
| Critical | False theorem; invalid proof; systematically wrong answer key; omission changing the result | Blocks release; correct and recheck |
| Major | Missing essential reasoning; incorrect prerequisite route; unusable solution; materially misleading model/source claim | Blocks release; correct and recheck |
| Moderate | Ambiguous notation; weak example; confusing visual; incomplete misconception explanation; broken non-critical cross-reference | Correct or explicitly disposition before final publication |
| Minor | Typo or formatting issue that does not alter meaning | Log and correct in editorial pass |

A severity label must identify the affected claim/task/file and reason. Do not downgrade defects to meet a schedule.

## 7. Required QA record

For each chapter or substantial artefact, record ID/title/version, intended reader, scope/outcomes/prerequisites, reviewer roles and scope, derivations/proof checks/recomputations, source claims checked, simulated novice/adversarial notes, accessibility/visual/rendered checks, automated checks and versions, specialist reviews, defects/corrections/regression checks, limitations and checks not performed, and final disposition.

Never fill in a check retrospectively as though it had been performed before publication. “Not run” is more accurate than an unsupported pass.

## 8. Limits

This protocol establishes a disciplined method for resource discovery and internal artefact review. It does not measure how many people learn, prove that a method works, estimate comparative gains, validate long-term retention, establish universal accessibility or demonstrate every reader can study independently.

The project may state which design features were inspired by community recommendations, which research informed decisions, which checks were performed, who reviewed the material and what uncertainty remains. Do not overstate these facts.

## 9. Compact review report

**Artefact/version:**  
**Intended reader/prerequisites:**  
**Date and reviewers:**  
**Scope inspected:**  
**Resource benchmark references:**  
**Mathematical checks:**  
**Instructional/simulated checks:**  
**Sources/context checked:**  
**Accessibility/visual/technical checks:**  
**Specialist review:**  
**Defects/status:**  
**Checks not run and why:**  
**Unresolved uncertainty:**  
**Disposition:**  
**Exact public status wording permitted:**  
