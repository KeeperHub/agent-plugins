"""Resolve the KeeperHub API key from the environment.

KeeperHub uses a single canonical env var: ``KH_API_KEY`` — an *organization*
API key (prefix ``kh_``) from Settings → API Keys → Organisation. (The ``wfb_``
user/webhook keys are a different type and do not work with MCP/REST.)
"""

from __future__ import annotations

import os

API_KEY_ENV = "KH_API_KEY"

# Kept as a tuple for callers (e.g. kh_status) that enumerate supported vars.
SUPPORTED_ENV_VARS: tuple[str, ...] = (API_KEY_ENV,)


def resolve_api_key() -> str | None:
    """Return the configured ``KH_API_KEY``, or ``None`` if unset/blank."""
    return os.environ.get(API_KEY_ENV, "").strip() or None


def is_likely_valid_api_key(api_key: str) -> bool:
    """KeeperHub organization keys are prefixed ``kh_``."""
    return api_key.startswith("kh_")
