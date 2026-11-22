from __future__ import annotations

import tempfile
import unittest
import json
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import Mock, patch

from web_v1.backend import output_set
from web_v1.backend.expense_excel_export import (
    A4_HEIGHT_POINTS,
    A4_WIDTH_POINTS,
    EXPENSE_PRINT_AREA,
    XL_PAPER_A4,
    configure_page_setup,
    normalize_pdf_to_portrait_a4,
    retry_excel,
)
from web_v1.backend.zoom_retry import zoom_expense_retry_wait_seconds


class _FailingPaperSizePageSetup:
    def __init__(self) -> None:
        self._paper_size = 1

    @property
    def PaperSize(self) -> int:
        return self._paper_size

    @PaperSize.setter
    def PaperSize(self, value: int) -> None:
        raise RuntimeError("printer driver rejected PaperSize")


class ZoomExpenseResilienceTests(unittest.TestCase):
    def test_excel_call_refusal_is_retried(self) -> None:
        refused = RuntimeError("Excel call refused")
        refused.hresult = -2147418111
        operation = Mock(side_effect=[refused, "ok"])
        with patch("web_v1.backend.expense_excel_export.time.sleep") as sleep:
            self.assertEqual(retry_excel(operation), "ok")
        self.assertEqual(operation.call_count, 2)
        sleep.assert_called_once()

    def test_export_failure_keeps_previous_pdf_and_retry_uses_new_workbook(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            template = root / "form.xlsx"
            template.write_bytes(b"template")
            output = root / "report.pdf"
            output.write_bytes(b"existing PDF")
            workbooks = []

            def export(workbook, pdf, payload):
                self.assertEqual(workbook.read_bytes(), b"template")
                workbooks.append(workbook)
                pdf.write_bytes(b"partial" if len(workbooks) == 1 else b"finished")
                if len(workbooks) == 1:
                    raise RuntimeError("Excel interrupted")

            with patch.object(output_set, "_expense_report_path", return_value=output), \
                 patch.object(output_set, "_template_candidates", return_value=[template]), \
                 patch.object(output_set, "_expense_payload", return_value={}), \
                 patch.object(output_set, "_export_expense_report_with_excel", side_effect=export):
                with self.assertRaisesRegex(RuntimeError, "Excel interrupted"):
                    output_set.generate_expense_report_pdf({"id": 1}, force=True)
                self.assertEqual(output.read_bytes(), b"existing PDF")
                output_set.generate_expense_report_pdf({"id": 1}, force=True)
            self.assertEqual(output.read_bytes(), b"finished")
            self.assertNotEqual(workbooks[0], workbooks[1])
            self.assertFalse(any(path.exists() for path in workbooks))

    def test_cleanup_terminates_only_the_recorded_excel_identity(self) -> None:
        import psutil

        with tempfile.TemporaryDirectory() as directory:
            owner = Path(directory) / "owner.json"
            owner.write_text(json.dumps({"pid": 123, "created": 500}), encoding="ascii")
            excel = Mock(pid=123)
            excel.name.return_value = "EXCEL.EXE"
            excel.create_time.return_value = 501
            with patch("psutil.Process", return_value=excel) as process:
                output_set._cleanup_expense_excel(owner)
                excel.kill.assert_not_called()
                excel.create_time.return_value = 500
                excel.wait.side_effect = [psutil.TimeoutExpired(1), 0]
                with self.assertLogs(output_set.log, level="WARNING"):
                    output_set._cleanup_expense_excel(owner)
                excel.kill.assert_called_once()
                self.assertEqual([call.args for call in process.call_args_list], [(123,), (123,)])

    def test_zoom_export_failure_generates_a_complete_web_pdf(self) -> None:
        import fitz

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            template = root / "form.xlsx"
            template.write_bytes(b"template")
            output = root / "report.pdf"
            payload = {"date": "2026-11-23", "dept": "전산2파트", "author": "자동처리",
                       "title": "Zoom 청구서", "amount": "307,690원", "payee": "Zoom",
                       "body": "Zoom 이용료 307,690원", "footer": "㈜대승"}
            with patch.object(output_set, "_expense_report_path", return_value=output), \
                 patch.object(output_set, "_template_candidates", return_value=[template]), \
                 patch.object(output_set, "_expense_payload", return_value=payload), \
                 patch.object(output_set, "_export_expense_report_with_excel",
                              side_effect=RuntimeError("Excel call refused")), \
                 self.assertLogs(output_set.log, level="WARNING"):
                output_set.generate_expense_report_pdf({"id": 1, "zoom_billing": True})
            with fitz.open(output) as report:
                self.assertEqual(report.page_count, 1)
                self.assertTrue(report[0].rect.height > report[0].rect.width)
                text = report[0].get_text()
                self.assertIn("Zoom", text)
                self.assertIn("307,690", text)
                self.assertIn("자동처리", text)

    def test_page_setup_continues_when_printer_rejects_a4(self) -> None:
        page_setup = _FailingPaperSizePageSetup()

        warnings = configure_page_setup(page_setup)

        self.assertEqual(page_setup.PrintArea, EXPENSE_PRINT_AREA)
        self.assertEqual(page_setup.Orientation, 1)
        self.assertFalse(page_setup.Zoom)
        self.assertEqual(page_setup.FitToPagesWide, 1)
        self.assertEqual(page_setup.FitToPagesTall, 1)
        self.assertTrue(warnings)
        self.assertIn("normalized to A4", warnings[0])

    def test_page_setup_keeps_existing_a4_without_setting_it_again(self) -> None:
        page_setup = _FailingPaperSizePageSetup()
        page_setup._paper_size = XL_PAPER_A4

        warnings = configure_page_setup(page_setup)

        self.assertEqual(warnings, [])
        self.assertEqual(page_setup.PaperSize, XL_PAPER_A4)

    def test_non_a4_pdf_is_normalized_to_one_portrait_a4_page(self) -> None:
        import fitz

        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "expense.pdf"
            document = fitz.open()
            page = document.new_page(width=612, height=792)
            page.insert_text((72, 72), "Zoom expense report")
            document.save(str(path))
            document.close()

            changed = normalize_pdf_to_portrait_a4(path)

            self.assertTrue(changed)
            with fitz.open(str(path)) as normalized:
                self.assertEqual(normalized.page_count, 1)
                rect = normalized.load_page(0).rect
                self.assertAlmostEqual(rect.width, A4_WIDTH_POINTS, delta=1.0)
                self.assertAlmostEqual(rect.height, A4_HEIGHT_POINTS, delta=1.0)

    def test_recent_zoom_failure_is_rate_limited(self) -> None:
        wait_seconds = zoom_expense_retry_wait_seconds(
            {"zoom_expense_report_last_error_at": datetime.now().isoformat(timespec="seconds")},
            600,
        )
        self.assertGreaterEqual(wait_seconds, 59)

    def test_stale_zoom_failure_can_retry(self) -> None:
        wait_seconds = zoom_expense_retry_wait_seconds(
            {
                "zoom_expense_report_last_error_at": (
                    datetime.now() - timedelta(days=1)
                ).isoformat(timespec="seconds")
            },
            600,
        )
        self.assertEqual(wait_seconds, 0)


if __name__ == "__main__":
    unittest.main()
