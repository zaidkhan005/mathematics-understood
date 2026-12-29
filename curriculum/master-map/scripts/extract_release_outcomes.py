#!/usr/bin/env python3
"""Extract curriculum-map records for a non-destructive v0.1 outcome audit.

The output is a temporary review artifact, not a new curriculum map or TOC.
It preserves worksheet row numbers and column headers so every claim can be
traced to the source workbook. It does not classify prerequisites or approve
any outcome.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

SHEETS = [
    "Start Here", "Concept Inventory", "Dependencies", "Stage Map",
    "Visual Catalogue", "Thinking Progression", "Science Links",
    "Open Decisions", "Dependency Review", "Audit & Review",
]


def scalar(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def extract(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    raw = path.read_bytes()
    wb_formula = load_workbook(path, data_only=False, read_only=False)
    wb_cached = load_workbook(path, data_only=True, read_only=False)
    result: dict[str, Any] = {
        "schema": "mathematics-understood-release-workbook-extract-v1",
        "source_file": path.name,
        "source_bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "sheets": [],
        "scope_note": (
            "Verbatim workbook-derived planning records for internal desk review. "
            "Not an approved curriculum, outcome crosswalk, prerequisite judgement, or final TOC."
        ),
    }

    for name in SHEETS:
        if name not in wb_formula.sheetnames:
            raise ValueError(f"Required worksheet missing: {name}")
        ws = wb_formula[name]
        cached = wb_cached[name]
        header_row = None if name == "Start Here" else 4
        header_source_row = header_row or 1
        headers = []
        for col in range(1, ws.max_column + 1):
            value = None if name == "Start Here" else ws.cell(header_source_row, col).value
            headers.append(str(value).strip() if value is not None else get_column_letter(col))
        rows = []
        first_data_row = 2 if name == "Start Here" else (header_row + 1)
        for row_num in range(first_data_row, ws.max_row + 1):
            cells = {}
            has_value = False
            for col in range(1, ws.max_column + 1):
                cell = ws.cell(row_num, col)
                value = scalar(cell.value)
                if value is not None:
                    has_value = True
                key = headers[col - 1]
                if key in cells:
                    key = f"{key} [{get_column_letter(col)}]"
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    cells[key] = {
                        "formula": cell.value,
                        "cached_value": scalar(cached.cell(row_num, col).value),
                    }
                elif value is not None:
                    cells[key] = value
            if has_value:
                rows.append({"row": row_num, "cells": cells})

        comments = []
        formulas = []
        for row in ws.iter_rows():
            for cell in row:
                if cell.comment:
                    comments.append({
                        "cell": cell.coordinate,
                        "author": cell.comment.author,
                        "text": cell.comment.text,
                    })
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    formulas.append({
                        "cell": cell.coordinate,
                        "formula": cell.value,
                        "cached_value": scalar(cached[cell.coordinate].value),
                    })
        validations = []
        for dv in ws.data_validations.dataValidation:
            validations.append({
                "type": dv.type, "operator": dv.operator,
                "sqref": str(dv.sqref), "formula1": scalar(dv.formula1),
                "formula2": scalar(dv.formula2),
            })
        result["sheets"].append({
            "name": name,
            "dimensions": ws.calculate_dimension(),
            "header_row": header_row,
            "headers": headers,
            "records": rows,
            "comments": comments,
            "formulas": formulas,
            "validations": validations,
            "tables": {k: str(v) for k, v in ws.tables.items()},
        })

    wb_formula.close()
    wb_cached.close()
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("--json-out", type=Path, required=True)
    parser.add_argument("--markdown-out", type=Path, required=True)
    args = parser.parse_args()
    data = extract(args.workbook)
    args.json_out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    lines = [
        "# v0.1 curriculum workbook record extract", "",
        f"- Source: `{data['source_file']}`",
        f"- Bytes: {data['source_bytes']}",
        f"- SHA-256: `{data['sha256']}`",
        "- Extraction: all non-empty data rows from the ten named v0.3 worksheets; original row numbers retained.",
        "- Formula cells include formula text and cached value where present; comments and validation declarations are included.",
        "", "> This is source extraction for internal review only. It does not validate mathematical or pedagogical correctness.", "",
        "| Worksheet | Data rows | Headers | Comments | Formulas | Validations |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for sheet in data["sheets"]:
        lines.append(
            f"| {sheet['name']} | {len(sheet['records'])} | {len(sheet['headers'])} | "
            f"{len(sheet['comments'])} | {len(sheet['formulas'])} | {len(sheet['validations'])} |"
        )
    lines += ["", "## Workbook data", "",
              "The companion JSON contains the extracted records with source worksheet row numbers and header labels.",
              "It is retained as a short-lived Actions artifact and is not committed to the repository.", ""]
    args.markdown_out.write_text(chr(10).join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
