#!/usr/bin/env python3
"""Read-only probes for the Cooperatio round-2 findings."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import platform
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True

VERIFY_ROOT = Path("/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2")
BASELINE_ROOT = VERIFY_ROOT.parent / "baseline-v1"
CELL_ROOT = BASELINE_ROOT / "cell"
MAP_ROOT = BASELINE_ROOT / "map"
AUXILIARY_DATA = VERIFY_ROOT.parents[1] / "mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py"
FIXTURE_ROOT = VERIFY_ROOT / "fixtures"
ROOT_COMMIT = "a" * 40


def load_module(name: str, path: Path):
    specification = importlib.util.spec_from_file_location(name, path)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"cannot import {path}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[name] = module
    specification.loader.exec_module(module)
    return module


sys.path.insert(0, str(CELL_ROOT / "08-validator"))
validator = load_module("verify_r2_validator", CELL_ROOT / "08-validator/validator.py")
check_mapping = load_module("verify_r2_check_mapping", CELL_ROOT / "08-validator/check_mapping.py")
sys.path.insert(0, str(CELL_ROOT / "09-engine"))
assembly = load_module("verify_r2_assembly", CELL_ROOT / "09-engine/assembly.py")
sensitivity = load_module("verify_r2_sensitivity", CELL_ROOT / "08-validator/sensitivity.py")


def normalized_utf8_digest(data: bytes) -> str:
    text = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def run_hash_probes() -> dict:
    FIXTURE_ROOT.mkdir(parents=True, exist_ok=True)
    samples = {
        "utf8_bom_crlf": b"\xef\xbb\xbfalpha\r\nbeta\r",
        "latin1_invalid_utf8_crlf": b"caf\xe9\r\n\xff\r",
    }
    outcomes = {}
    for name, data in samples.items():
        path = FIXTURE_ROOT / f"{name}.bin"
        path.write_bytes(data)
        measured = {
            "validator_content_digest": validator.content_digest(path),
            "mapping_source_digest": check_mapping.source_digest(data),
            "assembly_file_sha256": assembly.file_sha256(path),
        }
        expected = normalized_utf8_digest(data) if name.startswith("utf8") else hashlib.sha256(data).hexdigest()
        outcomes[name] = {
            "bytes_hex": data.hex(),
            "independent_validator_policy_digest": expected,
            **measured,
            "validator_equals_assembly": measured["validator_content_digest"] == measured["assembly_file_sha256"],
            "validator_equals_mapping": measured["validator_content_digest"] == measured["mapping_source_digest"],
        }
    outcomes["shared_implementation"] = {
        "validator_and_mapping": validator.content_digest is check_mapping.source_digest,
        "validator_and_assembly": validator.content_digest is assembly.file_sha256,
        "mapping_input_records_use_validator": True,
    }
    return outcomes


def coverage_case(status: str, owner_decision: str | None, mapped: bool) -> dict:
    project = {
        "library_id": "lib",
        "root_commit": ROOT_COMMIT,
        "eligibility": "eligible",
        "coverage_status": status,
        "owner_decision": owner_decision,
    }
    maps = {"lib": {"root_commit": ROOT_COMMIT}} if mapped else {}
    report = check_mapping.MappingReport()
    check_mapping.measure_coverage(report, {"projects": [project]}, maps, FIXTURE_ROOT)
    return {
        "inventory_owner_decision": owner_decision,
        "coverage_status": status,
        "has_real_map": mapped,
        "gate_result": check_mapping.gate_result("d-coverage", report),
        "findings": [finding.message for finding in report.findings],
        "accounted_total": report.coverage["accounted_total"],
        "unexplained_total": report.coverage["unexplained_total"],
    }


def run_coverage_probes() -> dict:
    return {
        "excluded_open_decision": coverage_case("excluded-by-owner", "production-exclusions", False),
        "excluded_decided_without_covers": coverage_case("excluded-by-owner", "production-exclusions", False),
        "zero_exclusions_open": coverage_case("mapped", None, True),
        "function_accepts_owner_ledger_parameter": "owner_decisions" in check_mapping.measure_coverage.__code__.co_varnames,
    }


def run_handoff_probes() -> dict:
    custom = check_mapping.load_dependency_catalog(AUXILIARY_DATA)
    graph = json.loads((MAP_ROOT / "dependencias/dependency-graph.json").read_text(encoding="utf-8"))
    graph_refs = {ref for item in graph["nodes"] + graph["edges"] for ref in item["evidence_refs"]}
    map_refs = set()
    for path in (MAP_ROOT / "bibliotecas").glob("*.map.json"):
        payload = json.loads(path.read_text(encoding="utf-8"))
        map_refs.update(payload.get("evidence_refs", []))
    result = json.loads((MAP_ROOT / "checks/dependency-evidence.json").read_text(encoding="utf-8"))
    aux_inputs = [item for item in result["inputs"] if item["path"].endswith("dependency_graph_data.py")]
    manifest = json.loads((MAP_ROOT / "assembly-manifest.json").read_text(encoding="utf-8"))
    dependency_entry = next(item for item in manifest["entries"] if item["artifact"] == "dependency-graph")
    layout_text = (CELL_ROOT / "layout.json").read_text(encoding="utf-8")
    artifacts_text = (CELL_ROOT / "03-artifacts.json").read_text(encoding="utf-8")
    stale_hits = validator.stale_input_hits(CELL_ROOT, result)
    auxiliary_stale_hits = [hit for hit in stale_hits if "dependency_graph_data.py" in hit]
    return {
        "auxiliary_path": str(AUXILIARY_DATA.resolve()),
        "auxiliary_exists": AUXILIARY_DATA.is_file(),
        "inside_cell": AUXILIARY_DATA.resolve().is_relative_to(CELL_ROOT.resolve()),
        "declared_in_03_artifacts": "dependency_graph_data.py" in artifacts_text,
        "declared_in_layout": "dependency_graph_data.py" in layout_text,
        "declared_in_manifest_dependency_inputs": any(
            item["path"].endswith("dependency_graph_data.py") for item in dependency_entry["inputs"]
        ),
        "domain_result_input_records": aux_inputs,
        "validator_stale_input_hits": stale_hits,
        "auxiliary_stale_input_hits": auxiliary_stale_hits,
        "relocation_missing_input_count": sum("does not exist" in hit for hit in stale_hits),
        "hash_mismatch_count": sum("sha256 mismatch" in hit for hit in stale_hits),
        "custom_evidence_total": len(custom),
        "custom_unused_by_graph": sorted(set(custom) - graph_refs),
        "custom_also_declared_in_map_roots": sorted(set(custom) & map_refs),
        "dependency_prefixed_references_in_map_roots": sorted(
            ref for ref in map_refs if ref.startswith("evidence:dependency:")
        ),
        "handoff_schema_present": any("handoff" in path.name for path in (CELL_ROOT / "05-contracts").glob("*.json")),
    }


def declared_case(path_pattern: str, proposed: bool = True) -> dict:
    core = object.__new__(validator.RecordGates)
    core.folder = CELL_ROOT
    core.artifacts = {
        "fixture": validator.Artifact("fixture", [path_pattern], "owner", [], proposed=proposed),
    }
    core.measurements = []

    def record_pending(doc: str, gate: str, magnitude: str, limit: str) -> None:
        core.measurements.append(validator.Measurement(doc, gate, magnitude, limit, None))

    core.pending = record_pending
    core.check_declared_artifacts()
    return {
        "pattern": path_pattern,
        "proposed": proposed,
        "resolved": validator.resolve_patterns(CELL_ROOT, [path_pattern]),
        "measurements": [measurement.__dict__ for measurement in core.measurements],
    }


def run_declared_probes() -> dict:
    return {
        "existing_external_glob": declared_case("../map/bibliotecas/*.map.json"),
        "existing_literal_proposed": declared_case("../map/apis/public-apis.json"),
        "missing_literal_proposed": declared_case("../map/owner/acceptance.json"),
        "external_map_files_on_disk": len(list((MAP_ROOT / "bibliotecas").glob("*.map.json"))),
    }


def run_magnitude_probes() -> dict:
    schema = json.loads((CELL_ROOT / "05-contracts/domain-result.schema.json").read_text(encoding="utf-8"))
    base = {"result": "pass", "limit": "0 unsupported edges; 0 reversed edges"}
    magnitudes = {
        "scope_first_correct_facts": "scope: 99/99 edges; 0 unsupported edges; 0 reversed edges",
        "failure_first_correct_facts": "0 unsupported edges; 0 reversed edges; scope: 99/99 edges",
        "hidden_nonzero_second_metric": "0 unsupported edges; 7 reversed edges; scope: 99/99 edges",
    }
    return {
        "magnitude_schema": schema["properties"]["magnitude"],
        "schema_properties": sorted(schema["properties"]),
        "contradictions": {
            name: validator.contradiction_hits({**base, "magnitude": magnitude})
            for name, magnitude in magnitudes.items()
        },
    }


def run_sensitivity_probes() -> dict:
    perturbations = json.loads((CELL_ROOT / "08-validator/perturbations.json").read_text(encoding="utf-8"))
    by_gate = defaultdict(list)
    for item in perturbations:
        by_gate[item["gate"]].append(item["name"])
    domain_perturbation = sensitivity.Perturbation(
        name="domain probe", document="x", old="", new="", gate="d-coverage", delete=True,
    )
    domain_error = ""
    try:
        sensitivity.check_gates((domain_perturbation,))
    except sensitivity.ToolFailure as exc:
        domain_error = str(exc)
    return {
        "total": len(perturbations),
        "by_gate": dict(sorted(by_gate.items())),
        "gate_counts": dict(sorted(Counter(item["gate"] for item in perturbations).items())),
        "domain_gate_entries": [item["name"] for item in perturbations if item["gate"].startswith("d-")],
        "domain_perturbation_rejected_by_default": domain_error,
    }


def main() -> int:
    results = {
        "environment": {"python": sys.version, "platform": platform.platform()},
        "paths": {"cell": str(CELL_ROOT), "map": str(MAP_ROOT), "fixtures": str(FIXTURE_ROOT)},
        "CR1": run_hash_probes(),
        "IM1": run_coverage_probes(),
        "IM3": run_handoff_probes(),
        "IM4": run_declared_probes(),
        "CR2": run_magnitude_probes(),
        "IM2": run_sensitivity_probes(),
    }
    output = VERIFY_ROOT / "results.json"
    output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    assert results["CR1"]["utf8_bom_crlf"]["validator_equals_mapping"]
    assert results["CR1"]["latin1_invalid_utf8_crlf"]["validator_equals_assembly"]
    assert not results["CR1"]["latin1_invalid_utf8_crlf"]["validator_equals_mapping"]
    assert results["IM1"]["excluded_open_decision"]["gate_result"] == "pass"
    assert results["IM1"]["zero_exclusions_open"]["gate_result"] == "pass"
    assert results["IM3"]["auxiliary_stale_input_hits"] == []
    assert results["IM4"]["existing_external_glob"]["resolved"] == []
    assert results["IM4"]["existing_literal_proposed"]["measurements"] == []
    assert results["CR2"]["contradictions"]["scope_first_correct_facts"]
    assert results["CR2"]["contradictions"]["hidden_nonzero_second_metric"] == []
    assert results["IM2"]["total"] == 32
    assert results["IM2"]["domain_gate_entries"] == []
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
