"""Test the deployed manager's login boundary without starting K-System."""
import ast
import re
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest


SOURCE = Path(__file__).resolve().parents[1] / "manager_server" / "전표 자동화 프로그램(담당자용)_v6.2.py"
BOT = next(x for x in ast.parse(SOURCE.read_text(encoding="utf-8-sig")).body
           if isinstance(x, ast.ClassDef) and x.name == "ERPLoginBot")
GUARD = next(x for x in BOT.body if isinstance(x, ast.FunctionDef) and x.name == "_wait_for_erp_main")


def element(title, kind="Pane", *, auto_id="", enabled=True, children=()):
    return SimpleNamespace(
        window_text=lambda: title,
        element_info=SimpleNamespace(control_type=kind, automation_id=auto_id),
        is_enabled=lambda: enabled, is_visible=lambda: True,
        descendants=lambda: children, invoke=Mock(),
    )


def wait(*windows):
    clock = SimpleNamespace(now=0)
    clock.monotonic = lambda: clock.now
    clock.sleep = lambda delay: setattr(clock, "now", clock.now + delay)
    scope = {"time": clock, "ERP_POLL_WAIT": 0.25, "re": re}
    exec(compile(ast.Module(body=[GUARD], type_ignores=[]), str(SOURCE), "exec"), scope)
    pending = list(windows)

    def top_window():
        value = pending.pop(0) if len(pending) > 1 else pending[0]
        if isinstance(value, Exception):
            raise value
        return SimpleNamespace(wrapper_object=lambda: value)

    bot = SimpleNamespace(app=SimpleNamespace(top_window=top_window), corp_code="DS", logger=Mock())
    return scope["_wait_for_erp_main"](bot, timeout=1).wrapper_object()


def test_expired_notice_before_navigation():
    ok = element("확인", "Button")
    password = element("private-value", "Edit")
    password.window_text = Mock(side_effect=AssertionError("must never read login fields"))
    notice = element("비밀번호 유효기간이 120일을 초과하여 로그인 할 수 없습니다. 비밀번호를 변경하세요.")
    with pytest.raises(RuntimeError, match="ERP_PASSWORD_EXPIRED") as e:
        wait(element("Message", children=(password, notice, ok)), element("대승", auto_id="mainwindow"))
    assert "private-value" not in str(e.value)
    password.window_text.assert_not_called()
    ok.invoke.assert_not_called()


def test_login_failure_does_not_echo_notice():
    with pytest.raises(RuntimeError, match="ERP_LOGIN_REJECTED") as e:
        wait(element("Message", children=[element("private-value 비밀번호가 일치하지 않습니다.", "Text")]))
    assert "private-value" not in str(e.value)


@pytest.mark.parametrize("title,auto_id,enabled", [
    ("대승 K-System 로그인", "FrmLogin", True),
    ("대승", "mainwindow", False),
    ("Message", "", True),
    ("K-System", "splash", True),
])
def test_unverified_top_window_blocks_navigation(title, auto_id, enabled):
    no = element("아니오", "Button")
    with pytest.raises(RuntimeError, match="ERP_MAIN_NOT_READY"):
        wait(element(title, auto_id=auto_id, enabled=enabled, children=[no]))
    no.invoke.assert_not_called()


def test_optional_notice_uses_own_button_once():
    no = element("아니요(&N)", "Button")
    popup = element("Message", children=(element("비밀번호를 변경하시겠습니까?"), no))
    main = element("(주)일강", auto_id="mainwindow")
    assert wait(popup, popup, main) is main
    no.invoke.assert_called_once_with()


def test_splash_and_transient_window_changes_are_allowed():
    main = element("대승정밀", auto_id="mainwindow")
    assert wait(element("Splash"), RuntimeError("stale window"), main) is main


def test_run_never_falls_back_to_an_unverified_window():
    run = next(x for x in BOT.body if isinstance(x, ast.FunctionDef) and x.name == "run")
    assignments = [ast.unparse(node.value) for node in ast.walk(run)
                   if isinstance(node, ast.Assign) and "main_win" in [ast.unparse(t) for t in node.targets]]
    assert assignments == ["self._wait_for_erp_main()"]
