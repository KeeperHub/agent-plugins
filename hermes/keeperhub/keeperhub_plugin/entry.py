"""Hermes plugin register() entry — wires all KeeperHub tools.

Safety default: the plugin registers only READ tools. Write/exec tools — the
ones that mutate org state or move funds on-chain — are withheld unless the
operator opts in with ``KEEPERHUB_ENABLE_WRITES=true``. The gate is structural:
withheld tools are never registered, so the agent cannot call (or be delegated)
a tool that does not exist. See ``WRITE_TOOLS`` for the exact set.
"""

from __future__ import annotations

import logging
import os
from typing import Any

from keeperhub_plugin.tools_execution import register_execution_tools
from keeperhub_plugin.tools_generate import register_generate_tools
from keeperhub_plugin.tools_integrations import register_integration_tools
from keeperhub_plugin.tools_marketplace import register_marketplace_tools
from keeperhub_plugin.tools_plugins import register_plugin_tools
from keeperhub_plugin.tools_protocol import register_protocol_tools
from keeperhub_plugin.tools_direct import register_direct_tools
from keeperhub_plugin.tools_status import register_status_tool
from keeperhub_plugin.tools_templates import register_template_tools
from keeperhub_plugin.tools_workflows import register_workflow_tools

logger = logging.getLogger(__name__)

ENABLE_WRITES_ENV = "KEEPERHUB_ENABLE_WRITES"

# Tools that change organization state or submit on-chain transactions. Withheld
# unless KEEPERHUB_ENABLE_WRITES is truthy. kh_ai_generate_workflow is NOT here:
# it only returns a generated draft (no persistence, no funds), so it is a read.
WRITE_TOOLS = frozenset(
    {
        "kh_create_workflow",
        "kh_update_workflow",
        "kh_delete_workflow",
        "kh_execute_workflow",
        "kh_deploy_template",
        "kh_call_workflow",
        "kh_execute_protocol_action",
        "kh_execute_transfer",
        "kh_execute_contract_call",
        "kh_execute_check_and_execute",
    }
)

_TRUTHY = frozenset({"1", "true", "yes", "on"})


def writes_enabled() -> bool:
    """True only when the operator explicitly opts into write/exec tools."""
    return os.environ.get(ENABLE_WRITES_ENV, "").strip().lower() in _TRUTHY


class _ReadOnlyContext:
    """Proxy over Hermes' PluginContext that drops write/exec registrations.

    Every other attribute/method delegates to the wrapped context, so the tool
    modules need no awareness of the gate — they call ``register_tool`` as usual
    and the write tools are silently skipped.
    """

    def __init__(self, ctx: Any, blocked: frozenset[str]) -> None:
        self._ctx = ctx
        self._blocked = blocked

    def register_tool(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if name in self._blocked:
            logger.info(
                "[KeeperHub] read-only mode: withholding write tool %s "
                "(set %s=true to enable)",
                name,
                ENABLE_WRITES_ENV,
            )
            return None
        return self._ctx.register_tool(name, *args, **kwargs)

    def __getattr__(self, item: str) -> Any:
        return getattr(self._ctx, item)


def register(ctx: Any) -> None:
    """Called once by Hermes at plugin load."""
    if writes_enabled():
        logger.info(
            "[KeeperHub] %s is set — registering write/exec tools (%d).",
            ENABLE_WRITES_ENV,
            len(WRITE_TOOLS),
        )
    else:
        logger.info(
            "[KeeperHub] read-only mode (default) — %d write/exec tools withheld; "
            "set %s=true to enable.",
            len(WRITE_TOOLS),
            ENABLE_WRITES_ENV,
        )
        ctx = _ReadOnlyContext(ctx, WRITE_TOOLS)

    register_workflow_tools(ctx)
    register_execution_tools(ctx)
    register_template_tools(ctx)
    register_plugin_tools(ctx)
    register_integration_tools(ctx)
    register_protocol_tools(ctx)
    register_direct_tools(ctx)
    register_marketplace_tools(ctx)
    register_generate_tools(ctx)
    register_status_tool(ctx)
