# Governance Branch Reconciliation — 26 December 2026

**Repository:** `zaidkhan005/mathematics-understood`  
**Status:** Selective reconciliation proposal; not an adopted policy on `main`  
**Scope:** Resolve the overlap between governance PR #4 and four-map PR #9 without merging either branch, losing newer work, or treating historical/testing instructions as current.

## Executive disposition

Use PR #4's governance line as the **canonical working base** for the no-external-learner-testing policy. It is the later-maintained line and contains the 24–25 December learning-evidence note and refreshed resource scan, along with the current Project Bible v1.6, Independent Learning Architecture v1.3, and Internal QA Protocol v1.0.

Selectively carry the governance-reconciled Four-Map Audit v0.2 from PR #9 into that line. Keep the original v0.1 audit and the PR #4 policy addendum as historical records. Do not merge PR #9 wholesale: it is a divergent branch containing unrelated curriculum, world-connection and manuscript work that already has separate review chains.

This PR performs only the four-map governance reconciliation and its indexes. It does not resolve every open PR or approve the curriculum.

## 1. Repository state checked

- Current `main`: `80eeb5ddffc635eb13c1cba8bdd1fb4a50a65ef0`.
- PR #4 head: `97aff7eeff3bab0f33798079f4bea2cfe533783b`; open, unmerged.
- PR #9 head: `1deaa53596993def8f56a83b555e8caa1724b377`; open, unmerged.
- PR #25 scope proposal head: `6723636b4a08961f387c968821c7cb09707230ac`; open, unmerged.
- PR #4 and PR #9 both report mergeable, but their branch comparison is **diverged**: PR #9 is 23 commits ahead and 16 behind PR #4, with merge base `bd61f740456161c8a37ecc454a7da4ae4d161f20`.
- PR #4's base is `423de094e7169f7111277fc9fab2aa383d70f6a3`. Current `main` is one commit ahead of that base. The only file in that main-side commit is `verification/manuscript-reviews/V01-C02_PYTHAGOREAN_SOURCE_AUDIT_2026-12-16.md`. This reconciliation branch is intentionally based on PR #4's head and does not silently rewrite or absorb that independent main commit. PR #4 still needs a final base reconciliation before any merge.

## 2. Governance document comparison

| Artifact | PR #4 line | PR #9 line | Disposition |
|---|---|---|---|
| Project Bible v1.6 | Present; blob `e4f6190c615242495960393e776e72bdbd119063` | Same blob SHA | Retain one canonical copy; no content conflict found |
| Independent Learning Architecture v1.3 | Present; blob `ba38cc378b7ac560e31a1c2c17a7afa8020a7cc7` | Same blob SHA | Retain one canonical copy |
| Internal QA Protocol v1.0 | Present and indexed | Present on governance line | Retain PR #4's current protocol and resource-evidence additions |
| Four-map Audit v0.1 | Present | Preserved as historical baseline | Keep unchanged; do not treat its old learner-testing actions as current |
| Four-map Audit v0.2 | Missing from PR #4 | Present; explicitly aligned to Bible v1.6, Architecture v1.3 and QA v1.0 | Import selectively; make v0.2 current |
| Four-map policy addendum v0.1 | Present | Its policy correction is incorporated into v0.2 | Keep as historical transition record; explain v0.2 supersedes it for current instructions |
| Decision log | PR #4 contains the 6 December no-external-testing decision and 21 December Architecture v1.3 alignment, but lacked a top-of-file supersession notice | PR #9 contains a 15 December notice clarifying that older learner-testing actions are historical | Retain PR #4's later log and selectively add an explicit current-policy notice at the top; preserve all dated entries |
| Root README | PR #4 points to Bible v1.6, Architecture v1.3 and QA v1.0; states no external learner testing | PR #9's version also contains governance corrections but is older | Retain PR #4's newer README; update only the audit link |

## 3. Why PR #9 should not be merged wholesale

PR #9's branch comparison includes the following additional material:

- Four-map Audit v0.2 and a source-level builder validation review.
- Builder changes that harden ID/edge validation and restrict cycle detection to core prerequisite edges.
- World-connection desk-review batches and their indexes.
- A complete ratios manuscript draft and manuscript landing-page changes.

