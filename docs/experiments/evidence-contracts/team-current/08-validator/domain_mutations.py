"""Apply isolated domain fixtures and measure them with the real cell checkers."""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from content_identity import CONTENT_IDENTITY_POLICY
import domain_results as dr
import validator


CASES = (
    "guide-missing",
    "generated-reference-outside-head",
    "duplicate-api-id",
    "unitary-magnitude",
    "nonutf8-digest-divergence",
    "owner-exclusion-open",
    "owner-exclusion-no-cover",
    "unsupported-edge",
    "reversed-edge",
    "pyitp-local-false-edge",
    "diagram-node-missing",
    "review-high-open",
    "schema-unknown-field",
    "handoff-orphan",
    "handoff-graph-invented",
    "working-outside-allowlist",
)
RESULT_NAMES = {
    "citation": "citation-resolution.json",
    "coverage": "coverage.json",
    "dependency": "dependency-evidence.json",
    "diagram": "diagram-consistency.json",
    "review": "review-findings.json",
    "schema": "schema-validation.json",
}
MAPPING_CHECK = "check_mapping.py"
GUIDE_COLUMNS = (
    "evidence_id", "library_id", "checkout", "root_commit", "citation", "symbol",
    "source_kind", "revision", "mode", "sha256", "digest_policy", "scope", "consumers",
)
API_EVIDENCE = "evidence:tupi:api"
NUMPY_EDGE = "pyitp->external:numpy:import"
ITP_EDGE = "pyitp->external:itp-bindings:import"
UNITARY_REMOVALS = 2


class MutationError(ValueError):
    """A declared mutation or checker cannot measure exactly one live case."""


