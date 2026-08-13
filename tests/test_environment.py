"""Smoke tests for the lightweight repository environment."""

import sys


def test_python_minor_version_is_pinned() -> None:
    """Interpretability and evaluation tools share the selected Python baseline."""
    assert sys.version_info[:2] == (3, 12)
