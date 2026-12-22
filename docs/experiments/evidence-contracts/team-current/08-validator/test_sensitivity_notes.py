"""Regression tests for the dynamic untracked-note sensitivity mutant."""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

import perturbation_set
import pytest
import sensitivity
import validator


def build_report(rows: list[tuple[str, str, str]],
                 notes: list[tuple[str, str, str, str]] | None = None) -> str:
    """Build a minimal validator report with measurement and note rows."""
    lines = ["# Validator report", "", "## Measurements", "",
             "| Document | Gate | Magnitude | Limit | Result |",
             "| --- | --- | --- | --- | --- |"]
    for document, gate, result in rows:
        lines.append(f"| `{document}` | `{gate}` | 1 | 0 | {result} |")
    lines += ["", "## Notes", "", "| Target | Severity | Text | Evidence |",
              "| --- | --- | --- | --- |"]
    for target, severity, text, evidence in notes or []:
        lines.append(f"| `{target}` | {severity} | {text} | `{evidence}` |")
    return "\n".join(lines) + "\n"


def test_untracked_state_uses_first_ref_beyond_actual_notes(tmp_path: Path) -> None:
    """An existing notes:1 no longer makes the mutant a false negative."""
    notes_path = tmp_path / "open-notes.json"
    notes_path.write_text(json.dumps([{"text": "actual note"}]))
    existing = {"ref": "notes:1", "status": "open", "summary": "tracked", "prev": validator.chain_prev([], 0)}
    ledger = json.dumps(existing)

    mutated = sensitivity.untracked_note_state(ledger + "\n", notes_path)

    lines = mutated.splitlines()
    injected = json.loads(lines[-1])
    assert injected["ref"] == "notes:2"
    assert injected["prev"] == validator.chain_prev(lines, 1)
    assert validator.chain_hits(lines, [json.loads(line) for line in lines], legacy=0) == []


def test_schema_mutant_does_not_stale_other_domain_results(tmp_path: Path) -> None:
    """The schema mutation targets an unused contract, not a dependency input."""
    perturbations = json.loads((Path(__file__).parent / "perturbations.json").read_text())
    mutant = next(item for item in perturbations if item["name"] == "schema-version broken")
    assert mutant["document"] == "05-contracts/acceptance-record.schema.json"
    assert mutant["gate"] == "p-contract-shape"
    assert mutant["old"] == '"contract_version": "1"'
    assert mutant["new"] == '"contract_version": "3"'


def test_external_domain_inputs_are_mirrored_into_the_sandbox(tmp_path: Path) -> None:
    """A PASS domain result does not become stale merely because its source is external."""
    material = tmp_path / "material"
    folder = material / "cell"
    folder.mkdir(parents=True)
    source = tmp_path / "external" / "source.c"
    source.parent.mkdir()
    source.write_text("int evidence(void) { return 1; }\n")
    relative = "../../external/source.c"
    result = {"inputs": [{"path": relative, "sha256": "0" * 64}]}
    (folder / "citation.json").write_text(json.dumps(result))
    layout = {"domain-results": ["citation.json"]}
    sandbox = tmp_path / "run"
    copy = sandbox / "copy" / "cell"
    copy.mkdir(parents=True)
    (copy / "citation.json").write_text(json.dumps(result))

    sensitivity.copy_external_domain_inputs(folder, layout, material, sandbox, copy)

    result = json.loads((copy / "citation.json").read_text())
    copied = (copy / result["inputs"][0]["path"]).resolve()
    assert copied.is_relative_to(sandbox)
    assert copied.read_text() == source.read_text()
    assert copied != source


def test_untracked_state_keeps_the_two_note_gates_specific(tmp_path: Path) -> None:
    """The injected JSON satisfies p-contract-shape and fails only p-notes."""
    notes_path = tmp_path / "open-notes.json"
    notes_path.write_text("[]")
    contract_path = Path(__file__).parents[1] / "05-contracts" / "notes-status.schema.json"
    contract = json.loads(contract_path.read_text())

    mutated = sensitivity.untracked_note_state("", notes_path)

    lines = mutated.splitlines()
    entry = json.loads(lines[0])
    assert entry["ref"] == "notes:1"
    assert entry["prev"] == validator.chain_prev([], 0)
    assert validator.validate_data_text(lines[0], contract, "notes-status.jsonl") == []
    assert validator.chain_hits(lines, [entry], legacy=0) == []


