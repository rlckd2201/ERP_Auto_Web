from __future__ import annotations

import json
import sys
import time
from pathlib import Path


CELLS = {
    "date": "D5",
    "dept": "D6",
    "author": "G6",
    "title": "D7",
    "basis": "D8",
    "amount": "D9",
    "settlement_amount": "I9",
    "payee": "N9",
    "body": "C11",
    "footer": "B19",
}

EXTRA_CELLS: dict[str, tuple[str, ...]] = {}

# Excel constants are kept local so the helper does not depend on generated
# win32com constants. The cash-withdrawal form is printed on portrait A4.
XL_PORTRAIT = 1
XL_PAPER_A4 = 9
EXPENSE_PRINT_AREA = "$A$1:$R$20"
A4_WIDTH_POINTS = 595.2756
A4_HEIGHT_POINTS = 841.8898
RETRYABLE_COM_ERRORS = {0x80010001, 0x8001010A}
PDF_PRINTER = "Microsoft Print to PDF"


def retry_excel(operation, *args, **kwargs):
    deadline = time.monotonic() + 4
    while True:
        try:
            return operation(*args, **kwargs)
        except Exception as exc:
            hresult = getattr(exc, "hresult", None)
            if (not isinstance(hresult, int) or hresult & 0xFFFFFFFF not in RETRYABLE_COM_ERRORS
                    or time.monotonic() >= deadline):
                raise
            time.sleep(0.25)


def _record_excel_process(app, owner_path: Path, existing_pids: set[int]) -> None:
    import psutil
    import win32process

    hwnd = retry_excel(lambda: app.Hwnd)
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    process = psutil.Process(pid)
    if pid in existing_pids or process.name().casefold() != "excel.exe":
        raise RuntimeError("Excel automation did not start an isolated process")
    owner_path.write_text(
        json.dumps({"pid": pid, "created": process.create_time()}), encoding="ascii"
    )


def _excel_printer_ports() -> dict[str, str]:
    """Excel uses the current user's NeXX: aliases, not spooler port names."""
    import winreg

    ports = {}
    with winreg.OpenKey(
        winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows NT\CurrentVersion\Devices"
    ) as key:
        for index in range(winreg.QueryInfoKey(key)[1]):
            name, value, _ = winreg.EnumValue(key, index)
            if isinstance(value, str) and "," in value:
                port = value.split(",")[1].strip()
                if port:
                    ports[name] = port
    return ports


def _excel_pdf_printer_name(active: str, ports: dict[str, str]) -> str:
    target_port = ports.get(PDF_PRINTER)
    if not target_port:
        raise RuntimeError(f"결의서 A4 변환용 {PDF_PRINTER} 프린터를 확인할 수 없습니다.")
    # Keep the localized connector and port ordering used by this copy of Excel.
    for name, port in ports.items():
        if active.startswith(name) and active.endswith(port):
            return PDF_PRINTER + active[len(name):-len(port)] + target_port
        if active.startswith(port) and active.endswith(name):
            return target_port + active[len(port):-len(name)] + PDF_PRINTER
    return f"{PDF_PRINTER} on {target_port}"


def select_excel_pdf_printer(app: object) -> str:
    """Use only this job's isolated Excel instance. Never set the Windows default."""
    active = retry_excel(lambda: app.ActivePrinter)
    target = _excel_pdf_printer_name(active, _excel_printer_ports())
    if active != target:
        retry_excel(setattr, app, "ActivePrinter", target)
    if retry_excel(lambda: app.ActivePrinter) != target:
        raise RuntimeError("결의서 전용 Excel에서 A4 PDF 프린터를 선택하지 못했습니다.")
    return target


def configure_page_setup(page_setup: object) -> list[str]:
    warnings: list[str] = []
    page_setup.PrintArea = EXPENSE_PRINT_AREA
    page_setup.Orientation = XL_PORTRAIT

    current_paper_size = None
    try:
        current_paper_size = int(page_setup.PaperSize)
    except Exception:
        pass
    if current_paper_size != XL_PAPER_A4:
        try:
            page_setup.PaperSize = XL_PAPER_A4
        except Exception as exc:
            warnings.append(
                "Excel could not apply A4 through the active printer driver; "
                f"the template paper size will be used and the PDF will be normalized to A4: {exc}"
            )

    page_setup.Zoom = False
    page_setup.FitToPagesWide = 1
    page_setup.FitToPagesTall = 1
    page_setup.CenterHorizontally = True
    page_setup.CenterVertically = False
    return warnings


def normalize_pdf_to_portrait_a4(output_pdf: Path) -> bool:
    import fitz

    source = fitz.open(str(output_pdf))
    try:
        if source.page_count != 1:
            raise RuntimeError(f"expense report must contain one page, got {source.page_count}")
        rect = source.load_page(0).rect
        already_a4 = (
            float(rect.height) > float(rect.width)
            and abs(float(rect.width) - A4_WIDTH_POINTS) <= 3.0
            and abs(float(rect.height) - A4_HEIGHT_POINTS) <= 3.0
        )
        if already_a4:
            return False

        normalized_path = output_pdf.with_name(f"{output_pdf.stem}.__a4{output_pdf.suffix or '.pdf'}")
        normalized_path.unlink(missing_ok=True)
        normalized = fitz.open()
        try:
            page = normalized.new_page(width=A4_WIDTH_POINTS, height=A4_HEIGHT_POINTS)
            page.show_pdf_page(page.rect, source, 0, keep_proportion=True)
            normalized.save(str(normalized_path), garbage=4, deflate=True)
        finally:
            normalized.close()
    finally:
        source.close()

    normalized_path.replace(output_pdf)
    return True


