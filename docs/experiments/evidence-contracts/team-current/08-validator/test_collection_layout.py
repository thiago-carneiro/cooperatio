"""Regression coverage for source-test versus copied-fixture collection."""

from __future__ import annotations

from pathlib import Path
import subprocess
import sys


VALIDATOR_ROOT = Path(__file__).resolve().parent
FIXTURE_ROOT = VALIDATOR_ROOT / "domain-fixtures" / "valid"
FIXTURE_NODEID_PREFIX = "domain-fixtures/valid/"


def test_recursive_collection_covers_source_tests_without_fixture_duplicates() -> None:
    """Every root source test is collected, including this later-added sentinel."""
    completed = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", ".", "--collect-only", "-q"],
        cwd=VALIDATOR_ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    output = completed.stdout + completed.stderr
    assert completed.returncode == 0, output

    nodeids = [line.strip() for line in completed.stdout.splitlines()
               if "::" in line and line.split("::", maxsplit=1)[0].endswith(".py")]
    collected_files = {nodeid.split("::", maxsplit=1)[0] for nodeid in nodeids}
    source_files = {path.relative_to(VALIDATOR_ROOT).as_posix()
                    for path in VALIDATOR_ROOT.rglob("test_*.py")
                    if FIXTURE_ROOT not in path.parents}

    assert collected_files == source_files
    assert "test_collection_layout.py" in collected_files
    assert all(not nodeid.startswith(FIXTURE_NODEID_PREFIX) for nodeid in nodeids)