These are not all governance duplicates. Preserve them in their own review chains rather than discarding or copying them indiscriminately:

1. The builder hardening is separately proposed in PR #5. Its source review and script changes must be reviewed together; this PR does not claim to import or validate those code changes.
2. World-connection work belongs to PRs #6, #7, #17 and #18. Keep their branch dependencies intact.
3. The ratios manuscript has later focused review work in PR #19. Use that later manuscript chain for release evaluation, not the older copy embedded in PR #9.
4. PR #9's four-map audit v0.2 and its explicit 15 December decision-log supersession notice are the specific governance corrections needed here, so both are transplanted without merging the rest of PR #9.

No existing branch is deleted, force-pushed, merged, or closed by this change.

## 4. Active policy and historical records

The active policy for this proposed governance line is:

- No external learner recruitment, testing, interviews, surveys, observations, participant data collection or external usability studies.
- No external learner testing as a release gate.
- Reader-facing diagnostics, practice, hints, answer keys, solutions, mastery checks and transfer tasks are instructional content, not research instruments.
- Internal mathematical, proof, answer-key, source, editorial, simulated-read-through, accessibility and technical checks remain required as appropriate.
- Specialist human review is distinct from external learner testing and remains appropriate where competence or risk requires it.
- Resource/community scans and published learning-science research are discovery/evidence inputs; they are not project learner studies and do not prove this project's effectiveness.

Historical v0.1 audit and October decision-log entries are preserved for provenance. Their former learner-testing follow-ups are superseded by the current policy notice and governance documents. They must not be silently deleted, but neither should they be presented as active requirements.

## 5. Curriculum workbook boundary

The v0.3 workbook remains the working curriculum input, not the final table of contents. The existing structural report's figures—104 concept clusters, 273 dependency edges, 47 preliminary classifications and 226 unreviewed edges—are inherited reported figures, not recalculated in this reconciliation.

Audit v0.2 remains a desk-level reconciliation. It does not claim cell-by-cell extraction of the workbook, educator approval of dependencies, or completion of all four maps. The builder source review in PR #5 is not a substitute for workbook-level or pedagogical validation.

## 6. Release-scope alignment

PR #25 proposes a bounded v0.1 candidate containing V01-C01 Ratios, Rates and Measurement and V01-C02 Pythagoras, with projectile modelling deferred. That is a separate scope proposal and remains conditional on the release gates. This reconciliation neither approves the modules nor freezes the workbook into a publication sequence.

## 7. Checks performed for this reconciliation

- Retrieved current `main` SHA and root README.
- Retrieved Project Bible v1.5 and Architecture v1.1 from `main`.
- Retrieved the v0.3 structural audit report, v0.1 four-map audit, map README, workbook directory inventory and decision log.
- Retrieved PR #4's Bible v1.6, Architecture v1.3, QA Protocol v1.0, root README, map README, policy addendum and decision log.
- Retrieved PR #9's Four-Map Audit v0.2, structural validator review, map README, governance consistency review and ratios manuscript.
- Compared PR #4 and PR #9 heads and compared PR #4's base with current `main`.
- Confirmed Bible v1.6 and Architecture v1.3 have identical blob SHAs on PR #4 and PR #9.
- Re-fetched the selectively imported audit and the two index files after the proposed edits.

## 8. Not performed

- No merge, rebase, cherry-pick, force-push, branch deletion or PR closure.
- No workbook binary extraction, cell-level audit, recalculation or workbook rebuild.
- No execution or regression test of the builder script.
- No new mathematical or answer-key audit of the manuscripts.
- No specialist approval, external learner testing, participant study or empirical efficacy evaluation.
- No TeX/rendering, PDF/EPUB, accessibility, link-checker, full build or offline-package test.
- No final release approval.

## 9. Review requested

Please review the selective disposition: PR #4 as the current governance base, Four-Map Audit v0.2 from PR #9 as the current audit, and PR #5 / #6–#8 / #17–#19 as separate review lines for their respective code, world-connection and manuscript work. The proposed no-external-learner-testing policy becomes authoritative only when the governing PR chain is reviewed and adopted on `main`.