def test_cell_perturbations_keep_original_prefix_and_exact_cross_row() -> None:
    """Original 32 names stay first; the untracked-note coupling is exact."""
    current = json.loads((Path(__file__).parent / "perturbations.json").read_text())
    original = json.loads((
        Path(__file__).parent / "domain-fixtures" / "valid" / "cell" / "08-validator"
        / "perturbations.json"
    ).read_text())
    untracked = next(item for item in current if item["name"] == "untracked-note-state inserted")

    assert [item["name"] for item in current[:32]] == [item["name"] for item in original]
    assert len(current) >= 48
    assert all("also" not in item for item in current)
    assert untracked["expected_cross_row"] == {
        "document": "../mapeamento/v2/checks/review-findings.json",
        "gate": "d-review-findings",
        "reason": ("stale domain result: input `state/notes-status.jsonl` changed since the "
                   "result was written (sha256 mismatch) \u2014 re-run the gate"),
    }


def test_load_perturbations_accepts_typed_cross_row_and_finding(tmp_path: Path) -> None:
    """A valid typed cross-row object and target finding load unchanged."""
    entry = {
        "name": "typed mutation",
        "document": "doc.md",
        "old": "old text",
        "new": "new text",
        "gate": "p-references",
        "expected_finding": "exact finding",
        "expected_cross_row": {"document": "other.md", "gate": "p-other", "reason": "exact reason"},
    }
    path = tmp_path / "perturbations.json"
    path.write_text(json.dumps([entry]), encoding="utf-8")

    perturbations = perturbation_set.load_perturbations(path)

    assert len(perturbations) == 1
    assert perturbations[0].expected_finding == "exact finding"
    assert perturbations[0].expected_cross_row == perturbation_set.ExpectedCrossRow(
        "other.md", "p-other", "exact reason")


@pytest.mark.parametrize(
    ("extra", "message"),
    [
        ({"unexpected": 1}, "unknown keys"),
        ({"expected_finding": 1}, "expected_finding"),
        ({"expected_finding": ""}, "expected_finding"),
        ({"expected_cross_row": None}, "expected_cross_row"),
        ({"expected_cross_row": "nope"}, "expected_cross_row"),
        ({"expected_cross_row": {"document": "a.md", "gate": "p-x"}}, "missing keys"),
        ({"expected_cross_row": {"document": "", "gate": "p-x", "reason": "r"}}, "document"),
        ({"expected_cross_row": {"document": "a.md", "gate": 1, "reason": "r"}}, "gate"),
        ({"also": "p-x", "expected_cross_row": {"document": "a.md", "gate": "p-x",
                                                "reason": "r"}}, "cannot be combined"),
    ],
)
def test_load_perturbations_rejects_malformed_typed_fields(tmp_path: Path, extra: dict,
                                                           message: str) -> None:
    """Malformed new fields are rejected with a typed data error."""
    entry = {"name": "valid name", "document": "doc.md", "old": "a", "new": "b", "gate": "p-x"}
    entry.update(extra)
    path = tmp_path / "perturbations.json"
    path.write_text(json.dumps([entry]), encoding="utf-8")

    with pytest.raises(perturbation_set.PerturbationDataError, match=message):
        perturbation_set.load_perturbations(path)


def test_report_notes_parses_exact_rows_with_backticks_and_em_dash() -> None:
    """Notes parsing preserves backticks, the em dash and the evidence cell."""
    text = "p-ref: `a` \u2014 b"
    report = build_report([("doc.md", "p-ref", "pass")],
                          [("cell-target", "high", text, "doc.md")])

    notes = sensitivity.report_notes(report)

    assert notes == (sensitivity.ReportNote("cell-target", "high", text, "doc.md"),)
    assert sensitivity.expected_finding_observed(notes, "doc.md", "p-ref", "`a` \u2014 b")
    assert not sensitivity.expected_finding_observed(notes, "other.md", "p-ref", "`a` \u2014 b")
    assert not sensitivity.expected_finding_observed(notes, "doc.md", "p-other", "`a` \u2014 b")
    assert not sensitivity.expected_finding_observed(notes, "doc.md", "p-ref", "a — b")
    annex = report + "\n## Annex\n\n| `cell-two` | high | p-ref: annex row | `doc.md` |\n"
    assert sensitivity.report_notes(annex) == notes


