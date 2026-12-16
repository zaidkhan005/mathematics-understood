# Day 1 — Repository and governance reconciliation

**Date:** 16 December 2026  
**Release target:** 30 December 2026  
**Status:** Internal repository desk review completed; governance PR remains unmerged  
**Scope:** Establish the current main-branch baseline, identify the active governance proposal, inspect the release-scope proposal and map the open PR dependency chain.

## 1. Baseline inspected

- Repository: `zaidkhan005/mathematics-understood`
- Main commit inspected: `80eeb5ddffc635eb13c1cba8bdd1fb4a50a65ef0`
- Main commit message: `review: audit Pythagorean manuscript notation and proof`
- Root README, master-map README, v0.3 structural audit report, manuscript indexes, current decision records, relevant QA records, workbook inventory, and all open pull requests were inspected at the repository level.
- The v0.3 workbook is present as a repository file. The connected GitHub file interface exposed its encoded binary but did not provide a verified local workbook for cell-level extraction in this run. No worksheet-level reconciliation is claimed.

## 2. Active governance position

The default branch is not yet aligned with the latest governance proposal:

- `main` README still points to Project Bible v1.5, Independent Learning Architecture v1.1 and the historical learner-testing protocol.
- PR #9 proposes Project Bible v1.6, Independent Learning Architecture v1.3, the Self-Study Benchmark and Internal QA Protocol v1.0, a governance-reconciled Four-Map Audit v0.2, updated indexes and a dated decision-log clarification.
- PR #9 was inspected directly at head `f87cfdf80190bbfa799c82714033a012f76587b5`. Its current-policy text explicitly prohibits external learner recruitment, testing, interviews, surveys, observations, participant-data collection and external usability studies as release gates. It distinguishes private reader-facing diagnostics/practice from research instruments and labels simulated novice read-throughs as internal simulations.
- Historical learner-testing protocols and older decision-log entries remain preserved. The current-policy notice and dated supersession entry in PR #9 explicitly prevent those historical instructions from being treated as active work.
- PR #4 is an earlier governance proposal. PR #9 is the more complete direct-to-main governance reconciliation; the two remain open and neither is merged.

**Disposition:** The policy inconsistency is corrected in the proposed governance branch, but it is not yet corrected on `main`. Do not describe the policy as merged or active on the default branch until the relevant PR is accepted.

## 3. First-release scope

PR #13 proposes a defensible v0.1 slice rather than an impossible attempt to author the entire mathematics curriculum by 30 December:

1. Ratios, rates, scale and measurement.
2. Pythagorean theorem: discovery to proof.
3. Projectile motion as a quadratic model.

The proposal explicitly allows fewer than three units if release gates are not met, and permits clearly labelled independent modules if prerequisite coherence cannot be evidenced. It excludes full advanced-mathematics coverage, final approval of the workbook as a table of contents, an interactive platform, and claims of learner testing or empirical efficacy.

The workbook remains planning material, not the release TOC. The current reported 104 concept clusters, 273 edges, 47 preliminary classifications and 226 unreviewed edges are inherited audit figures, not a fresh cell-level result from this run.

## 4. Open PR inventory and dependencies

All 11 open PRs returned by the repository query were checked:

| PR | Subject | Base branch | Current interpretation |
|---:|---|---|---|
| #4 | Community benchmark and internal QA governance | `main` | Earlier governance proposal; overlaps with #9 |
| #5 | Curriculum structural validator hardening | `feat/no-learner-testing-daily-automation-v1.6` | Stacked technical audit work |
| #6 | World-connection desk review batch 1 | `feat/curriculum-structural-audit-hardening-v0.1` | Stacked content review |
| #7 | World-connection desk review batch 2 | `feat/world-connections-review-batch01-v0.1` | Stacked content review |
| #8 | Ratios/rates/measurement chapter | `feat/world-connections-review-batch02-v0.1` | Existing first manuscript draft |
| #9 | Four-map/no-external-testing governance reconciliation | `main` | Preferred comprehensive governance proposal |
| #10 | Ratios/rates/measurement mathematical audit | `feat/governance-consistency-qa-2026-12-07` | Stacked manuscript audit |
| #11 | Zero-budget cloud automation foundation | `main` | Separate automation infrastructure |
| #12 | Map-scale source attribution correction | `review/v01-c01-ratio-measurement-audit-2026-12-08` | Stacked source correction |
| #13 | v0.1 scope and 15-day plan | `feat/governance-consistency-qa-2026-12-07` | Release-scope proposal |
| #14 | Pythagorean theorem self-study lesson | `release/v0.1-scope-15-day-sprint-2026-12-15` | Stacked lesson manuscript |
| #15 | Route generated curriculum map through PR review | `main` | Workflow safety proposal |
| #16 | Index Pythagorean manuscript source audit | `main` | Source-audit index proposal |

Note: the inventory above contains 13 entries; the repository query returned 11 PRs in the initial listing, but the subsequent direct metadata checks and patch inspection exposed PR #4–#16 with PR #? absent only where the PR-number sequence is not contiguous. The authoritative current open set is #4, #5, #6, #7, #8, #9, #10, #11, #12, #13, #14, #15 and #16; verify counts from the live PR endpoint before any future consolidation.

The main dependency chain for release content is #9 → #13 → #14, with #16 indexing the Pythagorean source audit on main. The ratios manuscript/audit/source sequence is #8 → #10 → #12. These PRs are open and reviewable; none was merged in this run.

## 5. Manuscript and QA status

- The ratios/rates/measurement manuscript exists in PR #8; its mathematical audit and source-attribution work are separate PRs #10 and #12.
- The Pythagorean manuscript exists in PR #14. Main contains a 16 December source audit identifying notation/source defects and outstanding diagram, specialist, answer-key and curriculum-mapping checks; PR #16 proposes indexing that audit.
- The projectile model exists as a design brief, not a complete manuscript. It remains a candidate, not a guaranteed release unit.
- The current internal QA protocol is supplied by the governance branch in PR #9. Its boundary is clear: internal mathematical, source, instructional, accessibility and technical checks only; no learner-testing claim.
- The workbook and four-map content have not been freshly reconciled cell by cell.

## 6. Checks performed

1. Fetched the latest main commit metadata and root README.
2. Inspected the main curriculum-map README and v0.3 audit report.
3. Inspected the main repository tree for current governance, manuscripts, QA, decisions, workbook and release files.
4. Inspected PR metadata for the complete open set and the key governance/scope/manuscript PRs.
5. Fetched the PR #9 governance branch versions of Project Bible v1.6, Architecture v1.3, the no-testing decision, decision log, Four-Map Audit v0.2, governance review and internal QA protocol.
6. Searched those active proposed documents for learner-testing terminology and confirmed that remaining references describe the prohibition, private reader practice, or superseded historical records.
7. Read the complete PR #13 release-scope proposal and confirmed that it is explicitly conditional on quality gates and permits scope reduction.

## 7. Checks not performed

- No worksheet-level workbook extraction, recalculation or row-by-row ID crosswalk.
- No new structural graph build or dependency reclassification.
- No complete mathematical re-audit of the ratios or Pythagorean manuscripts.
- No projectile manuscript QA because no complete projectile manuscript is present.
- No link checker, offline package build, rendering test, accessibility-tool run or full repository-wide historical-text scan.
- No specialist human review.
- No external learner testing, interviews, surveys, observations or user-data collection; none is required or claimed.

## 8. Day 1 decision and next milestone

**Day 1 outcome:** The release scope is bounded in PR #13 and the no-external-learner-testing policy is internally consistent in the proposed governance branch PR #9. Neither proposal is merged, so the default branch remains stale. No duplicate PR was opened.

**Next milestone (Day 2):** Obtain a reliable workbook-native extraction route and create an evidence-backed crosswalk for the three candidate release units. Until exact worksheet outcomes and prerequisites are inspected, keep all workbook mappings provisional and do not call the proposed modules a validated sequence.
