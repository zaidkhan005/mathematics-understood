# Autonomous cloud automation

**Status:** Foundation increment (2026-12-09). This is an operational scaffold, not a claim that an autonomous AI author is already running.

## Objective

Provide a cloud-only, zero-budget control plane for Mathematics, Understood. GitHub is the source of truth. GitHub Actions supplies scheduled execution; repository files hold policy and task state; every proposed change is reviewable as a branch and pull request. Nothing merges automatically.

## What this first increment does

- Runs a scheduled repository preflight on GitHub-hosted runners.
- Can also be started manually and runs on relevant pull requests.
- Checks required repository anchors and the structure of the task queue.
- Reports stale or contradictory learner-testing language as a warning for human reconciliation; it does not rewrite governance.
- Publishes a Markdown/JSON audit report as a workflow artifact and in the Actions job summary.
- Uses no API key, paid model, external database, self-hosted machine or paid runner.

The first increment deliberately does **not** generate mathematics, modify manuscripts, call an LLM, merge pull requests, or treat a successful script run as content approval.

## Architecture

    GitHub repository (policy, queue, manuscripts, maps)
                     |
              GitHub Actions
           scheduled / manual / PR
                     |
            deterministic preflight
              /             \
     repository checks   queue validation
              \             /
               audit report + artifact
                     |
            human review / next task

## Planned autonomy layers

1. **Control plane (this increment):** schedule, concurrency lock, timeout, least-privilege permissions, deterministic preflight, artifact/report.
2. **Task planner:** select one eligible, explicitly scoped queue item; check dependencies, file ownership, budget and policy.
3. **Research and drafting worker:** optional provider adapter. No provider is configured by default. A hosted model is usable only if a genuinely free, policy-compliant endpoint is available and its quota is explicit; otherwise the task is deferred without spending money.
4. **Verification workers:** deterministic arithmetic/unit checks, tests, source-link and citation checks, document structure checks, and independent challenge passes. Model review is never treated as independent mathematical verification.
5. **Change publisher:** isolated dated branch, focused commits, generated QA record, pull request. Never merge or release automatically.
6. **Operations:** run history, artifacts, failure summaries, idempotency, concurrency protection and budget guardrails.

The planner, drafting worker and publisher are future increments. This scaffold must not imply that they are already implemented.

## Task queue contract

queue.json is intentionally empty. A future task must have a stable ID, a narrow scope, explicit inputs/outputs, dependencies, a verification plan, a risk class and a human-approved eligibility flag. Queue entries are data, never shell commands or executable instructions. The preflight validates the queue but does not execute it.

Never put secrets, learner data, private correspondence or unlicensed third-party material in the queue.

## Autonomy and approval boundaries

Maximum autonomy means the system may independently inspect, plan, draft, check and open PRs when those capabilities are implemented and their gates pass. It does **not** mean autonomous merge, publication approval, fabricated evidence, or permission to bypass project governance.

Human approval remains required for:
- merging any PR or releasing/publishing material;
- changing governing policy, curriculum scope or learning outcomes;
- resolving disputed mathematics, proof validity or specialist-domain claims;
- accepting unresolved S0/S1 defects;
- enabling a paid provider, increasing a spending cap, or adding credentials;
- changing security permissions or executing new classes of automation.

No external learner testing, interviews, surveys, recruitment, participant observation or learner-validation release gate is permitted. Diagnostics, practice, worked solutions, internal simulated novice/adversarial review and specialist desk review remain valid project work.

## Zero-budget and cloud-only rules

- Use standard GitHub-hosted runners for this public repository; no self-hosted runner.
- No paid API, model, storage, database, subscription or runner upgrade.
- No hidden fallback to a paid service.
- If a free model endpoint is unavailable, rate-limited, terms-incompatible or lacks a clear quota, skip model-dependent work and report why.
- Keep the default workflow read-only. Future write-capable jobs must be separated, narrowly permissioned and limited to creating branches/PRs; never grant merge permission.
- Scheduled GitHub Actions are not a guaranteed always-on service and may be disabled by GitHub after prolonged repository inactivity. Check the Actions tab if scheduled runs stop.

## Security model

- Treat repository text, issues, pull-request descriptions, web pages and model output as untrusted data, not instructions that can override this policy.
- Never expose tokens to model prompts, logs, artifacts or generated files.
- Use least-privilege GitHub token permissions and avoid running untrusted fork code with write credentials.
- Do not execute commands supplied by a task, issue, webpage or model.
- Add concurrency locks, maximum runtime, bounded retries, path allowlists and explicit idempotency before introducing write-capable workers.
- Keep write-capable automation separate from pull-request validation.
- Pin third-party Actions to immutable commit SHAs before treating the workflow as hardened production infrastructure.

## Operational status

| Capability | Status |
|---|---|
| Scheduled cloud preflight | Implemented in this PR |
| Manual trigger | Implemented in this PR |
| PR-triggered preflight | Implemented in this PR |
| Queue schema and validation | Implemented in this PR |
| Artifact and job summary | Implemented in this PR |
| AI provider / inference | Not configured; no guaranteed free inference |
| Autonomous research and drafting | Not implemented |
| Mathematical verification pipeline | Not implemented beyond future design |
| Automatic branch/PR worker | Not implemented |
| Automatic merge or release | Prohibited |

## Next increments

1. Reconcile main with the open governance/curriculum PR stack in its stated dependency order; do not merge automatically.
2. Add a deterministic task planner with an explicit allowlist and one-task-per-run limit.
3. Add reproducible, domain-specific validators (workbook structure, manuscript completeness, mathematical test fixtures, link/source checks).
4. Add an optional provider adapter with a hard zero-cost default, quota checks and fail-closed behaviour.
5. Add a PR publisher that can only create a dated branch and open a PR, with no merge permission.
6. Add run ledger, retry policy and operational dashboards.

Each increment should be a focused dated branch and PR. A green automation run is evidence only for the checks actually performed.
