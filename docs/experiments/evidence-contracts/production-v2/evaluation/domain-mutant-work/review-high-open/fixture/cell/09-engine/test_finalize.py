"""Ownership, freshness and convergence tests for mapping finalization."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import assembly
import finalize
from test_assembly import map_entry, write_mapping

CELL_ROOT = Path(__file__).resolve().parents[1]
GLOBAL_OWNERS = {
    "public-api-catalog": "integrator",
    "state-ownership-analysis": "integrator",
    "dependency-graph": "integrator",
    "architecture-diagrams": "integrator",
    "consolidated-map": "integrator",
    "assembly-manifest": "integrator",
}


def artifact_graph() -> dict[str, dict]:
    """Read the machine-owned artifact graph rather than role prose."""
    payload = json.loads((CELL_ROOT / "03-artifacts.json").read_text(encoding="utf-8"))
    return {item["name"]: item for item in payload}


def audit_dimensions() -> dict[str, dict[str, str]]:
    """Return a proposed, present artifact with independent freshness/measurement."""
    key = "apis/public-apis.json"
    return {
        "existence": {key: "present"},
        "freshness": {key: "current"},
        "promotion": {key: "proposed"},
        "measurement": {key: "pass"},
    }


class AdapterHarness:
    """Drive the real generic loop through deterministic adapter callbacks."""

    def __init__(
        self,
        tokens: list[tuple[str, str]],
        domain_writes: list[bool],
        projection_writes: list[bool],
        exit_codes: list[int] | None = None,
    ) -> None:
        self.tokens = tokens
        self.domain_writes = domain_writes
        self.projection_writes = projection_writes
        self.exit_codes = exit_codes or [0] * len(tokens)
        self.events: list[str] = []

    def position(self) -> int:
        """Locate the current cycle without relying on a mocked call count."""
        return len(self.events) // 4

    def install(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Replace only the four side-effect boundaries of the adapter."""
        monkeypatch.setattr(finalize, "rebuild_domain_results", self.rebuild_domains)
        monkeypatch.setattr(finalize, "refresh_integrator_outputs", self.refresh_projections)
        monkeypatch.setattr(finalize, "run_complete_validator", self.validate)
        monkeypatch.setattr(finalize, "mapping_fingerprint", self.fingerprint)
        monkeypatch.setattr(finalize, "build_audit_dimensions", self.dimensions)

    def rebuild_domains(self, _root: Path) -> bool:
        self.events.append("domains")
        return self.domain_writes[self.position()]

    def refresh_projections(self, _root: Path) -> bool:
        self.events.append("projections")
        return self.projection_writes[self.position()]

    def validate(self, _root: Path) -> int:
        self.events.append("validator")
        return self.exit_codes[self.position()]

    def fingerprint(self, _root: Path, exit_code: int) -> dict[str, str]:
        position = self.position()
        self.events.append("fingerprint")
        domain, manifest = self.tokens[position]
        return {
            "domain_results": f"checks/domain.json#{domain}",
            "manifest": f"assembly-manifest.json#{manifest}",
            "report": "08-validator/report.md#stable",
            "exit_code": str(exit_code),
        }

    def dimensions(self, _root: Path, _exit_code: int) -> dict[str, dict[str, str]]:
        return audit_dimensions()


def test_artifact_graph_gives_every_global_projection_to_integrator_only() -> None:
    """Global writers are a closed contract, and analysis has no competing graph."""
    definitions = artifact_graph()
    assert {name: definitions[name]["owner"] for name in GLOBAL_OWNERS} == GLOBAL_OWNERS
    analyst_outputs = {
        name for name, definition in definitions.items()
        if definition["owner"] == "dependency-analyst"
    }
    assert analyst_outputs <= {"dependency-analysis", "dependency-evidence-handoffs"}
    assert definitions["dependency-graph"]["depends_on"].count("mapper-completions") == 1
    assert definitions["mapper-completions"]["owner"] == "library-mapper"


def test_final_summary_is_an_output_not_a_validator_prerequisite() -> None:
    """The closing record cannot make its own first validation permanently pending."""
    definitions = artifact_graph()
    assert "final-summary" not in definitions
    assert assembly.GLOBAL_PROJECTION_OWNERS["assembly-manifest"] == "integrator"


def test_competing_mapper_write_is_rejected_without_touching_global_file(tmp_path: Path) -> None:
    """A mapper cannot overwrite an integrator catalog even with valid JSON."""
    path = tmp_path / "apis" / "public-apis.json"
    path.parent.mkdir(parents=True)
    path.write_text("old snapshot\n", encoding="utf-8")

    with pytest.raises(assembly.AssemblyError, match="owner"):
        assembly.write_if_changed(
            path, "competing write\n", owner="library-mapper",
            artifact="public-api-catalog", mapping_root=tmp_path,
        )

    assert path.read_text(encoding="utf-8") == "old snapshot\n"