def test_expected_cross_row_observed_requires_exact_move_and_note() -> None:
    """Only the exact declared secondary move and note are accepted."""
    cross = perturbation_set.ExpectedCrossRow("other.md", "p-other", "exact reason")
    pert = perturbation_set.Perturbation("cross", "doc.md", "a", "b", "p-ref",
                                        expected_cross_row=cross)
    baseline = {("doc.md", "p-ref"): frozenset({"pass"}),
                ("other.md", "p-other"): frozenset({"pass"})}
    perturbed = {("doc.md", "p-ref"): frozenset({"fail"}),
                 ("other.md", "p-other"): frozenset({"fail"})}
    exact = (sensitivity.ReportNote("cell", "high", "p-other: exact reason", "other.md"),)

    assert sensitivity.expected_cross_row_observed(baseline, perturbed, pert, exact)
    wrong = (sensitivity.ReportNote("cell", "high", "p-other: other reason", "other.md"),)
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, pert, wrong)
    missing = (sensitivity.ReportNote("cell", "high", "p-other: exact reason", "elsewhere.md"),)
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, pert, missing)
    failing = {**baseline, ("other.md", "p-other"): frozenset({"fail"})}
    assert not sensitivity.expected_cross_row_observed(failing, perturbed, pert, exact)
    unchanged = {**perturbed, ("other.md", "p-other"): frozenset({"pass"})}
    assert not sensitivity.expected_cross_row_observed(baseline, unchanged, pert, exact)
    wrong_gate = perturbation_set.Perturbation(
        "cross", "doc.md", "a", "b", "p-ref",
        expected_cross_row=perturbation_set.ExpectedCrossRow("other.md", "p-other-2",
                                                             "exact reason"))
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, wrong_gate, exact)


def test_noisy_rows_suppresses_only_exact_cross_row_and_keeps_extra_noise() -> None:
    """The exact secondary row is suppressed; any extra changed row stays noisy."""
    pert = perturbation_set.Perturbation(
        "cross", "doc.md", "a", "b", "p-ref",
        expected_cross_row=perturbation_set.ExpectedCrossRow("other.md", "p-other",
                                                             "exact reason"))
    baseline = {("doc.md", "p-ref"): frozenset({"pass"}),
                ("other.md", "p-other"): frozenset({"pass"}),
                ("extra.md", "p-extra"): frozenset({"pass"})}
    perturbed = {("doc.md", "p-ref"): frozenset({"fail"}),
                 ("other.md", "p-other"): frozenset({"fail"}),
                 ("extra.md", "p-extra"): frozenset({"fail"})}
    exact = (sensitivity.ReportNote("cell", "high", "p-other: exact reason", "other.md"),)

    assert sensitivity.noisy_rows(baseline, perturbed, pert, exact) == ["`extra.md` `p-extra`"]
    wrong = (sensitivity.ReportNote("cell", "high", "p-other: wrong reason", "other.md"),)
    assert sensitivity.noisy_rows(baseline, perturbed, pert, wrong) == [
        "`extra.md` `p-extra`", "`other.md` `p-other`"]


def test_noisy_rows_keeps_legacy_also_semantics() -> None:
    """Legacy corpus also declarations retain gate-wide suppression."""
    pert = perturbation_set.Perturbation("legacy", "doc.md", "a", "b", "p-ref", also="p-legacy")
    baseline = {("doc.md", "p-ref"): frozenset({"pass"}),
                ("other.md", "p-legacy"): frozenset({"pass"})}
    perturbed = {("doc.md", "p-ref"): frozenset({"fail"}),
                 ("other.md", "p-legacy"): frozenset({"fail"})}

    assert sensitivity.noisy_rows(baseline, perturbed, pert) == []


