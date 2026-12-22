"""Collection behavior at the boundary of the copied-fixture directory."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys


DIRECTORY = Path(__file__).resolve().parent
THIS_NODEID = "domain-fixtures/test_conftest.py::test_valid_fixture_exclusion_keeps_neighbor_collectable"


def test_valid_fixture_exclusion_keeps_neighbor_collectable() -> None:
    """The exact valid/ exclusion does not hide a test beside the conftest."""
    completed = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", ".", "--collect-only", "-q"],
        cwd=DIRECTORY.parent,
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert THIS_NODEID in completed.stdout.splitlines()