def read_json(path: Path) -> dict:
    """Read one required JSON object from a copied fixture."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise MutationError(f"expected a JSON object: {path}")
    return payload


def write_json(path: Path, payload: object) -> None:
    """Write deterministic UTF-8/LF JSON only inside the copied work tree."""
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def work_path(work: Path, relative: str) -> Path:
    """Resolve a fixture-relative path and refuse production-tree escapes."""
    root = work.resolve()
    path = (root / relative).resolve()
    try:
        path.relative_to(root)
    except ValueError as exc:
        raise MutationError(f"fixture path escapes the work copy: {relative}") from exc
    if not path.is_file():
        raise MutationError(f"missing fixture file: {relative}")
    return path


def mapping_path(work: Path, relative: str) -> Path:
    """Resolve one current mapping artifact."""
    return work_path(work, f"mapping/{relative}")


def update_json(path: Path, updates: dict) -> None:
    """Apply a shallow mutation to one existing JSON object."""
    payload = read_json(path)
    payload.update(updates)
    write_json(path, payload)


def map_document(work: Path) -> tuple[Path, dict]:
    """Load the sole eligible tupi map in the valid fixture."""
    path = mapping_path(work, "bibliotecas/tupi.map.json")
    return path, read_json(path)


def catalog_document(work: Path) -> tuple[Path, dict]:
    """Load the local mapper evidence JSON catalog."""
    path = mapping_path(work, "evidencias/catalogs/tupi.mapper-evidence-catalog.json")
    return path, read_json(path)


def graph_document(work: Path) -> tuple[Path, dict]:
    """Load the structured dependency graph under mutation."""
    path = mapping_path(work, "dependencias/dependency-graph.json")
    return path, read_json(path)


def handoff_document(work: Path) -> tuple[Path, dict]:
    """Load the version-local dependency evidence handoff."""
    path = mapping_path(work, "handoffs/pyitp.dependency-evidence.json")
    return path, read_json(path)


def update_guide_record(work: Path, evidence_id: str, updates: dict) -> None:
    """Change fields in exactly one machine-declared guide table row."""
    path = mapping_path(work, "bibliotecas/tupi.md")
    lines = path.read_text(encoding="utf-8").splitlines()
    matches = 0
    for index, line in enumerate(lines):
        cells = line.strip().strip("|").split("|")
        values = [cell.strip().strip("`").strip() for cell in cells]
        if len(values) != len(GUIDE_COLUMNS) or values[0] != evidence_id:
            continue
        row = dict(zip(GUIDE_COLUMNS, values))
        row.update(updates)
        rendered = [row[name] if name == "consumers" else f"`{row[name]}`" for name in GUIDE_COLUMNS]
        lines[index] = "| " + " | ".join(rendered) + " |"
        matches += 1
    if matches != 1:
        raise MutationError(f"guide mutation matched {matches} records for {evidence_id}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def update_catalog_record(work: Path, evidence_id: str, updates: dict) -> None:
    """Change exactly one local mapper catalog record."""
    path, catalog = catalog_document(work)
    records = [row for row in catalog["evidence"] if row["evidence_id"] == evidence_id]
    if len(records) != 1:
        raise MutationError(f"catalog mutation matched {len(records)} records")
    records[0].update(updates)
    write_json(path, catalog)


def replace_evidence_refs(payload: object, old: str, new: str) -> None:
    """Replace one reference recursively without changing non-evidence fields."""
    if isinstance(payload, dict):
        for key, value in payload.items():
            if key == "evidence_refs" and isinstance(value, list):
                payload[key] = [new if item == old else item for item in value]
            else:
                replace_evidence_refs(value, old, new)
    elif isinstance(payload, list):
        for item in payload:
            replace_evidence_refs(item, old, new)


def mutate_guide_missing(work: Path) -> None:
    """Delete only the contracted guide, leaving map and catalog present."""
    mapping_path(work, "bibliotecas/tupi.md").unlink()


def mutate_generated_reference(work: Path) -> None:
    """Point one API citation to generated working content absent from HEAD."""
    generated = work.resolve() / "tree" / "tupi" / "Generated" / "api.c"
    generated.parent.mkdir(parents=True, exist_ok=True)
    generated.write_text("void run(void);\n", encoding="utf-8")
    citation = "Generated/api.c:1"
    update_guide_record(work, API_EVIDENCE, {"citation": citation})
    update_catalog_record(work, API_EVIDENCE, {"citation": citation})


def mutate_duplicate_api(work: Path) -> None:
    """Duplicate one map API id without allowing a first-wins projection."""
    path, payload = map_document(work)
    payload["public_apis"].append(copy.deepcopy(payload["public_apis"][0]))
    write_json(path, payload)


def required_measurement_keys(work: Path, gate: str) -> set[tuple[str, str]]:
    """Load required identities from the copied cell's external assertions."""
    path = work_path(work, "cell/05-contracts/domain-assertions.json")
    config = dr.load_assertion_config(dr.strict_json_loads(path.read_text(encoding="utf-8")))
    return {(row.name, row.scope) for row in config[gate]}


def mutate_unitary_magnitude(work: Path) -> None:
    """Remove exactly two required coverage measurements, preserving stale prose."""
    path = mapping_path(work, "checks/coverage.json")
    result = read_json(path)
    required = required_measurement_keys(work, result["gate"])
    required_rows = [row for row in result["measurements"]
                     if (row["name"], row["scope"]) in required]
    if len(required_rows) != len(required):
        raise MutationError("valid coverage control lacks its required measurements")
    removed = {id(row) for row in required_rows[:UNITARY_REMOVALS]}
    result["measurements"] = [row for row in result["measurements"] if id(row) not in removed]
    write_json(path, result)


def mutate_nonutf8_digest(work: Path) -> None:
    """Replace a raw non-UTF-8 digest with the old Latin-1 re-encoding value."""
    path, handoff = handoff_document(work)
    source = Path(work.resolve() / "tree" / "pyitp" / "pyitp.py").read_bytes()
    legacy = hashlib.sha256(source.decode("latin-1").encode("utf-8")).hexdigest()
    canonical = hashlib.sha256(source).hexdigest()
    if legacy == canonical:
        raise MutationError("non-UTF-8 fixture cannot discriminate digest policies")
    records = [row for row in handoff["records"] if row["import_root"] == "numpy"]
    if len(records) != 1 or records[0]["sha256"] != canonical:
        raise MutationError("non-UTF-8 handoff control is not canonically measured")
    records[0]["sha256"] = legacy
    write_json(path, handoff)