def test_target_caught_requires_exact_finding_and_passing_baseline() -> None:
    """A generic failure does not count for an expected_finding perturbation."""
    pert = perturbation_set.Perturbation("new", "doc.md", "a", "b", "p-ref",
                                        expected_finding="exact finding")
    baseline = build_report([("doc.md", "p-ref", "pass")])
    exact = build_report([("doc.md", "p-ref", "fail")],
                         [("cell", "high", "p-ref: exact finding", "doc.md")])
    generic = build_report([("doc.md", "p-ref", "fail")],
                           [("cell", "high", "p-ref: other finding", "doc.md")])
    red_baseline = build_report([("doc.md", "p-ref", "fail")])

    assert sensitivity.target_caught(exact, baseline, pert, sensitivity.report_notes(exact))
    assert not sensitivity.target_caught(generic, baseline, pert,
                                         sensitivity.report_notes(generic))
    assert not sensitivity.target_caught(exact, red_baseline, pert,
                                         sensitivity.report_notes(exact))


def test_measure_records_missing_declared_cross_row(monkeypatch: pytest.MonkeyPatch) -> None:
    """An unobserved declared cross row is a missing-cross-row failure."""
    baseline = build_report([("doc.md", "p-ref", "pass"), ("other.md", "p-other", "pass")])
    mutant = build_report([("doc.md", "p-ref", "fail"), ("other.md", "p-other", "pass")],
                          [("cell", "high", "p-ref: exact finding", "doc.md")])
    pert = perturbation_set.Perturbation(
        "cross", "doc.md", "a", "b", "p-ref", expected_finding="exact finding",
        expected_cross_row=perturbation_set.ExpectedCrossRow("other.md", "p-other",
                                                             "secondary reason"))
    monkeypatch.setattr(sensitivity, "run_validator", lambda folder, inputs: baseline)
    monkeypatch.setattr(sensitivity, "inject",
                        lambda folder, root, work, pert_arg, inputs: mutant)

    outcome = sensitivity.measure(Path("."), Path("."), Path("."), sensitivity.Inputs(), (pert,))

    assert outcome.caught == 1
    assert outcome.cross_row_declared == [("cross", "`other.md` `p-other`")]
    assert outcome.cross_row_missing == [("cross", "`other.md` `p-other`")]
    assert not sensitivity.clean_outcome(outcome)


def test_measure_requires_exact_finding_for_new_perturbation(
        monkeypatch: pytest.MonkeyPatch) -> None:
    """Measure marks a new perturbation MISSED on a generic mutant failure."""
    baseline = build_report([("doc.md", "p-ref", "pass")])
    mutant = build_report([("doc.md", "p-ref", "fail")],
                          [("cell", "high", "p-ref: unrelated finding", "doc.md")])
    pert = perturbation_set.Perturbation("new", "doc.md", "a", "b", "p-ref",
                                        expected_finding="exact finding")
    monkeypatch.setattr(sensitivity, "run_validator", lambda folder, inputs: baseline)
    monkeypatch.setattr(sensitivity, "inject",
                        lambda folder, root, work, pert_arg, inputs: mutant)

    outcome = sensitivity.measure(Path("."), Path("."), Path("."), sensitivity.Inputs(), (pert,))

    assert outcome.caught == 0
    assert outcome.measured == 1
    assert outcome.rows == ["| new | `doc.md` | `p-ref` | MISSED |"]


def test_clean_outcome_and_render_include_cross_row_bullets() -> None:
    """Clean requires no missing cross row and render exposes declared/missing rows."""
    outcome = sensitivity.Outcome(rows=["| new | `doc.md` | `p-ref` | caught |"],
                                  caught=1, measured=1,
                                  cross_row_declared=[("new", "`other.md` `p-other`")],
                                  cross_row_missing=[("new", "`other.md` `p-other`")])
    rendered = sensitivity.render("validator sha256: abc", outcome)

    assert not sensitivity.clean_outcome(outcome)
    assert "| new | `doc.md` | `p-ref` | caught |" in rendered
    assert "- declared cross row: new expects `other.md` `p-other`" in rendered
    assert "- missing cross row: new expected `other.md` `p-other`" in rendered
    outcome.cross_row_missing.clear()
    assert sensitivity.clean_outcome(outcome)


