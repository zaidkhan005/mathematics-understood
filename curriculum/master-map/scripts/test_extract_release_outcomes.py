"""Regression tests for multi-table worksheet extraction."""
from __future__ import annotations
import tempfile
import unittest
from pathlib import Path
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from extract_release_outcomes import SHEETS, extract

class MultiTableExtractionTests(unittest.TestCase):
    def test_each_table_uses_its_own_header_and_source_rows(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "synthetic.xlsx"
            wb = Workbook()
            wb.active.title = SHEETS[0]
            for name in SHEETS[1:]:
                wb.create_sheet(name)
            ws = wb["Audit & Review"]
            for row in [["Title"], ["Subtitle"], ["Notes"],
                        ["Review ID", "Concept", "Status"],
                        ["R-01", "FND-001", "Open"], ["R-02", "FND-002", "Reviewed"]]:
                ws.append(row)
            first = Table(displayName="ReviewTable", ref="A4:C6")
            first.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
            ws.add_table(first)
            for row in [["Second title"], ["Second subtitle"], ["Second notes"],
                        ["Issue ID", "Finding", "Severity", "Owner"],
                        ["I-01", "Distinct header mapping", "Major", "QA"],
                        ["I-02", "Preserve source row", "Minor", "Editor"]]:
                ws.append(row)
            second = Table(displayName="IssueTable", ref="A10:D12")
            second.tableStyleInfo = TableStyleInfo(name="TableStyleMedium4", showRowStripes=True)
            ws.add_table(second)
            wb.save(path)
            wb.close()
            data = extract(path)
        sheet = next(item for item in data["sheets"] if item["name"] == "Audit & Review")
        self.assertEqual(sheet["tables"], {"ReviewTable": "A4:C6", "IssueTable": "A10:D12"})
        self.assertEqual([(t["name"], t["headers"]) for t in sheet["table_details"]],
                         [("ReviewTable", ["Review ID", "Concept", "Status"]),
                          ("IssueTable", ["Issue ID", "Finding", "Severity", "Owner"])])
        self.assertEqual([(r["row"], r["cells"]) for r in sheet["records"]],
                         [(5, {"Review ID": "R-01", "Concept": "FND-001", "Status": "Open"}),
                          (6, {"Review ID": "R-02", "Concept": "FND-002", "Status": "Reviewed"}),
                          (11, {"Issue ID": "I-01", "Finding": "Distinct header mapping", "Severity": "Major", "Owner": "QA"}),
                          (12, {"Issue ID": "I-02", "Finding": "Preserve source row", "Severity": "Minor", "Owner": "Editor"})])
        self.assertEqual([len(t["records"]) for t in sheet["table_details"]], [2, 2])

if __name__ == "__main__":
    unittest.main()