def owner_decision(status: str, covers: list[str]) -> dict:
    """Build the latest owner-ledger entry for one exclusion mutation."""
    return {"name": "production-exclusions", "status": status, "covers": covers}


def mutate_owner_exclusion(work: Path, decision: dict) -> None:
    """Exclude one real mapped target with an explicitly defective owner cover."""
    inventory = mapping_path(work, "inventario/bibliotecas.json")
    payload = read_json(inventory)
    project = next(row for row in payload["projects"] if row["library_id"] == "tupi")
    project["coverage_status"] = "excluded-by-owner"
    project["owner_decision"] = "production-exclusions"
    write_json(inventory, payload)
    ledger = work_path(work, "cell/state/owner-decisions.jsonl")
    with ledger.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(decision, sort_keys=True) + "\n")


def mutate_unsupported_edge(work: Path) -> None:
    """Remove all supporting references from one declared dependency edge."""
    path, graph = graph_document(work)
    edge = next(row for row in graph["edges"] if row["edge_id"] == NUMPY_EDGE)
    edge["evidence_refs"] = []
    write_json(path, graph)


def recompute_degrees(graph: dict) -> None:
    """Keep every node degree derived after a direction or provider mutation."""
    for node in graph["nodes"]:
        node["fan_in"] = 0
        node["fan_out"] = 0
    nodes = {row["node_id"]: row for row in graph["nodes"]}
    for edge in graph["edges"]:
        nodes[edge["consumer"]]["fan_out"] += 1
        nodes[edge["provider"]]["fan_in"] += 1


def mutate_reversed_edge(work: Path) -> None:
    """Reverse one graph direction while retaining its original import evidence."""
    path, graph = graph_document(work)
    edge = next(row for row in graph["edges"] if row["edge_id"] == NUMPY_EDGE)
    edge["consumer"], edge["provider"] = edge["provider"], edge["consumer"]
    recompute_degrees(graph)
    write_json(path, graph)


def mutate_pyitp_local_edge(work: Path) -> None:
    """Misdirect an itp import to the local pyitp node, not its package provider."""
    path, graph = graph_document(work)
    edge = next(row for row in graph["edges"] if row["edge_id"] == ITP_EDGE)
    edge["provider"] = "pyitp"
    recompute_degrees(graph)
    write_json(path, graph)


def mutate_diagram_node(work: Path) -> None:
    """Delete one provider node from one Mermaid source only."""
    path = mapping_path(work, "diagramas/dependencias.mmd")
    lines = path.read_text(encoding="utf-8").splitlines()
    retained = [line for line in lines if not line.strip().startswith("external:numpy[")]
    if len(retained) != len(lines) - 1:
        raise MutationError("diagram mutation did not remove exactly one numpy node")
    path.write_text("\n".join(retained) + "\n", encoding="utf-8")


def mutate_review_high(work: Path) -> None:
    """Open one high review finding without decided owner coverage."""
    notes = work_path(work, "cell/open-notes.json")
    payload = json.loads(notes.read_text(encoding="utf-8"))
    if payload:
        raise MutationError("review control must start with zero open notes")
    payload = [{
        "target_artifact": "independent-review", "severity": "high",
        "text": "Live mutation requires repair", "origin": "domain-mutant",
        "evidence": "review-high-open", "round": "v2",
    }]
    write_json(notes, payload)
    statuses = work_path(work, "cell/state/notes-status.jsonl")
    with statuses.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps({"ref": "notes:1", "status": "open", "summary": "live mutant"}) + "\n")


def mutate_schema_unknown(work: Path) -> None:
    """Add one field excluded by the closed library-map schema."""
    path, payload = map_document(work)
    payload["mutation_unknown_field"] = True
    write_json(path, payload)


def mutate_handoff_orphan(work: Path) -> None:
    """Add one consumed-in-handoff record that no graph object references."""
    path, handoff = handoff_document(work)
    orphan = copy.deepcopy(handoff["records"][0])
    orphan["evidence_id"] = "evidence:dependency:pyitp:orphan"
    handoff["records"].append(orphan)
    write_json(path, handoff)


