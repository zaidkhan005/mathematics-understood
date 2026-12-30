#!/usr/bin/env python3
"""Extract curriculum-map records for a non-destructive v0.1 outcome audit."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from typing import Any
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter, range_boundaries

SHEETS = ["Start Here", "Concept Inventory", "Dependencies", "Stage Map", "Visual Catalogue", "Thinking Progression", "Science Links", "Open Decisions", "Dependency Review", "Audit & Review"]

def scalar(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)

def table_specs(ws: Any) -> list[dict[str, Any]]:
    specs = []
    for name, ref_value in ws.tables.items():
        ref = str(ref_value)
        min_col, min_row, max_col, max_row = range_boundaries(ref)
        headers = []
        for col in range(min_col, max_col + 1):
            value = ws.cell(min_row, col).value
            headers.append(str(value).strip() if value is not None else get_column_letter(col))
        specs.append({"name": name, "ref": ref, "min_col": min_col, "min_row": min_row,
                      "max_col": max_col, "max_row": max_row, "headers": headers})
    return specs

def extract(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(path)
    raw = path.read_bytes()
    wb_formula = load_workbook(path, data_only=False, read_only=False)
    wb_cached = load_workbook(path, data_only=True, read_only=False)
    result = {
        "schema": "mathematics-understood-release-workbook-extract-v2",
        "source_file": path.name, "source_bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(), "sheets": [],
        "scope_note": "Verbatim workbook-derived planning records for internal desk review. Not an approved curriculum, outcome crosswalk, prerequisite judgement, or final TOC.",
    }
    for name in SHEETS:
        if name not in wb_formula.sheetnames:
            raise ValueError(f"Required worksheet missing: {name}")
        ws, cached = wb_formula[name], wb_cached[name]
        specs = table_specs(ws)
        header_row = None if name == "Start Here" else 4
        default_headers = []
        for col in range(1, ws.max_column + 1):
            value = None if name == "Start Here" else ws.cell(header_row, col).value
            default_headers.append(str(value).strip() if value is not None else get_column_letter(col))
        rows = []
        first_data_row = 2 if name == "Start Here" else header_row + 1
        for row_num in range(first_data_row, ws.max_row + 1):
            row_spec = next((item for item in specs if item["min_row"] < row_num <= item["max_row"]), None)
            if specs and row_spec is None:
                continue
            cells, has_value = {}, False
            min_col = row_spec["min_col"] if row_spec else 1
            max_col = row_spec["max_col"] if row_spec else ws.max_column
            for col in range(min_col, max_col + 1):
                cell = ws.cell(row_num, col)
                value = scalar(cell.value)
                if value is not None:
                    has_value = True
                key = row_spec["headers"][col - row_spec["min_col"]] if row_spec else default_headers[col - 1]
                if key in cells:
                    key = f"{key} [{get_column_letter(col)}]"
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    cells[key] = {"formula": cell.value, "cached_value": scalar(cached.cell(row_num, col).value)}
                elif value is not None:
                    cells[key] = value
            if has_value:
                rows.append({"row": row_num, "cells": cells})
        detailed_tables = []
        for spec in specs:
            table_records = []
            for row_num in range(spec["min_row"] + 1, spec["max_row"] + 1):
                cells, has_value = {}, False
                for col in range(spec["min_col"], spec["max_col"] + 1):
                    cell = ws.cell(row_num, col)
                    value = scalar(cell.value)
                    if value is not None:
                        has_value = True
                    key = spec["headers"][col - spec["min_col"]]
                    if isinstance(cell.value, str) and cell.value.startswith("="):
                        cells[key] = {"formula": cell.value, "cached_value": scalar(cached.cell(row_num, col).value)}
                    elif value is not None:
                        cells[key] = value
                if has_value:
                    table_records.append({"row": row_num, "cells": cells})
            detailed_tables.append({"name": spec["name"], "ref": spec["ref"], "header_row": spec["min_row"],
                                    "headers": spec["headers"], "records": table_records})
        comments, formulas = [], []
        for row in ws.iter_rows():
            for cell in row:
                if cell.comment:
                    comments.append({"cell": cell.coordinate, "author": cell.comment.author, "text": cell.comment.text})
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    formulas.append({"cell": cell.coordinate, "formula": cell.value,
                                     "cached_value": scalar(cached[cell.coordinate].value)})
        validations = []
        for dv in ws.data_validations.dataValidation:
            validations.append({"type": dv.type, "operator": dv.operator, "sqref": str(dv.sqref),
                                "formula1": scalar(dv.formula1), "formula2": scalar(dv.formula2)})
        result["sheets"].append({"name": name, "dimensions": ws.calculate_dimension(),
            "header_row": header_row, "headers": default_headers, "records": rows,
            "comments": comments, "formulas": formulas, "validations": validations,
            "tables": {spec["name"]: spec["ref"] for spec in specs}, "table_details": detailed_tables})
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
    lines = ["# v0.1 curriculum workbook record extract", "",
        f"- Source: \`{data['source_file']}\`", f"- Bytes: {data['source_bytes']}",
        f"- SHA-256: \`{data['sha256']}\`",
        "- Extraction: non-empty data rows from the ten named v0.3 worksheets; original row numbers retained.",
        "- Each Excel table includes its own header row and table-specific records, including sheets with multiple tables.",
        "- Formula cells include formula text and cached value where present; comments and validation declarations are included.",
        "", "> This is source extraction for internal review only. It does not validate mathematical or pedagogical correctness.", "",
        "| Worksheet | Data rows | Headers | Comments | Formulas | Validations | Tables |",
        "|---|---:|---:|---:|---:|---:|---:|"]
    for sheet in data["sheets"]:
        lines.append(f"| {sheet['name']} | {len(sheet['records'])} | {len(sheet['headers'])} | {len(sheet['comments'])} | {len(sheet['formulas'])} | {len(sheet['validations'])} | {len(sheet['table_details'])} |")
    lines += ["", "## Table-specific headers", ""]
    for sheet in data["sheets"]:
        for table in sheet["table_details"]:
            lines.append(f"- \`{sheet['name']}\` / \`{table['name']}\` (\`{table['ref']}\`), header row {table['header_row']}: {', '.join(table['headers'])}")
    lines += ["", "## Workbook data", "", "The companion JSON contains worksheet records and separate table-specific records with original row numbers.",
              "It is retained as a short-lived Actions artifact and is not committed to the repository.", ""]
    args.markdown_out.write_text(chr(10).join(lines), encoding="utf-8")

if __name__ == "__main__":
    main()
