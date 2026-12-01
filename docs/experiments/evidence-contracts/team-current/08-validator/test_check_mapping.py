"""Behavioral tests for complete mapping verification and provenance gates."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess

import pytest

import check_inventory
import check_mapping
import content_identity


ROOT_COMMIT = "a" * 40
OTHER_HEAD = "b" * 40


def evidence_record(evidence_id: str = "evidence:itp:test") -> check_mapping.EvidenceRecord:
    """Create one valid HEAD-backed citation for the itp fixture."""
    return check_mapping.EvidenceRecord(
        evidence_id=evidence_id,
        library_id="itp",
        checkout="itp",
        root_commit=ROOT_COMMIT,
        citation="Fontes/example.c:2",
        symbol="expected_symbol",
        source_kind="code-source",
    )


def completed(stdout: bytes = b"", stderr: bytes = b"", returncode: int = 0) -> subprocess.CompletedProcess:
    """Build a subprocess boundary result for a source-reader fixture."""
    return subprocess.CompletedProcess([], returncode, stdout, stderr)


def fake_git_runner(
    head: str,
    files: dict[str, bytes],
) -> check_mapping.CommandRunner:
    """Simulate rev-parse/show without changing or requiring a Git checkout."""
    def runner(argv: list[str]) -> subprocess.CompletedProcess:
        if argv[-2:] == ["rev-parse", "HEAD"]:
            return completed(f"{head}\n".encode())
        if argv[-2] == "show":
            relative_path = argv[-1].split(":", 1)[1]
            if relative_path not in files:
                return completed(stderr=b"not in HEAD", returncode=128)
            return completed(files[relative_path])
        return completed(stderr=b"unexpected command", returncode=2)
    return runner


def test_head_evidence_is_resolved_without_reading_dirty_worktree(tmp_path: Path) -> None:
    """A poisoned worktree cannot change an immutable HEAD citation."""
    checkout = tmp_path / "itp" / "Fontes"
    checkout.mkdir(parents=True)
    (checkout / "example.c").write_text("wrong working content\n", encoding="utf-8")
    head = check_mapping.DECLARED_HEADS["itp"]
    files = {"Fontes/example.c": b"first\nexpected_symbol(value);\n"}
    reader = check_mapping.SourceReader(tmp_path, fake_git_runner(head, files))

    source, error = reader.read_evidence(evidence_record())

    assert error == ""
    assert source is not None
    assert source.text == "first\nexpected_symbol(value);\n"
    assert check_mapping.validate_citation(evidence_record(), source) == ""


def test_stale_checkout_fails_even_when_declared_git_object_exists(tmp_path: Path) -> None:
    """A different current HEAD marks every citation stale, never green."""
    files = {"Fontes/example.c": b"first\nexpected_symbol(value);\n"}
    reader = check_mapping.SourceReader(tmp_path, fake_git_runner(OTHER_HEAD, files))

    source, error = reader.read_evidence(evidence_record())

    assert source is None
    assert "stale/wrong checkout 'itp'" in error


def test_missing_head_object_never_falls_back_to_worktree(tmp_path: Path) -> None:
    """A matching on-disk file cannot substitute for evidence absent from HEAD."""
    checkout = tmp_path / "itp" / "Fontes"
    checkout.mkdir(parents=True)
    (checkout / "example.c").write_text("first\nexpected_symbol(value);\n", encoding="utf-8")
    head = check_mapping.DECLARED_HEADS["itp"]
    reader = check_mapping.SourceReader(tmp_path, fake_git_runner(head, {}))

    source, error = reader.read_evidence(evidence_record())

    assert source is None
    assert "cannot read" in error
    assert "not in HEAD" in error


def test_declared_working_tree_evidence_uses_only_its_exception(tmp_path: Path) -> None:
    """The single explicit tupi working-tree citation reads the declared file."""
    checkout = tmp_path / "tupi" / "Fontes"
    checkout.mkdir(parents=True)
    (checkout / "example.c").write_text("first\nexpected_symbol(value);\n", encoding="utf-8")
    head = check_mapping.DECLARED_HEADS["tupi"]
    reader = check_mapping.SourceReader(tmp_path, fake_git_runner(head, {}))
    record = evidence_record(next(iter(check_mapping.WORKING_EVIDENCE_IDS)))
    record.checkout = "tupi"

    source, error = reader.read_evidence(record)

    assert error == ""
    assert source is not None
    assert source.mode == "working"
    assert source.revision == head
    assert check_mapping.validate_citation(record, source) == ""


def test_symbol_is_accepted_in_context_but_rejected_outside_region() -> None:
    """The source region supports a function header and rejects remote matches."""
    lines = ["expected_symbol(value);"] + ["body"] * 65
    nearby = "\n".join(lines[:24] + ["cited"] + lines[24:])
    remote = "\n".join(lines)
    record = evidence_record()
    record.citation = "Fontes/example.c:25"
    source = check_mapping.SourceText(nearby, "a" * 64, "head", "itp", "b" * 40, "Fontes/example.c")

    assert check_mapping.validate_citation(record, source) == ""
    record.citation = "Fontes/example.c:66"
    remote_source = check_mapping.SourceText(remote, "a" * 64, "head", "itp", "b" * 40, "Fontes/example.c")
    assert "absent from the cited source region" in check_mapping.validate_citation(record, remote_source)


def test_latin1_source_comments_do_not_make_ascii_citation_unreadable() -> None:
    """Legacy source encoding does not invalidate an otherwise exact citation."""
    data = "// comentario \xe7\nfirst\nexpected_symbol(value);\n".encode("latin-1")
    record = evidence_record()
    record.citation = "Fontes/example.c:3"
    source = check_mapping.SourceText(
        check_mapping.decode_source(data),
        check_mapping.source_digest(data),
        "head", "itp", "b" * 40, "Fontes/example.c",
    )

    assert check_mapping.validate_citation(record, source) == ""
    assert check_mapping.source_digest(data) == content_identity.content_digest_bytes(data)


def test_source_snapshots_declare_the_canonical_digest_policy() -> None:
    """Every emitted source identity declares how its digest was measured."""
    data = "// comentario \xe7\nexpected_symbol(value);\n".encode("latin-1")
    source = check_mapping.SourceText(
        check_mapping.decode_source(data), check_mapping.source_digest(data),
        "head", "itp", "b" * 40, "Fontes/example.c",
    )
    report = check_mapping.MappingReport()
    report.snapshots["itp:Fontes/example.c"] = source

    payload = check_mapping.source_snapshot_payload(report)

    assert payload["contract_version"] == "2"
    assert payload["sources"] == [{
        "checkout": "itp", "revision": "b" * 40, "mode": "head",
        "path": "Fontes/example.c", "sha256": content_identity.content_digest_bytes(data),
        "digest_policy": content_identity.CONTENT_IDENTITY_POLICY,
    }]


def test_out_of_range_line_is_a_failed_citation() -> None:
    """A line outside the actual source cannot resolve as verified."""
    source = check_mapping.SourceText("one line\n", "a" * 64, "head", "itp", "b" * 40, "Fontes/example.c")
    record = evidence_record()
    record.citation = "Fontes/example.c:2"

    assert "outside" in check_mapping.validate_citation(record, source)


def test_markdown_catalog_supports_checkout_column_and_ignores_namespace_prose() -> None:
    """Guide tables resolve full rows while evidence:* prose creates no fake id."""
    text = """Root commit comum: teste.
