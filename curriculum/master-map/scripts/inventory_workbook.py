#!/usr/bin/env python3
"""Read-only structural inventory for the Mathematics, Understood curriculum workbook.

This tool reports workbook structure and review signals. It does NOT decide whether
curriculum outcomes, prerequisites, pedagogy, or mathematics are correct.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


def inventory(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    wb = load_workbook(path, read_only=False, data_only=False, keep_links=True)
    cached = load_workbook(path, read_only=False, data_only=True, keep_links=True)
    sheets: list[dict[str, Any]] = []

    for ws in wb.worksheets:
        cached_ws = cached[ws.title]
        populated_rows: set[int] = set()
        populated_cells = formula_cells = comment_cells = hyperlink_cells = error_literals = 0
        formulas_without_cached_value = 0
        formula_examples: list[str] = []
        comments: list[str] = []
        errors: list[dict[str, str]] = []

        for row in ws.iter_rows():
            for cell in row:
                value = cell.value
                if value is None:
                    continue
                populated_cells += 1
                populated_rows.add(cell.row)
                if isinstance(value, str) and value.startswith("="):
                    formula_cells += 1
                    if len(formula_examples) < 8:
                        formula_examples.append(cell.coordinate)
                    if cached_ws[cell.coordinate].value is None:
                        formulas_without_cached_value += 1
                if cell.comment is not None:
                    comment_cells += 1
                    if len(comments) < 12:
                        comments.append(cell.coordinate)
                if cell.hyperlink is not None:
                    hyperlink_cells += 1
                if cell.data_type == "e" or (
                    isinstance(value, str) and value in {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}
                ):
                    error_literals += 1
                    if len(errors) < 20:
                        errors.append({"cell": cell.coordinate, "value": str(value)})

        hidden_rows = [str(k) for k, v in ws.row_dimensions.items() if v.hidden]
        hidden_columns = [k for k, v in ws.column_dimensions.items() if v.hidden]
        validations = []
        for dv in ws.data_validations.dataValidation:
            validations.append({
                "type": dv.type,
                "operator": dv.operator,
                "sqref": str(dv.sqref),
                "allow_blank": dv.allow_blank,
                "formula1_present": dv.formula1 is not None,
                "formula2_present": dv.formula2 is not None,
            })

        sheets.append({
            "name": ws.title,
            "state": ws.sheet_state,
            "dimensions": ws.calculate_dimension(),
            "max_row": ws.max_row,
            "max_column": ws.max_column,
            "populated_row_count": len(populated_rows),
            "populated_cell_count": populated_cells,
            "formula_count": formula_cells,
            "formula_cells_sample": formula_examples,
            "formula_cells_without_cached_value": formulas_without_cached_value,
            "comment_count": comment_cells,
            "comment_cells_sample": comments,
            "hyperlink_count": hyperlink_cells,
            "merged_ranges": [str(x) for x in ws.merged_cells.ranges],
            "tables": sorted(ws.tables.keys()),
            "data_validations": validations,
            "hidden_row_indices": hidden_rows,
            "hidden_column_indices": hidden_columns,
            "freeze_panes": str(ws.freeze_panes) if ws.freeze_panes else None,
            "auto_filter_ref": ws.auto_filter.ref,
            "error_literal_count": error_literals,
            "error_cells_sample": errors,
        })

    result = {
        "report_schema": "mathematics-understood-workbook-inventory-v1",
        "source_file": path.name,
        "source_bytes": path.stat().st_size,
        "sha256": digest,
        "workbook_epoch": str(wb.epoch),
        "sheet_names_in_order": wb.sheetnames,
        "defined_name_count": len(wb.defined_names),
        "defined_names": sorted(wb.defined_names.keys()),
        "external_link_count": len(wb._external_links),
        "sheets": sheets,
        "limitations": [
            "Structural inventory only; no curriculum meaning or mathematical correctness is assessed.",
            "Formula cached values may be absent or stale; this script does not calculate formulas.",
            "Cell values are intentionally omitted from the report.",
            "Hidden content is reported but not interpreted.",
            "Merged cells, formulas, validations, comments, and links require contextual manual review.",
        ],
    }
    wb.close()
    cached.close()
    return result


def markdown_report(data: dict[str, Any]) -> str:
    lines = [
        "# Curriculum workbook structural inventory",
        "",
        f"- **File:** `{data['source_file']}`",
        f"- **Size:** {data['source_bytes']} bytes",
        f"- **SHA-256:** `{data['sha256']}`",
        f"- **Sheets:** {len(data['sheets'])}",
        f"- **Defined names:** {data['defined_name_count']}",
        f"- **External links:** {data['external_link_count']}",
        "",
        "> This is a structural inventory, not a curriculum, pedagogical, mathematical, or educator approval audit.",
        "",
        "| Worksheet | State | Dimensions | Populated rows | Populated cells | Formulas | Comments | Validations | Error literals |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for s in data["sheets"]:
        lines.append(
            f"| {s['name']} | {s['state']} | {s['dimensions']} | {s['populated_row_count']} | "
            f"{s['populated_cell_count']} | {s['formula_count']} | {s['comment_count']} | "
            f"{len(s['data_validations'])} | {s['error_literal_count']} |"
        )
    lines += ["", "## Review signals", ""]
    for s in data["sheets"]:
        lines += [f"### {s['name']}", ""]
        for label, key in [
            ("Merged ranges", "merged_ranges"),
            ("Tables", "tables"),
            ("Formula cell sample", "formula_cells_sample"),
            ("Formula cells without cached value", "formula_cells_without_cached_value"),
            ("Comment cell sample", "comment_cells_sample"),
            ("Hidden rows", "hidden_row_indices"),
            ("Hidden columns", "hidden_column_indices"),
            ("Data validations", "data_validations"),
            ("Error cell sample", "error_cells_sample"),
        ]:
            lines.append(f"- **{label}:** `{json.dumps(s[key], ensure_ascii=False)}`")
        lines.append("")
    lines += ["## Limitations", ""]
    lines += [f"- {item}" for item in data["limitations"]]
    lines += ["", "## Interpretation rule", "",
              "Use this report to plan a subsequent cell-level audit. Do not treat counts, empty cached formula values, hidden rows, or error-like strings as defects without inspecting the relevant workbook context.",
              ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, help="Path to the .xlsx workbook")
    parser.add_argument("--json-out", type=Path, help="Optional JSON report path")
    parser.add_argument("--markdown-out", type=Path, help="Optional Markdown report path")
    args = parser.parse_args()

    report = inventory(args.workbook)
    rendered_json = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    rendered_md = markdown_report(report)
    if args.json_out:
        args.json_out.write_text(rendered_json, encoding="utf-8")
    if args.markdown_out:
        args.markdown_out.write_text(rendered_md, encoding="utf-8")
    if not args.json_out and not args.markdown_out:
        print(rendered_md)


if __name__ == "__main__":
    main()