def mutate_graph_invented(work: Path) -> None:
    """Invent one graph reference absent from every evidence handoff."""
    path, graph = graph_document(work)
    edge = next(row for row in graph["edges"] if row["edge_id"] == NUMPY_EDGE)
    edge["evidence_refs"].append("evidence:dependency:pyitp:invented")
    write_json(path, graph)


def mutate_working_outside_allowlist(work: Path) -> None:
    """Mark an API as working under an id absent from the explicit allowlist."""
    replacement = "evidence:tupi:not-allowlisted-working"
    path, payload = map_document(work)
    replace_evidence_refs(payload, API_EVIDENCE, replacement)
    payload["provenance"] = {"head": 0, "working_delta": 1, "total": 1}
    write_json(path, payload)
    catalog_path = mapping_path(work, "apis/public-apis.json")
    catalog = read_json(catalog_path)
    replace_evidence_refs(catalog, API_EVIDENCE, replacement)
    catalog["provenance"] = {"head": 0, "working_delta": 1, "total": 1}
    catalog["targets"][0]["provenance"] = {"head": 0, "working_delta": 1, "total": 1}
    write_json(catalog_path, catalog)
    update_catalog_record(work, API_EVIDENCE, {"evidence_id": replacement, "mode": "working"})
    update_guide_record(work, API_EVIDENCE, {"evidence_id": replacement, "mode": "working"})


def apply_mutation(work: Path, kind: str) -> None:
    """Apply exactly one declared live mutation to a copied valid fixture."""
    if kind not in CASES:
        raise MutationError(f"unknown mutation kind: {kind}")
    decisions = {
        "owner-exclusion-open": owner_decision("open", ["tupi"]),
        "owner-exclusion-no-cover": owner_decision("decided", []),
    }
    operations = {
        "guide-missing": mutate_guide_missing,
        "generated-reference-outside-head": mutate_generated_reference,
        "duplicate-api-id": mutate_duplicate_api,
        "unitary-magnitude": mutate_unitary_magnitude,
        "nonutf8-digest-divergence": mutate_nonutf8_digest,
        "unsupported-edge": mutate_unsupported_edge,
        "reversed-edge": mutate_reversed_edge,
        "pyitp-local-false-edge": mutate_pyitp_local_edge,
        "diagram-node-missing": mutate_diagram_node,
        "review-high-open": mutate_review_high,
        "schema-unknown-field": mutate_schema_unknown,
        "handoff-orphan": mutate_handoff_orphan,
        "handoff-graph-invented": mutate_graph_invented,
        "working-outside-allowlist": mutate_working_outside_allowlist,
    }
    if kind in decisions:
        mutate_owner_exclusion(work, decisions[kind])
        return
    operations[kind](work)