def validate_expense_layout(output_pdf: Path) -> None:
    """Reject a label-sized form even if its outer PDF page is portrait A4."""
    import fitz
    from PIL import Image

    with fitz.open(str(output_pdf)) as doc:
        if doc.page_count != 1:
            raise RuntimeError("결의서가 한 페이지로 생성되지 않았습니다.")
        page = doc[0]
        if (abs(page.rect.width - A4_WIDTH_POINTS) > 3
                or abs(page.rect.height - A4_HEIGHT_POINTS) > 3):
            raise RuntimeError("결의서의 용지가 A4 세로 규격이 아닙니다.")
        pix = page.get_pixmap(colorspace=fitz.csGRAY, alpha=False)
        ink = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        bounds = ink.point(lambda gray: 255 if gray < 160 else 0).getbbox()
    if not bounds:
        raise RuntimeError("결의서 PDF가 비어 있습니다.")
    left, top, right, bottom = bounds
    # The fixed A1:R20 form spans 88–96% of A4 near the top. A label export
    # fitted to A4 spans only 56% and starts halfway down the page.
    if (right - left < pix.width * 0.80 or bottom - top < pix.height * 0.30
            or top > pix.height * 0.15):
        raise RuntimeError(f"결의서 양식의 크기 또는 위치가 비정상입니다. 인쇄 영역 {bounds}")


def main() -> int:
    if len(sys.argv) != 4:
        print("usage: expense_excel_export.py <work_xlsx> <output_pdf> <payload_json>", file=sys.stderr)
        return 2
    work_xlsx = Path(sys.argv[1])
    output_pdf = Path(sys.argv[2])
    payload_path = Path(sys.argv[3])
    payload = json.loads(payload_path.read_text(encoding="utf-8"))

    app = None
    workbook = None
    pythoncom = None
    step = "Excel start"
    try:
        import pythoncom as _pythoncom
        import win32com.client as win32
        import psutil

        pythoncom = _pythoncom
        pythoncom.CoInitialize()
        existing_pids = set(psutil.pids())
        app = win32.DispatchEx("Excel.Application")
        step = "identify Excel process"
        _record_excel_process(app, payload_path.with_suffix(".excel.json"), existing_pids)
        step = "configure Excel"
        retry_excel(setattr, app, "Visible", False)
        retry_excel(setattr, app, "DisplayAlerts", False)
        try:
            app.EnableEvents = False
        except Exception:
            pass
        try:
            app.AskToUpdateLinks = False
        except Exception:
            pass
        try:
            app.AutomationSecurity = 3
        except Exception:
            pass
        step = "open workbook"
        workbook = retry_excel(
            lambda *args, **kwargs: app.Workbooks.Open(*args, **kwargs),
            str(work_xlsx),
            UpdateLinks=0,
            ReadOnly=False,
            IgnoreReadOnlyRecommended=True,
            AddToMru=False,
        )
        step = "select worksheet"
        try:
            sheet = retry_excel(lambda: workbook.Worksheets("출력용"))
        except Exception:
            sheet = retry_excel(lambda: workbook.Worksheets(1))
        step = "fill worksheet"
        for key, cell in CELLS.items():
            retry_excel(lambda: setattr(sheet.Range(cell), "Value", payload.get(key, "")))
        for key, cells in EXTRA_CELLS.items():
            value = payload.get(key, "")
            if value:
                for cell in cells:
                    try:
                        sheet.Range(cell).Value = value
                    except Exception:
                        pass
        retry_excel(lambda: setattr(sheet.Range(CELLS["body"]), "WrapText", True))
        step = "select Excel A4 printer"
        printer = select_excel_pdf_printer(app)
        step = "set print area"
        page_setup = retry_excel(lambda: sheet.PageSetup)
        for warning in retry_excel(configure_page_setup, page_setup):
            print(f"warning: {warning}", file=sys.stderr)
        step = "export PDF"
        if retry_excel(lambda: app.ActivePrinter) != printer:
            raise RuntimeError("결의서 생성 중 Excel 프린터가 변경되었습니다.")
        if output_pdf.exists():
            output_pdf.unlink()
        retry_excel(lambda: sheet.ExportAsFixedFormat(0, str(output_pdf)))
        if not output_pdf.exists() or output_pdf.stat().st_size <= 0:
            raise RuntimeError(f"PDF export produced no file: {output_pdf}")
        step = "validate PDF"
        normalize_pdf_to_portrait_a4(output_pdf)
        validate_expense_layout(output_pdf)
        try:
            workbook.Saved = True
        except Exception:
            pass
        return 0
    except Exception as exc:
        print(f"{step}: {exc}", file=sys.stderr)
        return 1
    finally:
        try:
            if workbook is not None:
                retry_excel(lambda: workbook.Close(SaveChanges=False))
        except Exception as exc:
            print(f"close workbook: {exc}", file=sys.stderr)
        try:
            if app is not None and payload_path.with_suffix(".excel.json").is_file():
                retry_excel(lambda: app.Quit())
        except Exception as exc:
            print(f"quit Excel: {exc}", file=sys.stderr)
        try:
            if pythoncom is not None:
                pythoncom.CoUninitialize()
        except Exception:
            pass


if __name__ == "__main__":
    raise SystemExit(main())
