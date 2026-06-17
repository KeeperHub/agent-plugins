"""Hermes KeeperHub plugin implementation package."""

# Hermes loads this package and looks for register() on it; the actual
# implementation lives in entry.py. Re-export so the loader finds it.
from .entry import register  # noqa: F401
