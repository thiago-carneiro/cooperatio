"""Behavioral tests for the calibration-candidate production preflight."""

from __future__ import annotations

import json
from pathlib import Path

import production_preflight


def test_blocked_authorization_cannot_create_preflight(tmp_path: Path) -> None:
    """The plan's red case: a production NO-GO never writes candidate state."""
    auth = tmp_path / "auth.json"
    auth.write_text(json.dumps({"A4_allowed": False}))
    output = tmp_path / "preflight.json"
    code = production_preflight.main([
        "--authorization", str(auth), "--output", str(output),
    ])
    assert code == 2
    assert not output.exists()


def test_invented_eleventh_eligible_target_is_rejected() -> None:
    """The candidate scope derives from ten real baseline identities only."""
    inventory = {"projects": [
        {"library_id": f"lib{index}", "eligibility": "eligible"}
        for index in range(11)
    ]}
    try:
        production_preflight.eligible_projects(inventory)
    except production_preflight.PreflightError as exc:
        assert "unexpected baseline eligible set" in str(exc)
    else:
        raise AssertionError("an invented eligible target was accepted")


def test_missing_early_package_blocks_dependency_analysis(tmp_path: Path) -> None:
    """A map alone is never a completed map+guide+catalog+handoff package."""
    (tmp_path / "bibliotecas").mkdir()
    (tmp_path / "bibliotecas" / "tupi.map.json").write_text("{}")
    problems = production_preflight.early_package_problems(tmp_path, ["tupi"])
    assert any("missing early package" in problem for problem in problems)
    assert any("tupi.md" in problem for problem in problems)


def test_all_three_early_roles_are_required_before_done(tmp_path: Path) -> None:
    """All four real files plus done status allow the next role to start."""
    for relative in (
        "bibliotecas/tupi.map.json",
        "bibliotecas/tupi.md",
        "evidencias/catalogs/tupi.mapper-evidence-catalog.json",
        "handoffs/tupi.completion.json",
    ):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({"status": "done"}) if path.suffix == ".json" else "guide")
    assert production_preflight.early_package_problems(tmp_path, ["tupi"]) == []


def test_checkout_delta_classes_separate_source_instrument_and_untracked() -> None:
    """Working provenance never folds instrumentation into source changes."""
    groups = production_preflight.classify_status([
        " M Fontes/tupi_io.c",
        " M docs/arquitetura/mapeamento/v2/evaluation/run_production.py",
        "?? build/output.o",
    ])
    assert groups["source_changed"] == [" M Fontes/tupi_io.c"]
    assert len(groups["instrument_changed"]) == 1
    assert groups["untracked"] == ["?? build/output.o"]


def test_stale_authorization_input_hash_is_blocking(tmp_path: Path) -> None:
    """Candidate metadata cannot silently survive a changed bound input."""
    evidence = tmp_path / "verdict.json"
    evidence.write_text("{}")
    authorization = {"inputs": {"verdict": {
        "path": str(evidence), "sha256": "0" * 64,
    }}}
    problems = production_preflight.verify_authorization_inputs(authorization)
    assert problems == ["authorization input missing or stale: verdict"]
