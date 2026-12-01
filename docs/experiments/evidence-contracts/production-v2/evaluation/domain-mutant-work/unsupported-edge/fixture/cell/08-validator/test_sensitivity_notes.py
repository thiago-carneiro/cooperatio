"""Regression tests for the dynamic untracked-note sensitivity mutant."""

from __future__ import annotations

import json
from pathlib import Path

import sensitivity
import validator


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
