"""Read-only posting checks and isolated supplier identity tests. No ERP or mail services."""
from __future__ import annotations

import json
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from web_v1.backend import invoice_db, invoice_identity as identity

FIRST = "20261201ABCD1234EFGH5678"
SECOND = "20261201ABCD1234EFGH5679"


class PrintedApprovalTests(unittest.TestCase):
    def test_pdf_column_order_and_split_last_digit(self):
        words = [(98, 57, 214, 65, FIRST[:23]), (215, 57, 219, 65, FIRST[-1]),
                 (57, 57, 88, 65, "승인번호:"), (267, 57, 298, 65, "관리번호:"),
                 (301, 57, 417, 65, SECOND)]
        self.assertEqual(identity._numbers_by_label_position(words), {FIRST})

    def test_other_field_other_line_and_incomplete_numbers_are_rejected(self):
        label = (10, 10, 40, 20, "승인번호")
        for candidates in ([(43, 22, 147, 31, FIRST)], [(128, 10, 240, 20, FIRST)],
                           [(45, 10, 70, 20, "관리번호"), (80, 10, 190, 20, FIRST)],
                           [(44, 10, 146, 20, FIRST[:-1])],
                           [(44, 10, 146, 20, FIRST), (147, 10, 150, 20, "7")],
                           [(44, 10, 146, 20, "20260231" + FIRST[8:])]):
            self.assertEqual(identity._numbers_by_label_position([label, *candidates]), set())

    def test_mismatched_numbers_are_not_silently_chosen(self):
        invoice = {"tax_approval_number": FIRST, "data": {"approval_no": SECOND}}
        self.assertEqual(identity.tax_approval_number(invoice), "")
        self.assertEqual(identity.normalize_approval_number("20261201-ABCD1234-EFGH5678"), FIRST)

    def test_kt_statement_and_ordinary_numeric_strings(self):
        self.assertEqual(identity.numbers_from_text("과세 " + FIRST), set())
        statement = "명세서 102-81-42945 전자승인번호 항목 과세 " + FIRST
        self.assertEqual(identity.numbers_from_text(statement), {FIRST})


class PostingTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "test.db"
        cfg = SimpleNamespace(sqlite_db_path=self.path, download_dir=Path(temp.name))
        stub = patch.object(invoice_db, "settings", cfg)
        stub.start()
        self.addCleanup(stub.stop)
        with closing(invoice_db.get_conn()) as db, patch.object(invoice_db, "get_conn", return_value=db):
            invoice_db.init_db()

    def insert(self, invoice_id, approval, status="대기중", kind="regular", error=""):
        payload = {"invoice_type": kind, "tax_approval_number": approval, "total_sum": 1000}
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO invoices(id,subject,pdf_path,status,json_data,last_error) VALUES(?,?,?,?,?,?)",
                       (invoice_id, "test", f"invoice-{invoice_id}.pdf", status, json.dumps(payload), error))

    def test_full_history_prevents_reentry_across_workflows_without_altering_rows(self):
        self.insert(1, FIRST, "처리완료", "purchase")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executemany("INSERT INTO invoices(subject,pdf_path,status,json_data) VALUES(?,?,?,?)",
                           [("test", f"filler-{i}.pdf", "처리완료", '{"invoice_type":"purchase"}') for i in range(205)])
        self.insert(300, FIRST)
        self.insert(301, SECOND)
        before = self.path.read_bytes()
        for auto in (True, False):
            with self.assertRaisesRegex(ValueError, "#300 .*#1"):
                identity.verify_erp_batch(self.path, [300], automatic=auto)
            identity.verify_erp_batch(self.path, [301], automatic=auto)
        self.assertEqual(self.path.read_bytes(), before)

    def test_duplicate_ids_and_inactive_or_postsave_rows_blocked(self):
        for index, status in enumerate(("처리중", "ERP대기", "처리완료"), 1):
            self.insert(index, "", status)
        self.insert(4, FIRST, "오류", error="[ERP_SAVE_CONFIRM_REQUIRED]")
        self.insert(5, SECOND)
        holds = identity.erp_entry_holds(self.path, list(range(1, 7)), automatic=False)
        self.assertEqual(set(holds), {1, 2, 3, 4, 6})
        with self.assertRaisesRegex(ValueError, "두 번"):
            identity.verify_erp_batch(self.path, [5, 5], automatic=False)

    def test_unconfirmed_number_is_not_auto_posted(self):
        self.insert(1, "")
        with self.assertRaisesRegex(ValueError, "승인번호"):
            identity.verify_erp_batch(self.path, [1], automatic=True)

    def test_concurrent_collection_accepts_one_copy_and_retains_other_approval(self):
        def save(i):
            return invoice_db.insert_crawler_invoice("세금계산서", dict(
                invoice_type="regular", pdf_path=f"file-{i}.pdf", tax_approval_number=FIRST if i < 4 else SECOND,
                total_sum=1000))
        with (patch.object(invoice_db, "init_db"), patch.object(invoice_db, "detect_invoice_type", return_value="regular"),
              patch.object(invoice_db, "_repair_regular_fields", side_effect=lambda data, path: data),
              ThreadPoolExecutor(max_workers=4) as pool):
            self.assertEqual(sum(pool.map(save, range(5))), 2)
        with closing(sqlite3.connect(self.path)) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM invoices").fetchone()[0], 2)


if __name__ == "__main__":
    unittest.main()
