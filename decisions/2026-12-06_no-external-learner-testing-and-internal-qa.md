# Decision — No External Learner Testing; Community Benchmark and Internal QA

**Date:** 6 December 2026  
**Project:** Mathematics, Understood  
**Status:** Current project direction; governs new work from v1.6 onward

## Decision

The project will not conduct independent testing with external learners. It will not recruit participants, interview learners, run surveys, observe external learners using draft chapters, collect participant data or impose external usability studies as release gates.

The project will instead use:

1. **Community-informed resource benchmarking:** discover resources and design patterns repeatedly recommended by independent learners and identified in high-quality self-study collections. Treat popularity, recommendations, engagement and vote totals as discovery signals only—not proof of efficacy.
2. **Internal quality assurance:** conduct documented mathematical, instructional, prerequisite, source, contextual, accessibility, visual, specialist and technical reviews appropriate to each artefact.

## Reasons

The objective is to create self-contained materials for independent study. The project can examine the public landscape of established self-study resources and incorporate relevant research without running external learner trials.

Internal processes can check many high-risk properties: definitions and proof correctness, derivations, answer keys, prerequisite reasoning, source attribution, model assumptions, navigation, accessible alternatives and rendering. These checks are necessary, although they do not establish measured learning outcomes or guarantee usability for every reader.

Community discussions can identify what independent learners seek and which resources are repeatedly recommended. They are self-selected and anecdotal; they cannot establish method effectiveness or universal suitability.

## Consequences

- Project Bible v1.6 and Independent Learning Architecture v1.2 become the active governance references.
- The operating procedure is [Self-Study Benchmark and Internal QA Protocol v1.0](../verification/self-study-quality/SELF_STUDY_BENCHMARK_AND_INTERNAL_QA_PROTOCOL_v1.0.md).
- The initial discovery snapshot is [Community and Open Resource Scan, 6 December 2026](../verification/self-study-quality/COMMUNITY_AND_OPEN_RESOURCE_SCAN_2026-12-06.md).
- The active chapter template records internal reviews, simulated novice read-throughs, specialist review and checks not run; it no longer requests participant data.
- The three existing pilot briefs remain internal prototype lessons. Legacy PILOT-prefixed filenames are preserved; “pilot” does not mean participant study.
- Protocols v1.0 and v1.1 under verification/learner-testing/ remain unchanged and are clearly labelled historical/superseded.
- Historical decision records and workbooks are preserved; current instructions point to the internal QA process.
- Diagnostics, exercises, hints, answers, full solutions, transfer tasks and progress records remain instructional materials for future readers, not project data-collection instruments.
- Do not claim learner testing, user validation, empirical efficacy, measured gains, retention or transfer effects unless supported by actual evidence.

## Internal review standard

Substantial mathematical content requires suitable derivation/proof checks and answer-key verification. Instructional artefacts require prerequisite, explanation, feedback and progression checks. Factual/contextual material requires source verification. Relevant visuals and publication formats require inspection. Use simulated novice and adversarial reviews as internal editorial exercises, not substitutes for real learner evidence. Obtain specialist human review where the team cannot responsibly verify the material.

Critical and major defects block release until corrected and rechecked. Reports must state the exact checks performed, checks not run, remaining uncertainty and reviewer scope.

## Limitations

This decision does not claim internal review can prove a chapter works for every reader. It means the project will not conduct or require external learner testing. Internally reviewed is not the same as learner-tested or empirically validated.