| Evidence ID | Checkout | Citation | Symbol | Source kind |
| --- | --- | --- | --- | --- |
| `evidence:geovation:ent:entry` | ent_geovation | `Fontes/a.c:1` | `run` | code-source |
Referência textual `evidence:geovation:*` sem id.
"""
    records = check_mapping.parse_markdown_catalog(text, "shared", ROOT_COMMIT, "other", "guide")
    prose_ids = set(check_mapping.EVIDENCE_ID.findall(text))

    assert len(records) == 1
    assert records[0].checkout == "ent_geovation"
    assert records[0].citation == "Fontes/a.c:1"
    assert "evidence:geovation:" not in prose_ids


def test_unknown_evidence_reference_fails_claim_without_fake_zero() -> None:
    """An unresolved evidence id counts as a failed claim, not as no work."""
    report = check_mapping.MappingReport()
    check_mapping.add_claim(report, "library-maps", "itp", "claim:itp:one", ["evidence:itp:absent"])

    check_mapping.resolve_claims(report)

    assert report.claims[0]["resolution"] == "failed"
    assert report.citation_stats["itp"]["unknown_references"] == 1
    assert len(report.findings) == 1


def inventory_fixture() -> dict:
    """Create one eligible library whose map exists but whose status is pending."""
    return {"projects": [{
        "library_id": "itp", "root_commit": ROOT_COMMIT, "eligibility": "eligible",
        "coverage_status": "pending", "map_path": "bibliotecas/itp.map.json",
        "checkouts": [{"path": "itp", "selected": True}], "evidence": [],
    }]}


def test_real_map_does_not_account_coverage_while_inventory_status_is_stale(tmp_path: Path) -> None:
    """Coverage requires a valid mapped status, not merely a map-looking file."""
    report = check_mapping.MappingReport()
    maps = {"itp": {"root_commit": ROOT_COMMIT}}

    check_mapping.measure_coverage(report, inventory_fixture(), maps, tmp_path, {"itp"}, {})

    assert report.coverage["mapped_total"] == 1
    assert report.coverage["accounted_total"] == 0
    assert report.coverage["unexplained_total"] == 1
    assert check_mapping.gate_result("d-coverage", report) == "fail"


def test_mapped_inventory_covers_real_eligible_map(tmp_path: Path) -> None:
    """A real map with matching identity/status is fully accounted."""
    report = check_mapping.MappingReport()
    inventory = inventory_fixture()
    inventory["projects"][0]["coverage_status"] = "mapped"

    check_mapping.measure_coverage(
        report, inventory, {"itp": {"root_commit": ROOT_COMMIT}}, tmp_path, {"itp"}, {},
    )

    assert report.coverage["accounted_total"] == 1
    assert check_mapping.gate_result("d-coverage", report) == "pass"


def test_schema_unknown_field_is_counted_as_invalid_document(tmp_path: Path) -> None:
    """Closed schemas reject unknown fields without normalizing the input."""
    schema_path = tmp_path / "schema.json"
    schema_path.write_text(json.dumps({"type": "object", "additionalProperties": False, "properties": {}}))
    document_path = tmp_path / "document.json"
    document_path.write_text('{"unexpected": true}')
    report = check_mapping.MappingReport()
    spec = check_mapping.DocumentSpec("library-maps", document_path, schema_path, "itp")

    check_mapping.validate_schema_documents(report, [spec], check_inventory.load_cell_validator())

    assert report.schema_invalid_documents == 1
    assert report.schema_unknown_fields == 1
    assert check_mapping.gate_result("d-schema-validation", report) == "fail"


def test_catalog_projection_missing_map_apis_is_not_reported_as_coverage_zero(tmp_path: Path) -> None:
    """Projection completeness catches missing APIs independently of map coverage."""
    report = check_mapping.MappingReport()
    map_api = {"api_id": "one", "symbol": "run", "kind": "function",
               "signature": "void run(void)", "binding": "C", "evidence_refs": []}
    maps = {"itp": {"public_apis": [map_api], "modules": []}}

    check_mapping.check_api_projection(report, maps, {"apis": []})

    assert report.relation_errors == 1
    assert "1 map public APIs are absent" in report.findings[-1].message


def provenance_projection_fixture() -> tuple[check_mapping.MappingReport, dict, dict]:
    """Create one evidence-backed v2 map/catalog projection pair."""
    reference = "evidence:itp:run"
    map_api = {"api_id": "function-run", "symbol": "run", "kind": "function",
               "signature": "void run(void)", "binding": "C", "evidence_refs": [reference]}
    maps = {"itp": {
        "contract_version": "2", "version": "v2", "library_id": "itp",
        "provenance": {"head": 1, "working_delta": 0, "total": 1},
        "public_apis": [map_api], "modules": [{"module_id": "core"}],
    }}
    catalog = {
        "contract_version": "2", "version": "v2",
        "provenance": {"head": 1, "working_delta": 0, "total": 1},
        "targets": [{"library_id": "itp", "provenance": {"head": 1, "working_delta": 0, "total": 1}}],
        "apis": [{"api_key": "itp:function-run", "library_id": "itp", "module_id": "core",
                  "symbol": "run", "kind": "function", "signature": "void run(void)",
                  "export_surface": "installed-header", "bindings": ["C"], "evidence_refs": [reference]}],
    }
    report = check_mapping.MappingReport()
    record = evidence_record(reference)
    record.revision = ROOT_COMMIT
    record.mode = "head"
    report.evidence[reference] = record
    return report, maps, catalog


def test_checker_recomputes_target_and_global_api_metrics() -> None:
    """A valid v2 projection has no silhouette-only or evidence-free totals."""
    report, maps, catalog = provenance_projection_fixture()

    check_mapping.check_api_projection(report, maps, catalog)

    assert report.relation_errors == 0


def test_checker_rejects_altered_summary_even_when_rows_are_unchanged() -> None:
    """Editing only a metric cannot bypass the evidence-backed recomputation."""
    report, maps, catalog = provenance_projection_fixture()
    catalog["provenance"]["head"] = -1
    catalog["targets"][0]["provenance"]["total"] = 2
    maps["itp"]["provenance"]["head"] = 0

    check_mapping.check_api_projection(report, maps, catalog)

    assert report.relation_errors >= 3
    assert any("provenance.head diverges" in finding.message for finding in report.findings)


def test_emitted_result_set_is_exactly_the_three_assigned_gates(tmp_path: Path) -> None:
    """The verifier never fabricates dependency/diagram/review result files."""
    report = check_mapping.MappingReport()
    report.coverage = {"eligible_total": 0, "accounted_total": 0, "mapped_total": 0,
                       "owner_excluded_total": 0, "unexplained_total": 0,
                       "incomplete_package_total": 0, "invalid_owner_excluded_total": 0,
                       "not_library_total": 0, "pending_total": 0}
    input_path = tmp_path / "input.json"
    input_path.write_text("{}\n")
    report.input_files["d-citation-resolution"].add(input_path)
    report.input_files["d-schema-validation"].add(input_path)
    report.input_files["d-coverage"].add(input_path)
    evidence_dir = tmp_path / "evidencias"
    evidence_dir.mkdir()
    for name in ("evidence-report.json", "README.md", "source-snapshots.json"):
        (evidence_dir / name).write_text("{}\n" if name.endswith(".json") else "evidence\n")

    check_mapping.write_domain_results(report, tmp_path, True, check_inventory.load_cell_validator())

    names = sorted(path.name for path in (tmp_path / "checks").glob("*.json"))
    assert names == ["citation-resolution.json", "coverage.json", "schema-validation.json"]
    for name in names:
        result = json.loads((tmp_path / "checks" / name).read_text(encoding="utf-8"))
        assert result["format_version"] == "2"
        assert "contract_version" not in result
        assert any(item["path"].endswith("05-contracts/domain-assertions.json")
                   for item in result["inputs"])


def test_open_note_merge_preserves_existing_notes_and_is_idempotent(tmp_path: Path) -> None:
    """Measured defects become one stable open note without duplicate appends."""
    notes_path = tmp_path / "open-notes.json"
    existing = {"target_artifact": "cell-brief", "severity": "low", "text": "keep",
                "origin": "other", "evidence": "existing", "round": 1}
    notes_path.write_text(json.dumps([existing]))
    report = check_mapping.MappingReport()
    report.fail("d-coverage", "library-inventory", "itp", "pending status")
    new_notes = check_mapping.notes_from_findings(report)

    check_mapping.merge_notes(notes_path, new_notes)
    check_mapping.merge_notes(notes_path, new_notes)

    merged = json.loads(notes_path.read_text())
    assert merged[0] == existing
    assert len(merged) == 2
    assert merged[1]["target_artifact"] == "library-inventory"


def test_note_status_ledger_tracks_new_notes_once_with_valid_chain(tmp_path: Path) -> None:
    """New open notes receive append-only, reproducible status lines."""
    notes_path = tmp_path / "open-notes.json"
    status_path = tmp_path / "notes-status.jsonl"
    note = {"target_artifact": "library-maps", "severity": "high", "text": "repair evidence",
            "origin": "test", "evidence": "one failure", "round": "v1"}
    notes_path.write_text(json.dumps([note]))

    check_mapping.sync_note_statuses(notes_path, status_path)
    check_mapping.sync_note_statuses(notes_path, status_path)

    lines = status_path.read_text().splitlines()
    assert len(lines) == 1
    entry = json.loads(lines[0])
    assert entry["ref"] == "notes:1"
    assert entry["status"] == "open"
    assert entry["prev"] == check_mapping.ledger_digest([])
    validator = check_inventory.load_cell_validator()
    assert validator.chain_hits(lines, [entry], legacy=0) == []


def dependency_handoff_payload() -> dict:
    """Return an empty but valid v2 JSON handoff for graph-loading tests."""
    return {
        "contract_version": "2",
        "version": "v2",
        "handoff_id": "pyitp-dependency-evidence",
        "producer": "dependency-analyst",
        "owner": "dependency-analyst",
        "library_id": "pyitp",
        "mapper_catalog": "evidencias/catalogs/pyitp.mapper-evidence-catalog.json",
        "origin": {
            "kind": "checkout", "library_id": "pyitp", "checkout": "pyitp",
            "root_commit": ROOT_COMMIT,
        },
        "records": [],
    }


def dependency_graph_payload() -> dict:
    """Return project/external nodes without fabricating an external root commit."""
    return {
        "nodes": [
            {"node_id": "pyitp", "identity": {
                "kind": "project", "project_id": "pyitp", "library_id": "pyitp",
                "root_commit": "d" * 40,
            }, "fan_in": 0, "fan_out": 0, "evidence_refs": []},
            {"node_id": "external:numpy", "identity": {
                "kind": "external_package", "package_id": "numpy",
                "package_version": "unknown", "version_evidence": "unknown",
            }, "fan_in": 0, "fan_out": 0, "evidence_refs": []},
        ],
        "edges": [],
    }


def dependency_paths(tmp_path: Path) -> tuple[Path, Path]:
    """Write one graph and its v2 JSON handoff, returning both paths."""
    graph_path = tmp_path / "dependency-graph.json"
    graph_path.write_text(json.dumps(dependency_graph_payload()), encoding="utf-8")
    handoff_path = tmp_path / "pyitp.dependency-evidence.json"
    handoff_path.write_text(json.dumps(dependency_handoff_payload()), encoding="utf-8")
    return graph_path, handoff_path


def test_dependency_inputs_use_project_and_external_discriminated_identities(tmp_path: Path) -> None:
    """External package nodes need package_id, while project claims use library_id."""
    graph_path, handoff_path = dependency_paths(tmp_path)
    report = check_mapping.MappingReport()

    check_mapping.gather_dependency_inputs(report, graph_path, [handoff_path])

    assert [claim["library_id"] for claim in report.claims] == ["pyitp", "numpy"]
    assert all("root_commit" not in claim for claim in report.claims)
    assert handoff_path in report.input_files["d-citation-resolution"]


def test_handoff_record_carries_origin_and_schema_domain_inputs(tmp_path: Path) -> None:
    """Each resolved evidence row retains dependency ownership and measured source metadata."""
    graph_path, handoff_path = dependency_paths(tmp_path)
    handoff = dependency_handoff_payload()
    handoff["records"] = [{
        "evidence_id": "evidence:dependency:pyitp:pyitp.py:1:numpy",
        "citation": "pyitp.py:1", "symbol": "import numpy as np", "source_kind": "code-source",
        "revision": ROOT_COMMIT, "mode": "head", "sha256": "c" * 64,
        "digest_policy": content_identity.CONTENT_IDENTITY_POLICY, "scope": "external",
        "consumer": "pyitp", "provider": "external:numpy", "kind": "import",
        "classification": "extra", "classification_reason": "Measured static import.",
        "consumers": ["pyitp->external:numpy:import"], "unused_reason": None,
    }]
    graph = dependency_graph_payload()
    graph["edges"] = [{
        "edge_id": "pyitp->external:numpy:import", "consumer": "pyitp",
        "provider": "external:numpy", "kind": "import", "scope": "external",
        "evidence_refs": ["evidence:dependency:pyitp:pyitp.py:1:numpy"],
    }]
    graph_path.write_text(json.dumps(graph), encoding="utf-8")
    handoff_path.write_text(json.dumps(handoff), encoding="utf-8")
    report = check_mapping.MappingReport()
    report.inventory_roots = {"pyitp": ROOT_COMMIT}

    check_mapping.gather_dependency_inputs(report, graph_path, [handoff_path])

    record = report.evidence["evidence:dependency:pyitp:pyitp.py:1:numpy"]
    assert record.origin == "dependency-analyst"
    assert record.root_commit == ROOT_COMMIT and record.checkout == "pyitp"
    assert record.source_kind == "code-source"
    assert (check_mapping.CONTRACTS_ROOT / "evidence-handoff.schema.json") in report.input_files[
        "d-citation-resolution"
    ]


def test_handoff_digest_mismatch_is_named_during_source_validation() -> None:
    """The declared canonical digest must match the source bytes actually read."""
    record = evidence_record()
    record.sha256 = "0" * 64
    source = check_mapping.SourceText(
        text="first\nexpected_symbol(value);\n", sha256="c" * 64, mode="head",
        checkout="itp", revision=ROOT_COMMIT, relative_path="Fontes/example.c",
    )

    error = check_mapping.validate_citation(record, source)

    assert "sha256" in error and record.evidence_id in error


def test_lateral_python_dependency_data_is_not_a_json_fallback(tmp_path: Path) -> None:
    """The former executable auxiliary module is never imported as a fallback."""
    graph_path, _handoff_path = dependency_paths(tmp_path)
    python_path = tmp_path / "dependency_graph_data.py"
    python_path.write_text("raise RuntimeError('must not execute')\n", encoding="utf-8")
    report = check_mapping.MappingReport()

    check_mapping.gather_dependency_inputs(report, graph_path, [python_path])

    assert report.claims == []
    assert report.evidence == {}
    assert any(finding.artifact == "dependency-evidence-handoffs" for finding in report.findings)


def test_evidence_readme_references_handoff_and_original_mapper_catalog(tmp_path: Path) -> None:
    """Generated evidence documentation points to both sides of the JSON boundary."""
    graph_path, handoff_path = dependency_paths(tmp_path)
    report = check_mapping.MappingReport()
    check_mapping.gather_dependency_inputs(report, graph_path, [handoff_path])

    text = check_mapping.evidence_guide_text(report)

    assert "../handoffs/pyitp.dependency-evidence.json" in text
    assert "../evidencias/catalogs/pyitp.mapper-evidence-catalog.json" in text


def test_dependency_records_do_not_pollute_map_root_catalog_comparison() -> None:
    """Dependency evidence may share a library without being added to its map refs."""
    report = check_mapping.MappingReport()
    payload = {"layers": [], "modules": [], "public_apis": [], "states": [], "coupling": [],
               "evidence_refs": ["evidence:itp:map"]}
    record = evidence_record("evidence:itp:map")
    report.evidence[record.evidence_id] = record
    added = evidence_record("evidence:dependency:itp:added")
    added.origin = "dependency-analyst"
    report.evidence[added.evidence_id] = added
    maps = {"itp": payload}

    check_mapping.gather_map_claims(report, maps, {"itp": Path("itp.map.json")}, Path("/unused"))

    assert report.findings == []


def test_namespace_prose_is_not_an_evidence_reference() -> None:
    """Wildcard documentation produces neither fake ids nor false unreferenced claims."""
    text = "`evidence:xtplib_c:*` e `evidence:geovation:*`, mas `evidence:itp:real`."
    assert check_mapping.evidence_ids_in_text(text) == {"evidence:itp:real"}


def note_closure_fixture(tmp_path: Path) -> tuple[Path, Path, Path]:
    """Create the open notes:1 ledger and a valid Geovation guide."""
    guide = tmp_path / "geovation.md"
    guide.write_text("uses `evidence:geovation:ent:entry` only\n")
    notes_path = tmp_path / "open-notes.json"
    original = [{"target_artifact": "library-map-guides", "text": "failure for ent_geovation_sai_geovation"}]
    notes_path.write_text(json.dumps(original))
    status_path = tmp_path / "notes-status.jsonl"
    entry = {"ref": "notes:1", "status": "open", "summary": "open", "prev": check_mapping.ledger_digest([])}
    status_path.write_text(json.dumps(entry) + "\n")
    return guide, notes_path, status_path


def test_note_one_closes_by_append_only_after_independent_geovation_check(tmp_path: Path) -> None:
    """The repaired Geovation reference closes once without editing prior state."""
    guide, notes_path, status_path = note_closure_fixture(tmp_path)
    notes_before = notes_path.read_bytes()
    first_line = status_path.read_text()

    outcome = check_mapping.close_first_note_if_resolved(
        check_mapping.MappingReport(), guide, notes_path, status_path,
    )

    assert outcome == "fixed"
    assert notes_path.read_bytes() == notes_before
    assert status_path.read_text().startswith(first_line)
    assert check_mapping.close_first_note_if_resolved(
        check_mapping.MappingReport(), guide, notes_path, status_path,
    ) == "already-fixed"
    lines = status_path.read_text().splitlines()
    validator = check_inventory.load_cell_validator()
    assert validator.chain_hits(lines, [json.loads(line) for line in lines], legacy=0) == []


def test_note_one_stays_open_when_abbreviation_or_newline_evidence_remains(tmp_path: Path) -> None:
    """A namespace abbreviation is not upgraded to a resolved Geovation citation."""
    guide, notes_path, status_path = note_closure_fixture(tmp_path)
    guide.write_text("bad `evidence:geovation` remains\n")
    before = status_path.read_bytes()

    outcome = check_mapping.close_first_note_if_resolved(
        check_mapping.MappingReport(), guide, notes_path, status_path,
    )

    assert outcome.startswith("open:")
    assert status_path.read_bytes() == before


def test_manifest_hash_drift_and_declared_stale_entries_stay_visible(tmp_path: Path) -> None:
    """Integration drift is disclosed without becoming an unknown schema field."""
    output = tmp_path / "out.json"
    output.write_text("changed\n")
    validator = check_inventory.load_cell_validator()
    entries = [
        {"path": "out.json", "status": "current", "inputs": [], "output_sha256": "0" * 64},
        {"path": "out.json", "status": "stale", "inputs": [], "output_sha256": "0" * 64},
        {"path": "missing.json", "status": "pending", "inputs": [], "output_sha256": None},
    ]
    manifest_path = tmp_path / "assembly-manifest.json"
    manifest_path.write_text(json.dumps({"entries": entries}))
    report = check_mapping.MappingReport()

    check_mapping.measure_manifest(report, manifest_path, tmp_path, validator)

    assert report.manifest["stale"] == 1
    assert report.manifest["pending"] == 1
    assert len(report.manifest["false_current_mismatches"]) == 1
    assert report.relation_errors == 0
    assert report.findings == []


def test_schema_result_does_not_claim_unmeasured_artifact_graph_input(tmp_path: Path) -> None:
    """Artifact-map perturbations must not make schema-only results falsely stale."""
    report = check_mapping.MappingReport()

    common = check_mapping.common_inputs(report, tmp_path)

    assert check_mapping.CELL_ROOT / "03-artifacts.json" not in common["d-schema-validation"]


def test_claim_payload_stays_inside_evidence_report_schema() -> None:
    """Internal library attribution never leaks as an unknown contract field."""
    report = check_mapping.MappingReport()
    check_mapping.add_claim(report, "library-maps", "itp", "claim:itp:one", ["evidence:itp:known"])
    record = evidence_record("evidence:itp:known")
    record.resolution = "verified"
    report.evidence[record.evidence_id] = record
    check_mapping.resolve_claims(report)

    payload = check_mapping.evidence_report_payload(report)
    schema = json.loads((check_mapping.CONTRACTS_ROOT / "evidence-report.schema.json").read_text())
    errors = check_inventory.load_cell_validator().validate_data_text(
        json.dumps(payload), schema, "evidence-report.json",
    )

    assert errors == []
    assert payload["summary"]["failed"] == 0
    assert payload["summary"]["verified"] == 1
