from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

import production_authorization as authorization
import run_arm


def passing_verdict() -> dict:
    flags = {f"P{index}": {"old_defect_observed": 5, "new_defect_caught": 5}
             for index in range(1, 9)}
    summary = {"scheduled_run_count": 20, "divergent_cases": [], "prediction_flags": flags}
    return {"status": "pass", "A4_allowed": True, "failures": [],
            "manual_disagreements": [], "prediction_flags": flags,
            "objective_summary": summary}


def blocked_verdict() -> dict:
    verdict = passing_verdict()
    verdict.update({"status": "blocked", "A4_allowed": False,
                    "failures": [{"code": "coverage-regression"}]})
    return verdict


def passing_manifest() -> dict:
    return {
        "status": "pass", "version_label": "v2",
        "second_run": {"exit_code": 2, "unchanged": True},
        "common_instruments": [{"path": path, "byte_identical": True}
                               for path in authorization.COMMON_INSTRUMENTS],
        "protected_roots": [{"path": "baseline", "unchanged": True}],
    }


def write_json(path: Path, payload: dict) -> Path:
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def write_suite_log(path: Path, status: str = "pass") -> Path:
    return write_json(path, {"exit_code": 0 if status == "pass" else 2,
                             "status": status, "tests_passed": 309})


def write_owner_ledger(path: Path, covers: list[str]) -> Path:
    record = {"name": "calibration-production-for-p8", "status": "decided",
              "blocks": ["candidate-production-for-p8-calibration"],
              "version": "0.7.2", "summary": "calibration only", "covers": covers}
    path.write_text(json.dumps(record, separators=(",", ":")) + "\n", encoding="utf-8")
    return path


def test_authorize_production_accepts_only_complete_objective_success(tmp_path: Path) -> None:
    verdict = write_json(tmp_path / "verdict.json", passing_verdict())
    suite = write_suite_log(tmp_path / "suite.json")
    manifest = write_json(tmp_path / "manifest.json", passing_manifest())
    result = authorization.authorize_production(verdict, suite, manifest)
    assert result["A4_allowed"] is True
    assert result["status"] == "pass"
    assert result["inputs"]["verdict"]["sha256"] == hashlib.sha256(
        verdict.read_bytes()).hexdigest()


@pytest.mark.parametrize("mutation", [
    {"status": "blocked"}, {"A4_allowed": False},
    {"failures": [{"code": "escaped-mutant"}]},
    {"manual_disagreements": [{"flags": ["scope-misclassification"]}]},
])
def test_authorize_production_blocks_each_structural_failure(
        tmp_path: Path, mutation: dict) -> None:
    verdict_payload = passing_verdict() | mutation
    verdict = write_json(tmp_path / "verdict.json", verdict_payload)
    suite = write_suite_log(tmp_path / "suite.json")
    manifest = write_json(tmp_path / "manifest.json", passing_manifest())
    result = authorization.authorize_production(verdict, suite, manifest)
    assert result["A4_allowed"] is False
    assert result["status"] == "blocked"


def test_authorize_production_requires_green_legacy_and_fresh_regeneration(tmp_path: Path) -> None:
    verdict = write_json(tmp_path / "verdict.json", passing_verdict())
    suite = write_suite_log(tmp_path / "suite.json", status="fail")
    manifest = write_json(tmp_path / "manifest.json", passing_manifest())
    result = authorization.authorize_production(verdict, suite, manifest)
    assert "legacy-suite-not-green" in result["reasons"]
    write_suite_log(suite)
    manifest_payload = passing_manifest()
    manifest_payload["second_run"]["unchanged"] = False
    write_json(manifest, manifest_payload)
    result = authorization.authorize_production(verdict, suite, manifest)
    assert "regeneration-overwrite-proof-failed" in result["reasons"]


def test_common_instrument_records_require_byte_identity(tmp_path: Path) -> None:
    generated = tmp_path / "generated"
    reference = tmp_path / "reference"
    relative = "08-validator/content_identity.py"
    (generated / relative).parent.mkdir(parents=True)
    (reference / relative).parent.mkdir(parents=True)
    (generated / relative).write_bytes(b"same\n")
    (reference / relative).write_bytes(b"same\n")
    rows = authorization.common_instrument_records(
        generated, reference, (relative,))
    assert rows[0]["byte_identical"] is True
    (reference / relative).write_bytes(b"different\n")
    rows = authorization.common_instrument_records(
        generated, reference, (relative,))
    assert rows[0]["byte_identical"] is False


def test_calibration_authorization_preserves_no_go_and_scopes_outputs(tmp_path: Path) -> None:
    verdict = write_json(tmp_path / "verdict.json", blocked_verdict())
    suite = write_suite_log(tmp_path / "suite.json")
    manifest = write_json(tmp_path / "manifest.json", passing_manifest())
    ledger = write_owner_ledger(tmp_path / "owner.jsonl", list(authorization.CALIBRATION_OUTPUTS))
    result = authorization.authorize_calibration(verdict, suite, manifest, ledger)
    assert result["status"] == "authorized"
    assert result["candidate_production_allowed"] is True
    assert result["A4_allowed"] is False
    assert result["acceptance_allowed"] is False
    assert result["coverage_summary"]["upstream_stages_required"] == list(
        authorization.CANDIDATE_STAGES)
    assert result["inputs"]["owner_decision"]["line"] == 1


def test_calibration_authorization_rejects_an_overbroad_owner_scope(tmp_path: Path) -> None:
    verdict = write_json(tmp_path / "verdict.json", blocked_verdict())
    suite = write_suite_log(tmp_path / "suite.json")
    manifest = write_json(tmp_path / "manifest.json", passing_manifest())
    covers = [*authorization.CALIBRATION_OUTPUTS, "mapeamento/v2/owner/acceptance.json"]
    ledger = write_owner_ledger(tmp_path / "owner.jsonl", covers)
    result = authorization.authorize_calibration(verdict, suite, manifest, ledger)
    assert result["status"] == "blocked"
    assert result["candidate_production_allowed"] is False
    assert "owner-decision-scope-mismatch" in result["reasons"]


def test_coverage_summary_runner_accepts_full_stage_candidate_results(tmp_path: Path) -> None:
    coverage = tmp_path / "coverage.json"
    citations = tmp_path / "citation-resolution.json"
    inputs = [{"path": f"bibliotecas/library-{index}.map.json", "sha256": "a" * 64}
              for index in range(10)]
    write_json(coverage, {"result": "pass", "inputs": inputs})
    write_json(citations, {"result": "pass", "inputs": []})
    request = {"arm": "new", "input": {"coverage": str(coverage),
               "citations": str(citations), "eligible_total": 10}}
    observed = run_arm.probe_coverage_summary(request)
    assert observed == {"eligible_covered": 10, "eligible_total": 10,
                        "unresolved_citations": 0}
