import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import PropertyMock, patch

import fitz

from web_v1.backend import expense_excel_export as export


class ExpensePrinterTests(unittest.TestCase):
    ports = {"TSC TTP-247": "Ne03:", "Microsoft Print to PDF": "Ne05:"}

    def test_selects_print_to_pdf_in_excel_using_local_port_aliases(self):
        for current, expected in [
            ("TSC TTP-247 on Ne03:", "Microsoft Print to PDF on Ne05:"),
            ("Ne03:에 있는 TSC TTP-247", "Ne05:에 있는 Microsoft Print to PDF"),
        ]:
            with self.subTest(current=current), patch.object(
                export, "_excel_printer_ports", return_value=self.ports
            ):
                app = SimpleNamespace(ActivePrinter=current)
                self.assertEqual(export.select_excel_pdf_printer(app), expected)
                self.assertEqual(app.ActivePrinter, expected)

    def test_existing_pdf_printer_needs_no_switch(self):
        name = "Microsoft Print to PDF on Ne17:"
        prop = PropertyMock(return_value=name)
        app = type("Excel", (), {"ActivePrinter": prop})()
        with patch.object(export, "_excel_printer_ports", return_value={export.PDF_PRINTER: "Ne17:"}):
            self.assertEqual(export.select_excel_pdf_printer(app), name)
        self.assertTrue(all(not call.args for call in prop.call_args_list))

    def test_absent_pdf_printer_does_not_use_label_driver(self):
        app = SimpleNamespace(ActivePrinter="TSC TTP-247 on Ne03:")
        with patch.object(export, "_excel_printer_ports", return_value={"TSC TTP-247": "Ne03:"}):
            with self.assertRaisesRegex(RuntimeError, "Microsoft Print to PDF"):
                export.select_excel_pdf_printer(app)
        self.assertEqual(app.ActivePrinter, "TSC TTP-247 on Ne03:")

    def test_ignored_com_write_is_detected(self):
        prop = PropertyMock(return_value="TSC TTP-247 on Ne03:")
        app = type("Excel", (), {"ActivePrinter": prop})()
        with patch.object(export, "_excel_printer_ports", return_value=self.ports):
            with self.assertRaisesRegex(RuntimeError, "선택하지 못했습니다"):
                export.select_excel_pdf_printer(app)


class ExpenseLayoutTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.pdf = Path(folder.name) / "report.pdf"

    def draw(self, box, width=595.28, height=841.89, count=1):
        with fitz.open() as doc:
            for _ in range(count):
                page = doc.new_page(width=width, height=height)
                if box:
                    page.draw_rect(fitz.Rect(box))
            doc.save(self.pdf)

    def test_known_good_form_sizes(self):
        for box in [(38, 60, 563, 394), (13, 34, 585, 382)]:
            with self.subTest(box=box):
                self.draw(box)
                export.validate_expense_layout(self.pdf)

    def test_label_on_a4_rejected_even_after_normalization(self):
        # #334 was exported on 50.5 x 28 mm stock, then placed on portrait A4.
        self.draw((33, 30, 113, 79), width=143.29, height=79.448)
        self.assertTrue(export.normalize_pdf_to_portrait_a4(self.pdf))
        with self.assertRaisesRegex(RuntimeError, "크기 또는 위치"):
            export.validate_expense_layout(self.pdf)

    def test_small_or_misplaced_form_on_a4(self):
        for box in [(137, 379, 470, 586), (125, 50, 465, 400),
                    (13, 340, 585, 700), (13, 34, 585, 190)]:
            with self.subTest(box=box):
                self.draw(box)
                with self.assertRaisesRegex(RuntimeError, "크기 또는 위치"):
                    export.validate_expense_layout(self.pdf)

    def test_blank_landscape_and_multiple_pages_are_rejected(self):
        for width, height, count in [(595, 842, 1), (842, 595, 1), (595, 842, 2)]:
            with self.subTest(width=width, count=count):
                self.draw(None, width, height, count)
                with self.assertRaises(RuntimeError):
                    export.validate_expense_layout(self.pdf)


if __name__ == "__main__":
    unittest.main()
