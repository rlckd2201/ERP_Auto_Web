"""Stable tax-document identity; filenames and repeated amounts are not identities."""
from __future__ import annotations

import json
import re
import sqlite3
import unicodedata
from contextlib import closing
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Any

_NUMBER = re.compile(r"[12][0-9]{7}[0-9A-Z]{16}")
_LABELLED_NUMBER = re.compile(
    r"승\s*인\s*번\s*호\s*[:：]?\s*"
    r"([12][0-9]{7}\s*-?\s*[0-9A-Z]{8}\s*-?\s*[0-9A-Z]{8})"
    r"(?![0-9A-Z])", re.IGNORECASE,
)
_KT_TAX_NUMBER = re.compile(
    r"(?<!\S)(?:과세|면세)\s*"
    r"([12][0-9]{7}\s*-?\s*[0-9A-Z]{8}\s*-?\s*[0-9A-Z]{8})"
    r"(?![0-9A-Z])", re.IGNORECASE,
)
_NUMBER_FIELDS = {
    "taxapprovalnumber", "taxapprovalno", "approvalnumber", "approvalno",
    "ntsapprovalnumber", "ntsapprovalno", "issueid", "승인번호", "국세청승인번호",
    "전자승인번호",
}


def normalize_approval_number(value: Any) -> str:
    text = unicodedata.normalize("NFKC", str(value or "")).upper()
    text = re.sub(r"[\s-]+", "", text)
    if not _NUMBER.fullmatch(text):
        return ""
    try:
        datetime.strptime(text[:8], "%Y%m%d")
    except ValueError:
        return ""
    return text


def numbers_from_text(text: str) -> set[str]:
    normalized = unicodedata.normalize("NFKC", text or "")
    matches = list(_LABELLED_NUMBER.finditer(normalized))
    # KT's statement table extracts all column labels before their values.
    # The electronic approval value is separately labelled 과세/면세, often
    # hundreds of characters after 전자승인번호. Require KT statement markers
    # so arbitrary unlabelled IDs or amounts cannot become tax identities.
    if (re.search(r"전자\s*승인\s*번호", normalized)
            and "명세서" in normalized
            and re.search(r"(?<!\d)102\s*-?\s*81\s*-?\s*42945(?!\d)", normalized)):
        matches.extend(_KT_TAX_NUMBER.finditer(normalized))
    return {number for match in matches
            if (number := normalize_approval_number(match.group(1)))}


def _metadata_numbers(value: Any, depth: int = 0) -> set[str]:
    if not isinstance(value, dict) or depth > 6:
        return set()
    found = set()
    for key, item in value.items():
        field = re.sub(r"[\s_:-]+", "", str(key)).lower()
        if field in _NUMBER_FIELDS:
            number = normalize_approval_number(item)
            if number:
                found.add(number)
        if key in {"data", "raw"}:
            found.update(_metadata_numbers(item, depth + 1))
    return found


def _numbers_by_label_position(words: list[tuple]) -> set[str]:
    """Read the first value to the right of 승인번호 when PDF text order is scrambled."""
    found: set[str] = set()
    for _, y0, x1, y1, label, *_ in words:
        if label.rstrip(":：") not in {"승인번호", "전자승인번호"}:
            continue
        height = y1 - y0
        candidates = sorted((
            word for word in words
            if word[0] >= x1 - 1
            and abs((word[1] + word[3]) - (y0 + y1)) <= height
            and word[4].strip(":：")
        ), key=lambda word: word[0])
        if not candidates or candidates[0][0] - x1 > 8 * height:
            continue
        # Some SmartBill PDFs split the last character into its own word.
        value, end = candidates[0][4], candidates[0][2]
        for word in candidates[1:]:
            if word[0] - end > height / 2 or not re.fullmatch(r"[0-9A-Za-z-]+", word[4]):
                break
            value += word[4]
            end = word[2]
        number = normalize_approval_number(value)
        if number:
            found.add(number)
    return found


@lru_cache(maxsize=2048)
def _pdf_numbers(path: str, modified_ns: int, size: int) -> frozenset[str]:
    import fitz
    with fitz.open(path) as document:
        if len(document) > 10:
            return frozenset()
        numbers = set()
        for page in document:
            numbers.update(numbers_from_text(page.get_text()))
            numbers.update(_numbers_by_label_position(page.get_text("words")))
        return frozenset(numbers)