def execute(argv: list[str], work: Path, name: str) -> tuple[int, bytes]:
    """Run one copied cell checker in C locale with the fixture Git boundary."""
    environment = dict(os.environ)
    environment["LC_ALL"] = "C"
    environment["PATH"] = str(work.resolve() / "bin") + os.pathsep + environment.get("PATH", os.defpath)
    completed = subprocess.run(argv, cwd=str(work), env=environment, check=False,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = completed.stdout or b""
    log = work / "logs" / f"{name}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    log.write_bytes(output)
    return completed.returncode, output


def derived_domains(work: Path) -> int:
    """Measure dependency and diagram gates with modules from the copied cell."""
    root = work.resolve()
    for relative in ("cell/09-engine", "cell/08-validator"):
        sys.path.insert(0, str(root / relative))
    import assembly
    import check_diagrams
    import dependency_contracts
    import finalize

    mapping = root / "mapping"
    graph = assembly.load_json(mapping / "dependencias" / "dependency-graph.json")
    handoff_paths = sorted((mapping / "handoffs").glob("*.dependency-evidence.json"))
    handoffs = [assembly.load_json(path) for path in handoff_paths]
    dependency_errors = dependency_contracts.validate_graph(graph, handoffs)
    dependency = dependency_contracts.domain_result(graph, handoffs, finalize.dependency_inputs(mapping))
    diagram_errors = check_diagrams.measure(mapping, graph)
    diagram = check_diagrams.domain_result(mapping, graph, diagram_errors)
    write_json(mapping / "checks" / "dependency-evidence.json", dependency)
    write_json(mapping / "checks" / "diagram-consistency.json", diagram)
    write_json(mapping / "checks" / "derived-errors.json", {
        "dependency": dependency_errors, "diagram": diagram_errors,
    })
    print(f"dependency={dependency['result']} diagram={diagram['result']}")
    return 0 if dependency["result"] == diagram["result"] == "pass" else 1


def run_underlying_checkers(work: Path) -> dict[str, int]:
    """Execute every real checker before reading any domain verdict."""
    cell = work.resolve() / "cell"
    mapping = work.resolve() / "mapping"
    tree = work.resolve() / "tree"
    commands = {
        "mapper": [sys.executable, "-B", str(cell / "08-validator" / "check_mapper.py"),
                   "--map", str(mapping / "bibliotecas" / "tupi.map.json"),
                   "--guide", str(mapping / "bibliotecas" / "tupi.md"),
                   "--catalog", str(mapping / "evidencias" / "catalogs" /
                                      "tupi.mapper-evidence-catalog.json"),
                   "--mapping-root", str(mapping)],
        "inventory": [sys.executable, "-B", str(cell / "08-validator" / "check_inventory.py"),
                      "--tree-root", str(tree), "--mapping-root", str(mapping), "--require-maps"],
        "mapping": [sys.executable, "-B", str(cell / "08-validator" / MAPPING_CHECK),
                    "--tree-root", str(tree), "--mapping-root", str(mapping),
                    "--auxiliary-root", str(work.resolve() / "aux"), "--emit-results",
                    "--summary-json", str(mapping / "checks" / "mapping-summary.json")],
        "derived": [sys.executable, "-B", str(Path(__file__).resolve()), "derived-worker",
                    "--work", str(work.resolve())],
        "review": [sys.executable, "-B", str(cell / "08-validator" / "check_review_findings.py"),
                   "--cell-root", str(cell), "--mapping-root", str(mapping), "--emit-results"],
    }
    exits = {}
    for name, argv in commands.items():
        exits[name], output = execute(argv, work, name)
        print(f"[{name}]\n{output.decode('utf-8', errors='replace')}", end="")
    return exits


def load_context(work: Path, exits: dict[str, int]) -> dict:
    """Load measured outputs and diagnostics only after every checker finished."""
    checks = work.resolve() / "mapping" / "checks"
    results = {name: read_json(checks / filename) for name, filename in RESULT_NAMES.items()}
    completion = read_json(work.resolve() / "mapping" / "handoffs" / "tupi.completion.json")
    summary = read_json(checks / "mapping-summary.json")
    diagnostics = read_json(checks / "derived-errors.json")
    graph = read_json(work.resolve() / "mapping" / "dependencias" / "dependency-graph.json")
    return {"results": results, "completion": completion, "summary": summary,
            "diagnostics": diagnostics, "exits": exits, "graph": graph}


def semantic_errors(work: Path, results: dict) -> dict[str, list[str]]:
    """Check v2 semantics and measured-input freshness against fixture contracts."""
    config_path = work_path(work, "cell/05-contracts/domain-assertions.json")
    config = dr.load_assertion_config(dr.strict_json_loads(config_path.read_text(encoding="utf-8")))
    errors = {}
    for name, result in results.items():
        gate = result["gate"]
        try:
            hits = validator.stale_input_hits(work.resolve() / "cell", result)
            hits += dr.structured_result_hits(result, config[gate])
        except (dr.DomainResultError, validator.InputError) as exc:
            hits = [str(exc)]
        if hits:
            errors[name] = hits
    return errors


def missing_measurements(work: Path, result: dict) -> int:
    """Count required assertion identities absent from one structured result."""
    actual = {(row["name"], row["scope"]) for row in result["measurements"]}
    expected = required_measurement_keys(work, result["gate"])
    return len(expected - actual)


def mapping_findings(context: dict) -> list[str]:
    """Return actual checker finding messages for specific defect discrimination."""
    return [row["message"] for row in context["summary"]["finding_examples"]]


def coverage_defect(case: str, context: dict) -> str | None:
    """Recognize missing-guide and invalid owner-exclusion coverage failures."""
    if case == "guide-missing":
        complete = context["completion"]
        expected_missing = ["library-map-guides"]
        if (complete["status"] != "done" and complete["measured"]["missing"] == expected_missing
                and failed(context, "coverage")):
            return case
    if case.startswith("owner-exclusion-"):
        inventory = case_inventory(context)
        measured = context["summary"]["coverage"]["invalid_owner_excluded_total"]
        decision = context["owner_decision"]
        open_match = case.endswith("open") and decision["status"] == "open" and "tupi" in decision["covers"]
        no_cover = case.endswith("no-cover") and decision["status"] == "decided" and "tupi" not in decision["covers"]
        if measured == 1 and inventory and (open_match or no_cover):
            return case
    return None


def case_inventory(context: dict) -> bool:
    """Read the excluded status measured by the coverage checker."""
    return context["summary"]["coverage"]["owner_excluded_total"] == 1 and failed(context, "coverage")


def citation_defect(case: str, context: dict) -> str | None:
    """Recognize HEAD-not-found and raw-digest citation failures."""
    messages = mapping_findings(context)
    if not failed(context, "citation"):
        return None
    if case == "generated-reference-outside-head" and any(
            "Generated/api.c" in message and "cannot read" in message for message in messages):
        return case
    if case == "nonutf8-digest-divergence" and any(
            "sha256 differs" in message and "numpy" in message for message in messages):
        return case
    return None


def schema_defect(case: str, context: dict) -> str | None:
    """Recognize duplicate ids, unknown fields and non-allowlisted working provenance."""
    if not failed(context, "schema"):
        return None
    messages = mapping_findings(context)
    signatures = {
        "duplicate-api-id": "duplicate api_id values",
        "schema-unknown-field": "unknown field 'mutation_unknown_field'",
        "working-outside-allowlist": "is not allowlisted",
    }
    signature = signatures.get(case)
    if signature and any(signature in message for message in messages):
        return case
    return None


def dependency_defect(case: str, context: dict) -> str | None:
    """Recognize each edge/handoff defect from actual reconciliation errors."""
    if not failed(context, "dependency"):
        return None
    errors = context["diagnostics"]["dependency"]
    if case == "pyitp-local-false-edge":
        edge = next(row for row in context["graph"]["edges"] if row["edge_id"] == ITP_EDGE)
        local_self_edge = edge["consumer"] == edge["provider"] == "pyitp"
        if local_self_edge and any(f"reversed: {ITP_EDGE}" in error for error in errors):
            return case
    signatures = {
        "unsupported-edge": f"{NUMPY_EDGE} has no evidence_refs",
        "reversed-edge": f"reversed: {NUMPY_EDGE}",
        "pyitp-local-false-edge": f"{ITP_EDGE} provider does not match imported module",
        "handoff-orphan": "evidence:dependency:pyitp:orphan",
        "handoff-graph-invented": "unknown handoff reference evidence:dependency:pyitp:invented",
    }
    signature = signatures.get(case)
    if signature and any(signature in error for error in errors):
        return case
    return None


def remaining_defect(case: str, context: dict) -> str | None:
    """Recognize diagram identity drift and uncovered high review findings."""
    if case == "diagram-node-missing" and failed(context, "diagram"):
        if any("Mermaid nodes diverge" in error for error in context["diagnostics"]["diagram"]):
            return case
    if case == "review-high-open" and failed(context, "review"):
        measurements = context["results"]["review"]["measurements"]
        if any(row["name"] == "uncovered_open_high_blocking" and row["value"] == 1
               for row in measurements):
            return case
    return None


def failed(context: dict, name: str) -> bool:
    """Return whether one real structured result measured failure."""
    return context["results"][name]["result"] == "fail"


def baseline_green(context: dict) -> bool:
    """Accept a baseline only with every command, gate and semantic check green."""
    if any(context["exits"].values()) or context["completion"]["status"] != "done":
        return False
    return all(result["result"] == "pass" for result in context["results"].values())


def observed_defect(case: str, context: dict) -> str | None:
    """Dispatch specific observed evidence to its semantic defect family."""
    groups = (
        ({"guide-missing", "owner-exclusion-open", "owner-exclusion-no-cover"}, coverage_defect),
        ({"generated-reference-outside-head", "nonutf8-digest-divergence"}, citation_defect),
        ({"duplicate-api-id", "schema-unknown-field", "working-outside-allowlist"}, schema_defect),
        ({"unsupported-edge", "reversed-edge", "pyitp-local-false-edge",
          "handoff-orphan", "handoff-graph-invented"}, dependency_defect),
        ({"diagram-node-missing", "review-high-open"}, remaining_defect),
    )
    for cases, detector in groups:
        if case in cases:
            return detector(case, context)
    return None


def write_measurement(work: Path, result: str, defect: str) -> None:
    """Write the A1 runner's deliberately small exact measurement channel."""
    write_json(work.resolve() / "domain-measurement.json", {"result": result, "defect": defect})


def run_case(work: Path, case: str) -> int:
    """Run baseline or mutated measurement and return its exact exit channel."""
    if case not in CASES:
        raise MutationError(f"unknown checker case: {case}")
    coverage_path = work.resolve() / "mapping" / "checks" / "coverage.json"
    if case == "unitary-magnitude" and coverage_path.is_file():
        result = read_json(coverage_path)
        if missing_measurements(work, result) == UNITARY_REMOVALS:
            write_measurement(work, "tool-failure", "two-missing-required-measurements")
            return 2
    else:
        exits = run_underlying_checkers(work)
    if case == "unitary-magnitude" and not coverage_path.is_file():
        raise MutationError("coverage checker emitted no result")
    if "exits" not in locals():
        exits = {name: 0 for name in ("mapper", "inventory", "mapping", "derived", "review")}
    context = load_context(work, exits)
    semantics = semantic_errors(work, context["results"])
    context["owner_decision"] = latest_owner_decision(work)
    if semantics:
        write_measurement(work, "instrument-failure", "structured-result-invalid")
        return 2
    if any(code == 2 for code in exits.values()):
        write_measurement(work, "instrument-failure", "checker-exit-2")
        return 2
    defect = observed_defect(case, context)
    if defect:
        write_measurement(work, "fail", defect)
        return 1
    if not baseline_green(context):
        write_measurement(work, "fail", "unclassified-domain-failure")
        return 1
    write_measurement(work, "pass", "none")
    return 0


def latest_owner_decision(work: Path) -> dict:
    """Load the effective latest production-exclusions row from the copied ledger."""
    path = work_path(work, "cell/state/owner-decisions.jsonl")
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    matches = [row for row in rows if row.get("name") == "production-exclusions"]
    return matches[-1] if matches else {"status": "missing", "covers": []}


def parser() -> argparse.ArgumentParser:
    """Construct the explicit mutation/checker command interface."""
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    for name in ("mutate", "check"):
        command = commands.add_parser(name)
        command.add_argument("--work", required=True, type=Path)
        command.add_argument("--kind" if name == "mutate" else "--case", required=True, choices=CASES)
    derived = commands.add_parser("derived-worker")
    derived.add_argument("--work", required=True, type=Path)
    return root


def main(argv: list[str] | None = None) -> int:
    """Apply one mutation or measure one case without ever using a shell."""
    args = parser().parse_args(argv)
    try:
        if args.command == "mutate":
            apply_mutation(args.work, args.kind)
            return 0
        if args.command == "check":
            return run_case(args.work, args.case)
        return derived_domains(args.work)
    except (MutationError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"domain mutation tool-failure: {exc}", file=sys.stderr)
        if args.command == "check":
            write_measurement(args.work, "instrument-failure", "checker-exception")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
