"""The read-only-by-default write gate (keeperhub_plugin.entry)."""

from __future__ import annotations

from typing import Any

import pytest

from keeperhub_plugin.entry import WRITE_TOOLS, register, writes_enabled


class _RecordingCtx:
    """Minimal stand-in for Hermes' PluginContext that records tool names."""

    def __init__(self) -> None:
        self.registered: list[str] = []

    def register_tool(self, name: str, *_args: Any, **_kwargs: Any) -> None:
        self.registered.append(name)


def _register(monkeypatch: pytest.MonkeyPatch, env: dict[str, str]) -> list[str]:
    monkeypatch.delenv("KEEPERHUB_ENABLE_WRITES", raising=False)
    for k, v in env.items():
        monkeypatch.setenv(k, v)
    ctx = _RecordingCtx()
    register(ctx)
    return ctx.registered


def test_read_only_by_default_withholds_writes(monkeypatch: pytest.MonkeyPatch) -> None:
    names = _register(monkeypatch, {})
    assert not writes_enabled()
    # No write/exec tool is registered...
    assert WRITE_TOOLS.isdisjoint(names)
    # ...but read tools are, including the ungated ai-generate (no persistence).
    assert "kh_list_workflows" in names
    assert "kh_status" in names
    assert "kh_ai_generate_workflow" in names


@pytest.mark.parametrize("flag", ["true", "1", "YES", "on"])
def test_enable_writes_registers_all(monkeypatch: pytest.MonkeyPatch, flag: str) -> None:
    names = _register(monkeypatch, {"KEEPERHUB_ENABLE_WRITES": flag})
    assert writes_enabled()
    # Every write tool now present, alongside the reads.
    for tool in WRITE_TOOLS:
        assert tool in names, tool
    assert "kh_execute_transfer" in names
    assert "kh_list_workflows" in names


def test_falsey_values_stay_read_only(monkeypatch: pytest.MonkeyPatch) -> None:
    for flag in ("false", "0", "no", "", "off", "  "):
        names = _register(monkeypatch, {"KEEPERHUB_ENABLE_WRITES": flag})
        assert WRITE_TOOLS.isdisjoint(names), flag