def test_clone_rewrite_relocates_replay_paths_and_preserves_payload(tmp_path: Path) -> None:
    """A copied replay record moves its paths without changing output payload."""
    root = tmp_path / "material"
    copy_root = tmp_path / "copy"
    (root / "cell").mkdir(parents=True)
    replay_dir = root / "mapeamento" / "v2" / "replay" / "valid"
    replay_dir.mkdir(parents=True)
    bundle = replay_dir / "bundle"
    bundle.mkdir(parents=True, exist_ok=True)
    record = {
        "isolated_root": str(bundle),
        "status": "pass",
        "commands": [{
            "argv": [sys.executable, str(bundle / "tool.py"), "--root", str(bundle)],
            "template_argv": [sys.executable, "{bundle}/tool.py", "--root", "{bundle}"],
            "cwd": str(bundle),
            "environment": {"PATH": f"{bundle}/bin:/usr/bin:/bin",
                            "PYTHONPATH": f"{bundle}/a:{bundle}/b", "LC_ALL": "C"},
            "outputs": [{"path": str(bundle / "out.json"),
                         "payload": {"mapping_root": str(bundle / "mapping")}}],
        }],
    }
    (replay_dir / "replay.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    shutil.copytree(root, copy_root)
    layout = {"version-label": "v2", "artifacts": {"audit-replay": "../mapeamento/{version}/replay"}}
    sensitivity.rewrite_replay_copies(copy_root, root, copy_root / "cell", layout)
    copied_path = copy_root / "mapeamento" / "v2" / "replay" / "valid" / "replay.json"
    copied = json.loads(copied_path.read_text(encoding="utf-8"))
    new_bundle = str((copy_root / "mapeamento" / "v2" / "replay" / "valid" / "bundle").resolve())
    command = copied["commands"][0]
    assert copied["isolated_root"] == new_bundle
    assert command["argv"] == [sys.executable, f"{new_bundle}/tool.py", "--root", new_bundle]
    assert command["template_argv"] == [sys.executable, "{bundle}/tool.py", "--root", "{bundle}"]
    assert command["cwd"] == new_bundle
    assert command["environment"]["PATH"] == f"{new_bundle}/bin:/usr/bin:/bin"
    assert command["environment"]["PYTHONPATH"] == f"{new_bundle}/a:{new_bundle}/b"
    assert command["outputs"][0]["path"] == f"{new_bundle}/out.json"
    assert command["outputs"][0]["payload"] == {"mapping_root": str(bundle / "mapping")}
    assert json.loads((replay_dir / "replay.json").read_text()) == record


def _clone_paths(tmp_path: Path) -> tuple[Path, Path, Path]:
    root = (tmp_path / "material").resolve()
    return root, root / "bundle", (tmp_path / "copy" / "bundle").resolve()


def _clone_layout() -> dict:
    return {"version-label": "v2",
            "artifacts": {"audit-replay": "../mapeamento/{version}/replay"}}


def _write_replay_record(replay_dir: Path, record: dict) -> Path:
    replay_dir.mkdir(parents=True, exist_ok=True)
    path = replay_dir / "replay.json"
    path.write_text(json.dumps(record, indent=2), encoding="utf-8")
    return path


def _valid_command(old_root: Path) -> dict:
    return {
        "argv": [sys.executable, f"{old_root}/tool.py", "--root", str(old_root),
                 f"--out={old_root}/out.json", "--label=a/b"],
        "template_argv": [sys.executable, "{bundle}/tool.py", "--root", "{bundle}",
                          "--out={bundle}/out.json", "--label=a/b"],
        "cwd": str(old_root),
        "environment": {"PATH": f"{old_root}/bin:/usr/bin:/bin",
                        "PYTHONPATH": f"{old_root}/a:{old_root}/b",
                        "LC_ALL": "C", "CUSTOM_LITERAL": "/opt/readonly/data"},
        "outputs": [{"path": f"{old_root}/out.json",
                     "payload": {"mapping_root": f"{old_root}/mapping"}}],
        "exit_code": 0,
        "extra_field": {"keep": True},
    }


def _valid_record(bundle: Path) -> dict:
    return {"isolated_root": str(bundle), "contract_version": "1", "status": "pass",
            "commands": [_valid_command(bundle)]}


def _init_material(tmp_path: Path, case_name: str = "valid") -> tuple[Path, Path, Path, Path]:
    root = (tmp_path / "material").resolve()
    cell = root / "cell"
    cell.mkdir(parents=True, exist_ok=True)
    replay_dir = root / "mapeamento" / "v2" / "replay" / case_name
    bundle = replay_dir / "bundle"
    bundle.mkdir(parents=True, exist_ok=True)
    return root, cell, replay_dir, bundle


def _prepared_replay_copy(tmp_path: Path) -> tuple[Path, Path, Path, Path, Path]:
    root, cell, replay_dir, bundle = _init_material(tmp_path)
    _write_replay_record(replay_dir, _valid_record(bundle))
    copy_root = (tmp_path / "copy").resolve()
    shutil.copytree(root, copy_root)
    record_path = copy_root / "mapeamento" / "v2" / "replay" / "valid" / "replay.json"
    replay_copy = copy_root / "mapeamento" / "v2" / "replay"
    return root, copy_root, copy_root / "cell", replay_copy, record_path


def _minimal_copy(tmp_path: Path) -> tuple[Path, Path, Path]:
    root = (tmp_path / "material").resolve()
    root.mkdir()
    copy_root = (tmp_path / "copy").resolve()
    copy = copy_root / "cell"
    copy.mkdir(parents=True)
    return root, copy_root, copy


def _tree_hashes(root: Path) -> dict[str, str]:
    return {item.relative_to(root).as_posix(): hashlib.sha256(item.read_bytes()).hexdigest()
            for item in sorted(root.rglob("*")) if item.is_file() and not item.is_symlink()}


def _assert_valid_clone_record(copied: dict, original: dict, new_bundle: str,
                               old_bundle: Path) -> None:
    assert copied["isolated_root"] == new_bundle
    assert copied["PREDICTION"] == original["PREDICTION"]
    command = copied["commands"][0]
    source_command = original["commands"][0]
    assert command["argv"] == [sys.executable, f"{new_bundle}/tool.py", "--root", new_bundle,
                               f"--out={new_bundle}/out.json", "--label=a/b"]
    assert command["template_argv"] == source_command["template_argv"]
    assert command["cwd"] == new_bundle
    assert command["environment"]["PATH"] == f"{new_bundle}/bin:/usr/bin:/bin"
    assert command["environment"]["PYTHONPATH"] == f"{new_bundle}/a:{new_bundle}/b"
    assert command["environment"]["LC_ALL"] == "C"
    assert command["environment"]["CUSTOM_LITERAL"] == "/opt/readonly/data"
    output = command["outputs"][0]
    assert output["path"] == f"{new_bundle}/out.json"
    assert output["payload"] == {"mapping_root": f"{old_bundle}/mapping"}
    assert command["extra_field"] == {"keep": True}
    assert command["exit_code"] == 0


@pytest.mark.parametrize("unsafe", [
    123, None, "", "/tmp/bad\\path", "/tmp/bad\x00path", "relative/path",
    "/tmp//double", "/tmp/./dot", "/tmp/../dotdot", "/tmp/trailing/",
])
def test_clone_absolute_path_rejects_unsafe_and_non_normalized_paths(unsafe: object) -> None:
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.clone_absolute_path(unsafe, "probe path")


def test_map_clone_path_maps_bundle_and_rejects_source_material_leak(tmp_path: Path) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    mapped = sensitivity.map_clone_path(str(old_root / "a.txt"), old_root, new_root,
                                        "probe", source_material=root)
    assert mapped == str(new_root / "a.txt")
    assert sensitivity.map_clone_path(str(old_root), old_root, new_root, "probe",
                                      source_material=root) == str(new_root)
    for leaked in (str(root / "outside.txt"), str(root / "bundle-sibling" / "item")):
        with pytest.raises(sensitivity.ClonePathError):
            sensitivity.map_clone_path(leaked, old_root, new_root, "probe", source_material=root)
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.map_clone_path(str(new_root / "item"), old_root, new_root, "probe",
                                   source_material=root)


def test_map_clone_path_and_environment_preserve_system_entries_and_literal_keys(
        tmp_path: Path) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    for system_path in ("/usr/bin", sys.executable):
        assert sensitivity.map_clone_path(system_path, old_root, new_root, "system",
                                          source_material=root) == system_path
    environment = {"PATH": f"{old_root}/bin:/usr/bin:/bin",
                   "PYTHONPATH": f"{old_root}/a:{old_root}/b",
                   "LC_ALL": "C", "CUSTOM_LITERAL": "/opt/readonly/data"}
    rewritten = sensitivity.rewrite_clone_environment(environment, old_root, new_root,
                                                      "env", source_material=root)
    assert rewritten["PATH"] == f"{new_root}/bin:/usr/bin:/bin"
    assert rewritten["PYTHONPATH"] == f"{new_root}/a:{new_root}/b"
    assert rewritten["LC_ALL"] == "C"
    assert rewritten["CUSTOM_LITERAL"] == "/opt/readonly/data"


def test_rewrite_clone_paths_handles_attached_options_and_literals(tmp_path: Path) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    items = [str(old_root / "tool.py"), f"--out={old_root}/out.json", "--root",
             str(old_root), "plain-literal", "--label=a/b", "--expr=1/2", "--flag"]
    rewritten = sensitivity.rewrite_clone_paths(items, old_root, new_root, "argv",
                                                source_material=root)
    assert rewritten == [str(new_root / "tool.py"), f"--out={new_root}/out.json", "--root",
                         str(new_root), "plain-literal", "--label=a/b", "--expr=1/2", "--flag"]
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_clone_paths(["--out=/opt/outside"], old_root, new_root, "argv",
                                        source_material=root)


@pytest.mark.parametrize("kind", ["source_leak", "external_absolute", "relative_path",
                                   "relative_traversal", "absolute_traversal"])
def test_rewrite_clone_paths_rejects_source_material_leaks_and_traversal(
        tmp_path: Path, kind: str) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    if kind == "source_leak":
        item = str(root / "outside.txt")
    elif kind == "external_absolute":
        item = "/etc/passwd"
    elif kind == "relative_path":
        item = "relative/file.txt"
    elif kind == "relative_traversal":
        item = "--opt=../escape"
    else:
        item = "/tmp/../escape"
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_clone_paths([item], old_root, new_root, "argv", source_material=root)


def test_clone_rewrite_validates_full_record_and_preserves_fields(tmp_path: Path) -> None:
    root, cell, replay_dir, bundle = _init_material(tmp_path)
    record = _valid_record(bundle)
    record["PREDICTION"] = f"literal {bundle} stays"
    _write_replay_record(replay_dir, record)
    copy_root = (tmp_path / "copy").resolve()
    shutil.copytree(root, copy_root)
    sensitivity.rewrite_replay_copies(copy_root, root, copy_root / "cell", _clone_layout())
    copied_path = copy_root / "mapeamento" / "v2" / "replay" / "valid" / "replay.json"
    copied = json.loads(copied_path.read_text(encoding="utf-8"))
    new_bundle = str(copy_root / "mapeamento" / "v2" / "replay" / "valid" / "bundle")
    _assert_valid_clone_record(copied, record, new_bundle, bundle)
    assert json.loads((replay_dir / "replay.json").read_text(encoding="utf-8")) == record


@pytest.mark.parametrize("kind", ["relative", "missing", "not_executable", "source_leak"])
def test_clone_command_rejects_bad_argv0(tmp_path: Path, kind: str) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    if kind == "relative":
        program = "python"
    elif kind == "missing":
        program = str(tmp_path / "missing-executable")
    elif kind == "not_executable":
        target = tmp_path / "plain-file"
        target.write_text("data", encoding="utf-8")
        target.chmod(0o644)
        program = str(target)
    else:
        target = root / "outside-bin"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("#!/bin/sh\n", encoding="utf-8")
        target.chmod(0o755)
        program = str(target)
    command = {"argv": [program, "--flag"], "cwd": str(old_root)}
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_clone_command(command, old_root, new_root, 0, source_material=root)


@pytest.mark.parametrize("kind", [
    "missing_cwd", "external_cwd", "leak_cwd", "env_not_mapping",
    "path_unknown", "pythonpath_external", "output_without_path",
])
def test_clone_command_rejects_bad_cwd_env_output_fields(tmp_path: Path, kind: str) -> None:
    root, old_root, new_root = _clone_paths(tmp_path)
    command = _valid_command(old_root)
    if kind == "missing_cwd":
        command.pop("cwd")
    elif kind == "external_cwd":
        command["cwd"] = "/etc"
    elif kind == "leak_cwd":
        command["cwd"] = str(root / "cell")
    elif kind == "env_not_mapping":
        command["environment"] = ["PATH=/usr/bin"]
    elif kind == "path_unknown":
        command["environment"]["PATH"] = f"{old_root}/bin:/opt/unknown:/usr/bin"
    elif kind == "pythonpath_external":
        command["environment"]["PYTHONPATH"] = f"{old_root}/a:/usr/lib"
    else:
        command["outputs"] = [{"payload": {"only": "payload"}}]
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_clone_command(command, old_root, new_root, 0, source_material=root)


@pytest.mark.parametrize("layout", [
    [],
    {"version-label": "v2", "artifacts": []},
    {"version-label": "v2", "artifacts": {"audit-replay": ""}},
    {"artifacts": {"audit-replay": "../mapeamento/{version}/replay"}},
])
def test_rewrite_replay_copies_rejects_malformed_layout(tmp_path: Path, layout: object) -> None:
    root, copy_root, copy = _minimal_copy(tmp_path)
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_replay_copies(copy_root, root, copy, layout)


def test_rewrite_replay_copies_rejects_replay_root_escape(tmp_path: Path) -> None:
    root, copy_root, copy = _minimal_copy(tmp_path)
    outside = tmp_path / "outside" / "v2"
    outside.mkdir(parents=True)
    record_path = _write_replay_record(outside / "valid", {"isolated_root": "unused"})
    before = record_path.read_bytes()
    layout = {"version-label": "v2",
              "artifacts": {"audit-replay": "../../outside/{version}"}}
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_replay_copies(copy_root, root, copy, layout)
    assert record_path.read_bytes() == before


@pytest.mark.parametrize("kind", ["record_symlink", "parent_symlink"])
def test_rewrite_replay_copies_rejects_symlink_record_and_parent(
        tmp_path: Path, kind: str) -> None:
    root, copy_root, copy, replay_dir, record_path = _prepared_replay_copy(tmp_path)
    original = record_path.read_bytes()
    if kind == "record_symlink":
        target = tmp_path / "outside-record.json"
        target.write_bytes(original)
        record_path.unlink()
        record_path.symlink_to(target)
    else:
        linked = copy_root / "linked-replay"
        replay_dir.rename(linked)
        replay_dir.symlink_to(linked, target_is_directory=True)
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_replay_copies(copy_root, root, copy, _clone_layout())
    assert record_path.read_bytes() == original


@pytest.mark.parametrize("kind", ["relative", "non_string", "other_bundle", "source_root"])
def test_rewrite_replay_copies_rejects_isolated_root_mismatch(tmp_path: Path, kind: str) -> None:
    root, cell, replay_dir, bundle = _init_material(tmp_path)
    record = _valid_record(bundle)
    if kind == "relative":
        record["isolated_root"] = "mapeamento/v2/replay/valid/bundle"
    elif kind == "non_string":
        record["isolated_root"] = 123
    elif kind == "other_bundle":
        record["isolated_root"] = str(root / "mapeamento" / "v2" / "replay" / "other" / "bundle")
    else:
        record["isolated_root"] = str(root)
    _write_replay_record(replay_dir, record)
    copy_root = (tmp_path / "copy").resolve()
    shutil.copytree(root, copy_root)
    copied_record = copy_root / "mapeamento" / "v2" / "replay" / "valid" / "replay.json"
    before = copied_record.read_bytes()
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_replay_copies(copy_root, root, copy_root / "cell", _clone_layout())
    assert copied_record.read_bytes() == before


def test_rewrite_replay_copies_two_pass_no_partial_write_and_source_unchanged(
        tmp_path: Path) -> None:
    root = (tmp_path / "material").resolve()
    (root / "cell").mkdir(parents=True)
    replay_root = root / "mapeamento" / "v2" / "replay"
    first_dir = replay_root / "a-case"
    first_bundle = first_dir / "bundle"
    first_bundle.mkdir(parents=True)
    second_dir = replay_root / "z-case"
    second_bundle = second_dir / "bundle"
    second_bundle.mkdir(parents=True)
    _write_replay_record(first_dir, _valid_record(first_bundle))
    broken = _valid_record(second_bundle)
    broken["isolated_root"] = str(root / "wrong-bundle")
    _write_replay_record(second_dir, broken)
    copy_root = (tmp_path / "copy").resolve()
    shutil.copytree(root, copy_root)
    source_before = _tree_hashes(root)
    tree_before = _tree_hashes(tmp_path)
    with pytest.raises(sensitivity.ClonePathError):
        sensitivity.rewrite_replay_copies(copy_root, root, copy_root / "cell", _clone_layout())
    assert _tree_hashes(root) == source_before
    assert _tree_hashes(tmp_path) == tree_before