def test_mapper_package_and_handoff_paths_remain_library_scoped(tmp_path: Path) -> None:
    """The mapper trio/handoff are writable only below their contracted directories."""
    map_path = tmp_path / "bibliotecas" / "lib.map.json"
    assert assembly.write_if_changed(
        map_path, "{}\n", owner="library-mapper",
        artifact="library-maps", mapping_root=tmp_path,
    )
    handoff_path = tmp_path / "handoffs" / "lib.completion.json"
    assert assembly.write_if_changed(
        handoff_path, "{}\n", owner="library-mapper",
        artifact="mapper-completions", mapping_root=tmp_path,
    )

    with pytest.raises(assembly.AssemblyError, match="path"):
        assembly.write_if_changed(
            tmp_path / "bibliotecas" / ".." / "apis" / "lib.map.json", "{}\n",
            owner="library-mapper", artifact="library-maps", mapping_root=tmp_path,
        )
    with pytest.raises(assembly.AssemblyError, match="path"):
        assembly.write_if_changed(
            tmp_path / "bibliotecas" / "nested" / "lib.map.json", "{}\n",
            owner="library-mapper", artifact="library-maps", mapping_root=tmp_path,
        )


def test_integrator_projection_refresh_replaces_an_old_snapshot(tmp_path: Path) -> None:
    """Changed map data reaches the global catalog in the integrator callback."""
    payload = map_entry()
    write_mapping(tmp_path, {"lib": payload})
    assembly.write_projections(tmp_path, {"lib": payload})
    catalog_path = tmp_path / "apis" / "public-apis.json"
    catalog_path.write_text('{"apis": [], "stale": true}\n', encoding="utf-8")

    changed = assembly.write_projections(tmp_path, {"lib": payload})

    assert str(catalog_path) in changed
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    assert [row["api_key"] for row in catalog["apis"]] == ["lib:function-run"]
    assert "stale" not in catalog
    assert assembly.write_projections(tmp_path, {"lib": payload}) == []


def test_stale_snapshot_refresh_converges_through_a1_not_a_post_hoc_todo(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An old manifest is replaced inside bounded cycles, with no fourth repair pass."""
    harness = AdapterHarness(
        [("old-domain", "old-manifest"), ("fresh-domain", "fresh-manifest"),
         ("fresh-domain", "fresh-manifest")],
        [True, False, False], [True, True, False],
    )
    harness.install(monkeypatch)

    result = finalize.finalize_mapping(tmp_path)

    assert result.converged is True
    assert result.exit_code == 0
    assert result.max_iterations == 3
    assert len(result.cycles) == 3
    assert result.cycles[0]["fingerprint"]["manifest"].endswith("#old-manifest")
    assert result.final_fingerprint["manifest"].endswith("#fresh-manifest")
    assert harness.events == ["domains", "projections", "validator", "fingerprint"] * 3
    record = json.loads((tmp_path / "checks" / "final-summary.json").read_text(encoding="utf-8"))
    assert record["final_fingerprint"] == result.final_fingerprint
    assert record["dimensions"] == audit_dimensions()


def test_fingerprint_aba_returns_last_output_state_and_cycle_file_details(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Oscillation exits two and never resurrects the first snapshot as the result."""
    harness = AdapterHarness(
        [("A", "A"), ("B", "B"), ("A", "A")], [True] * 3, [False] * 3,
    )
    harness.install(monkeypatch)

    result = finalize.finalize_mapping(tmp_path, max_iterations=5)

    assert result.converged is False
    assert result.reason == "oscillation"
    assert result.exit_code == 2
    assert len(result.cycles) == 3
    assert result.max_iterations == 5
    assert result.final_fingerprint == result.cycles[-1]["fingerprint"]
    assert result.cycles[-1]["fingerprint"]["domain_results"] == "checks/domain.json#A"
    record = json.loads((tmp_path / "checks" / "final-summary.json").read_text(encoding="utf-8"))
    assert record["cycles"][-1]["iteration"] == 3
    assert "assembly-manifest.json#A" in record["final_fingerprint"]["manifest"]


@pytest.mark.parametrize("exit_code,measurement", [(1, "fail"), (4, "pending")])
def test_stable_failure_and_pending_keep_their_validator_state(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
    exit_code: int, measurement: str,
) -> None:
    """Convergence never repairs stable high findings or valid pending measurements."""
    harness = AdapterHarness(
        [("same", "same"), ("same", "same")], [False, False], [False, False],
        [exit_code, exit_code],
    )
    harness.install(monkeypatch)
    dimensions = audit_dimensions()
    dimensions["measurement"]["apis/public-apis.json"] = measurement
    dimensions["measurement"]["review-findings"] = "pending"
    dimensions["freshness"]["owner-decisions"] = "pending"
    monkeypatch.setattr(finalize, "build_audit_dimensions", lambda _root, _code: dimensions)

    result = finalize.finalize_mapping(tmp_path)

    assert result.converged is True
    assert result.exit_code == exit_code
    assert len(result.cycles) == 2
    record = json.loads((tmp_path / "checks" / "final-summary.json").read_text(encoding="utf-8"))
    assert record["dimensions"] == dimensions
    assert record["dimensions"]["measurement"]["review-findings"] == "pending"
    assert record["dimensions"]["freshness"]["owner-decisions"] == "pending"


def test_manifest_gate_never_calls_unrefreshed_domain_result_current(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A result file from an older snapshot leaves its dependent output stale."""
    result_path = tmp_path / "checks" / "schema-validation.json"
    result_path.parent.mkdir(parents=True)
    result_path.write_text('{"result": "pass", "inputs": []}\n', encoding="utf-8")
    monkeypatch.setattr(assembly, "domain_output_is_current", lambda _path: False)

    state = assembly.gate_status(
        "public-api-catalog", tmp_path,
        {"public-api-catalog": {"gates": ["d-schema-validation"]}},
    )

    assert state == "stale"