def tax_approval_number(invoice: dict[str, Any]) -> str:
    numbers = _metadata_numbers(invoice)
    raw = invoice.get("raw") if isinstance(invoice.get("raw"), dict) else {}
    data = invoice.get("data") if isinstance(invoice.get("data"), dict) else {}
    source = invoice.get("pdf_path") or raw.get("pdf_path") or data.get("pdf_path")
    if source:
        try:
            path = Path(str(source))
            stat = path.stat()
            if path.suffix.lower() == ".pdf" and 0 < stat.st_size <= 20 * 1024 * 1024:
                numbers.update(_pdf_numbers(str(path.resolve()), stat.st_mtime_ns, stat.st_size))
        except Exception:
            # A transient read exception is not cached. Previously verified
            # structured numbers remain usable when the original PDF is offline.
            pass
    return next(iter(numbers)) if len(numbers) == 1 else ""


def is_csbill_invoice(invoice: dict[str, Any]) -> bool:
    for value in (invoice, invoice.get("raw"), invoice.get("data")):
        if isinstance(value, dict):
            if str(value.get("portal") or "").strip().lower() == "csbill":
                return True
    return False


def is_kt_invoice(invoice: dict[str, Any]) -> bool:
    return any(isinstance(value, dict)
               and str(value.get("portal") or "").strip().lower() == "kt"
               for value in (invoice, invoice.get("raw"), invoice.get("data")))


def _stored_invoice(row) -> dict[str, Any]:
    try:
        raw = json.loads(row["json_data"] or "{}")
    except (TypeError, ValueError):
        raw = {}
    return {"id": row["id"], "pdf_path": row["pdf_path"],
            "raw": raw if isinstance(raw, dict) else {}}


def warm_stored_identities(conn) -> None:
    # Do expensive legacy-PDF reads before BEGIN IMMEDIATE acquires a write lock.
    rows = conn.execute("SELECT id, pdf_path, json_data FROM invoices").fetchall()
    for row in rows:
        tax_approval_number(_stored_invoice(row))


def find_tax_duplicate(conn, number: str) -> int | None:
    if not number:
        return None
    for row in conn.execute("SELECT id, pdf_path, json_data FROM invoices ORDER BY id"):
        if tax_approval_number(_stored_invoice(row)) == number:
            return int(row["id"])
    return None


def erp_entry_holds(db_path: Path, invoice_ids: list[int], *, automatic: bool) -> dict[int, str]:
    """Check both types and all ages before a new posting. Never enqueue older rows."""
    requested = set(invoice_ids)
    if not requested:
        return {}
    if len(requested) != len(invoice_ids):
        raise ValueError("같은 계산서가 두 번 선택되어 ERP 입력을 보류했습니다.")
    with closing(sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro", uri=True, timeout=5)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, status, processed_at, last_error, pdf_path, json_data FROM invoices ORDER BY id"
        ).fetchall()
    # Do not keep an SQLite lock while checking the original documents.
    holds: dict[int, str] = {}
    numbers: dict[int, str] = {}
    owners: dict[str, list[int]] = {}
    for row in rows:
        invoice_id = row["id"]
        invoice = _stored_invoice(row)
        if not invoice["raw"]:
            raise ValueError(f"#{invoice_id} 계산서 정보를 읽지 못해 중복 여부를 확인할 수 없습니다.")
        number = tax_approval_number(invoice)
        if number:
            owners.setdefault(number, []).append(invoice_id)
        if invoice_id not in requested:
            continue
        numbers[invoice_id] = number
        if row["status"] not in {"대기중", "오류"} or row["processed_at"]:
            holds[invoice_id] = "이미 처리 중이거나 처리 완료된 계산서입니다. 기존 전표를 확인하세요."
        elif "[ERP_SAVE_CONFIRM_REQUIRED]" in str(row["last_error"] or ""):
            holds[invoice_id] = "ERP 저장 여부를 K-System에서 먼저 확인하세요."
        elif automatic and not number:
            holds[invoice_id] = "승인번호를 하나로 확인할 수 없어 자동 기표를 보류했습니다."
    for invoice_id in requested - numbers.keys():
        holds[invoice_id] = "계산서를 찾을 수 없습니다."
    for invoice_id, number in numbers.items():
        others = [str(i) for i in owners.get(number, ()) if i != invoice_id]
        if others:
            holds[invoice_id] = "동일 승인번호 계산서 #" + ", #".join(others) + "의 기존 전표를 확인하세요."
    return holds


def verify_erp_batch(db_path: Path, invoice_ids: list[int], *, automatic: bool) -> None:
    holds = erp_entry_holds(db_path, invoice_ids, automatic=automatic)
    if holds:
        details = " / ".join(f"#{key} {value}" for key, value in sorted(holds.items()))
        raise ValueError(f"ERP 입력 보류 · {details}")
