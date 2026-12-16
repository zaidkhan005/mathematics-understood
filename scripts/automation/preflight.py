#!/usr/bin/env python3
"""Read-only repository preflight for Mathematics, Understood automation."""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
REQUIRED_FILES = (
    "README.md",
    "CONTRIBUTING.md",
    "LICENSE",
    "automation/README.md",
    "automation/queue.json",
)
ALLOWED_TASK_KINDS = {
    "repository_audit",
    "source_review",
    "mathematical_audit",
    "documentation_draft",
    "curriculum_review",
}
REQUIRED_TASK_FIELDS = {
    "id", "kind", "title", "status", "approved", "scope",
    "inputs", "outputs", "verification", "risk",
}


def load_queue() -> dict[str, Any]:
    with (ROOT / "automation/queue.json").open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("queue root must be a JSON object")
    return data


def validate_queue(queue: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if queue.get("schema_version") != 1:
        errors.append("queue schema_version must be 1")
    policy = queue.get("policy")
    if not isinstance(policy, dict):
        errors.append("queue policy must be an object")
        policy = {}
    if policy.get("default_budget_inr") != 0:
        errors.append("default_budget_inr must remain exactly 0")
    for key in ("allow_paid_inference", "allow_external_learner_testing",
                "allow_auto_merge", "allow_auto_release"):
        if policy.get(key) is not False:
            errors.append(f"policy.{key} must remain false")
    if policy.get("max_tasks_per_run") != 1:
        errors.append("max_tasks_per_run must remain 1")

    tasks = queue.get("tasks")
    if not isinstance(tasks, list):
        errors.append("tasks must be an array")
        return errors
    seen: set[str] = set()
    for index, task in enumerate(tasks):
        prefix = f"tasks[{index}]"
        if not isinstance(task, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = REQUIRED_TASK_FIELDS - set(task)
        if missing:
            errors.append(f"{prefix} missing fields: {', '.join(sorted(missing))}")
            continue
        task_id = task.get("id")
        if not isinstance(task_id, str) or not task_id.strip():
            errors.append(f"{prefix}.id must be a non-empty string")
        elif task_id in seen:
            errors.append(f"duplicate task id: {task_id}")
        else:
            seen.add(task_id)
        if task.get("kind") not in ALLOWED_TASK_KINDS:
            errors.append(f"{prefix}.kind is not allowlisted")
        if task.get("status") not in {"queued", "blocked", "done"}:
            errors.append(f"{prefix}.status is invalid")
        if not isinstance(task.get("approved"), bool):
            errors.append(f"{prefix}.approved must be boolean")
        for field in ("scope", "verification", "risk"):
            if not isinstance(task.get(field), str) or not task[field].strip():
                errors.append(f"{prefix}.{field} must be a non-empty string")
        for field in ("inputs", "outputs"):
            if not isinstance(task.get(field), list):
                errors.append(f"{prefix}.{field} must be an array")
    return errors


def governance_warnings() -> list[str]:
    """Flag likely stale wording for review; do not infer policy from a phrase."""
    candidates = (
        ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "governance",
        ROOT / "verification", ROOT / "templates", ROOT / "curriculum",
        ROOT / "manuscripts",
    )
    phrases = (
        "learner testing is a release requirement",
        "learner pilot where feasible",
        "run independent learner tests",
        "learner testing is recorded",
        "participant testing",
    )
    hits: list[str] = []
    for candidate in candidates:
        if not candidate.exists():
            continue
        paths = [candidate] if candidate.is_file() else candidate.rglob("*.md")
        for path in paths:
            try:
                content = path.read_text(encoding="utf-8").lower()
            except (OSError, UnicodeError):
                continue
            for phrase in phrases:
                if phrase in content:
                    hits.append(f"{path.relative_to(ROOT)}: {phrase}")
    if not hits:
        return []
    return [
        "Potentially stale learner-testing language found. Inspect context and the active governing policy before editing.",
        *[f"  - {hit}" for hit in hits[:30]],
        "No external learner testing is authorised or required by this automation.",
    ]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="automation-report.md")
    args = parser.parse_args()

    errors: list[str] = []
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).is_file()]
    errors.extend(f"required repository file missing: {name}" for name in missing)
    queue: dict[str, Any] = {}
    try:
        queue = load_queue()
        errors.extend(validate_queue(queue))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        errors.append(f"cannot read/validate queue: {exc}")

    warnings = governance_warnings()
    task_count = len(queue.get("tasks", [])) if isinstance(queue.get("tasks"), list) else "invalid"
    report = [
        "# Mathematics, Understood — cloud preflight",
        "",
        f"- Run time (UTC): {datetime.now(timezone.utc).replace(microsecond=0).isoformat()}",
        f"- Result: **{'PASS' if not errors else 'FAIL'}**",
        f"- Queue entries: **{task_count}**",
        "- Execution mode: **read-only; no AI inference; no external network calls**",
        "- Budget policy: **₹0; paid inference disabled**",
        "- External learner testing: **prohibited; not run**",
        "- Automatic merge/release: **disabled**",
        "",
        "## Required-file checks",
        *([f"- PASS — {name}" for name in REQUIRED_FILES if (ROOT / name).is_file()]),
        *([f"- FAIL — {name} is missing" for name in missing]),
        "",
        "## Queue validation",
        *([f"- ERROR — {item}" for item in errors if any(
            marker in item for marker in ("queue", "tasks", "policy", "schema", "duplicate")
        )]),
        *(["- PASS — queue policy and structure are valid"] if not any(
            marker in item for marker in ("queue", "tasks", "policy", "schema", "duplicate")
            for item in errors
        ) else []),
        "",
        "## Governance warnings",
        *(warnings or ["- None detected by the narrow phrase scan. This is not a complete policy audit."]),
        "",
        "## Errors",
        *([f"- {item}" for item in errors] or ["- None"]),
        "",
        "> A passing preflight validates only these deterministic repository checks. It does not verify mathematical content, source truth, pedagogical quality, specialist approval or publication readiness.",
        "",
    ]
    rendered = "\n".join(report)
    output_path = ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    print(rendered)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
