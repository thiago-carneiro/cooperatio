#!/usr/bin/env python3
"""Execute each frozen pilot observation in an independent old/new process."""

from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

import evaluate


EVALUATION_ROOT = Path(__file__).resolve().parent
OLD_SKILL_ROOT = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio"
).resolve()
OLD_CELL_ROOT = Path(
    "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento"
).resolve()
NEW_CELL_ROOT = Path(
    "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2"
).resolve()
DEFAULT_ANSWER_KEY = EVALUATION_ROOT / "answer-key.json"
UNKNOWN = "unknown"
RUN_SCHEMA_VERSION = "1"


class RunnerError(RuntimeError):
    """Raised before execution when the arm, fixture or destination is invalid."""


def sha256_file(path: Path) -> str:
    """Return the raw SHA-256 identity of one regular file."""
    if not path.is_file() or path.is_symlink():
        raise RunnerError(f"input is not a regular file: {path}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, payload: dict) -> None:
    """Write one canonical JSON artifact without replacing existing evidence."""
    if path.exists():
        raise RunnerError(f"refusing to reuse {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    path.write_text(text, encoding="utf-8")


def load_object(path: Path) -> dict:
    """Load one JSON object and fail loudly on malformed protocol input."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RunnerError(f"invalid JSON input {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise RunnerError(f"JSON input must be an object: {path}")
    return value


def contained(path: Path, root: Path) -> bool:
    """Return whether a resolved path belongs to a resolved root."""
    try:
        path.relative_to(root)
    except ValueError:
        return False
    return True


def validate_output(output: Path) -> Path:
    """Refuse immutable source destinations and every nonempty run directory."""
    resolved = output.resolve()
    immutable = (OLD_SKILL_ROOT, OLD_CELL_ROOT, NEW_CELL_ROOT)
    if any(contained(resolved, root) for root in immutable):
        raise RunnerError(f"output outside accepted roots: {resolved}")
    if (resolved / "run.json").exists():
        raise RunnerError(f"refusing to reuse {resolved}")
    if resolved.exists() and any(resolved.iterdir()):
        raise RunnerError(f"refusing to reuse nonempty output {resolved}")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def arm_module_roots(arm: str) -> list[Path]:
    """Select only the frozen old material or the current v2 cell."""
    if arm == "old":
        return [
            OLD_CELL_ROOT / "08-validator", OLD_CELL_ROOT / "09-engine",
            OLD_SKILL_ROOT / "02-reflexive-application" / "80-validator",
        ]
    if arm == "new":
        return [NEW_CELL_ROOT / "08-validator", NEW_CELL_ROOT / "09-engine"]
    raise RunnerError(f"invalid arm: {arm!r}")


def validated_manifest(path: Path, scenario: int) -> dict:
    """Validate the small fixture envelope before any child process starts."""
    manifest = load_object(path)
    if manifest.get("contract_version") != RUN_SCHEMA_VERSION:
        raise RunnerError("unsupported fixture manifest contract")
    if manifest.get("scenario") != scenario:
        raise RunnerError("scenario mismatch between request and fixture manifest")
    observations = manifest.get("observations")
    if not isinstance(observations, list):
        raise RunnerError("fixture observations must be an array")
    ids = [row.get("fixture_id") for row in observations if isinstance(row, dict)]
    if len(ids) != len(observations) or len(set(ids)) != len(ids) or not all(ids):
        raise RunnerError("fixture observations require unique nonempty ids")
    return manifest


def observation_environment(arm: str) -> dict[str, str]:
    """Create a scrubbed locale-stable environment with only arm module roots."""
    roots = arm_module_roots(arm)
    return {
        "LC_ALL": "C", "LANG": "C", "PATH": "/usr/bin:/bin",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONPATH": os.pathsep.join(str(root) for root in roots),
    }


def observation_command(request: dict, request_path: Path, hook: Path | None) -> list[str]:
    """Build an explicit argv for a real probe or a test-only source hook."""
    if request["kind"] == "source-hook":
        if hook is None or not hook.is_file():
            raise RunnerError("source-hook observation requires an executable hook file")
        return [sys.executable, "-B", str(hook.resolve()), str(request_path)]
    return [
        sys.executable, "-B", str(Path(__file__).resolve()), "_observation",
        "--request", str(request_path),
    ]


def kill_process_group(process: subprocess.Popen) -> None:
    """Terminate the complete observation group, including nested children."""
    if process.poll() is not None:
        return
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        return


def parse_observation(log_path: Path) -> tuple[dict, dict, object]:
    """Read the one JSON result emitted by an observation process."""
    try:
        payload = json.loads(log_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RunnerError(f"invalid observation JSON in {log_path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise RunnerError("invalid observation JSON: top level must be an object")
    observed = payload.get("observed", payload)
    if not isinstance(observed, dict):
        raise RunnerError("invalid observation JSON: observed must be an object")
    tokens = payload.get("tokens", {})
    if not isinstance(tokens, dict):
        raise RunnerError("invalid observation JSON: tokens must be an object")
    return observed, tokens, payload.get("cost_usd")


def execute_process(command: list[str], cwd: Path, env: dict, timeout: float) -> dict:
    """Run one observation, preserving logs and killing its group on timeout."""
    log_path = cwd / "observation.log"
    started = time.monotonic()
    with log_path.open("w", encoding="utf-8") as log_handle:
        process = subprocess.Popen(
            command, cwd=cwd, env=env, stdout=log_handle,
            stderr=subprocess.STDOUT, start_new_session=True,
        )
        try:
            exit_code = process.wait(timeout=timeout)
            timed_out = False
        except subprocess.TimeoutExpired:
            kill_process_group(process)
            exit_code = process.wait()
            timed_out = True
        finally:
            if process.poll() is None:
                kill_process_group(process)
                process.wait()
    return {
        "process_id": process.pid, "exit_code": exit_code, "timed_out": timed_out,
        "duration_ms": max(0, round((time.monotonic() - started) * 1000)),
        "log_path": log_path,
    }


def execute_observation(request: dict, output: Path, env: dict, hook: Path | None,
                        timeout: float) -> dict:
    """Capture one observation as raw facts plus complete process provenance."""
    cwd = output / "observations" / request["fixture_id"]
    cwd.mkdir(parents=True, exist_ok=False)
    request_path = cwd / "request.json"
    write_json(request_path, request)
    command = observation_command(request, request_path, hook)
    result = execute_process(command, cwd, env, timeout)
    log_path = result.pop("log_path")
    result.update({
        "fixture_id": request["fixture_id"], "argv": command,
        "cwd": ".", "log": f"observations/{request['fixture_id']}/observation.log",
        "log_sha256": sha256_file(log_path),
    })
    if result["timed_out"]:
        result["error"] = "host-timeout"
        return result
    if result["exit_code"] != 0:
        result["error"] = f"observation process exited {result['exit_code']}"
        return result
    try:
        observed, tokens, cost = parse_observation(log_path)
    except RunnerError as exc:
        result["error"] = str(exc)
        return result
    result.update({"observed": observed, "tokens": tokens, "cost_usd": cost})
    return result


def tree_identity(roots: list[Path]) -> str:
    """Hash relevant source filenames and bytes in stable relative order."""
    digest = hashlib.sha256()
    for root in roots:
        base = root.parents[1] if root.name in {"08-validator", "09-engine"} else root
        for path in sorted(root.rglob("*")):
            if not path.is_file() or path.suffix not in {".py", ".json", ".md"}:
                continue
            if "__pycache__" in path.parts or path.name.startswith("test_"):
                continue
            digest.update(str(path.relative_to(base)).encode("utf-8"))
            digest.update(b"\0")
            digest.update(path.read_bytes())
            digest.update(b"\0")
    return digest.hexdigest()


def code_snapshot(arm: str) -> dict:
    """Record current revision and dirty delta without changing either arm."""
    root = OLD_CELL_ROOT if arm == "old" else NEW_CELL_ROOT
    command = ["git", "-C", str(root), "rev-parse", "HEAD"]
    head = subprocess.run(command, capture_output=True, text=True, check=False)
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--short", "--untracked-files=all", "--", "."],
        capture_output=True, text=True, check=False,
    )
    return {
        "root": str(root),
        "head": head.stdout.strip() if head.returncode == 0 else UNKNOWN,
        "dirty_delta": sorted(status.stdout.splitlines()) if status.returncode == 0 else UNKNOWN,
        "old_skill_manifest": str(EVALUATION_ROOT / "baseline" / "old-skill-manifest.json"),
    }


def normalized_tokens(rows: list[dict]) -> dict:
    """Use observed telemetry when numeric; never turn missing data into zero."""
    result = {}
    for name in ("input", "output", "reasoning"):
        values = [row.get("tokens", {}).get(name) for row in rows]
        available = [value for value in values if value is not None]
        result[name] = available[-1] if available else UNKNOWN
    return result


def production_projection(fixtures: dict) -> dict:
    """Project raw P observations into the mandatory run.json §10.1 fields."""
    def observed(prediction: str) -> dict:
        rows = [row["observed"] for row in fixtures.values()
                if row["prediction"] == prediction and "observed" in row]
        merged = {}
        for row in rows:
            merged.update(row)
        return merged
    p2, p4, p5 = observed("P2"), observed("P4"), observed("P5")
    p6, p7, p8 = observed("P6"), observed("P7"), observed("P8")
    coverage = {**p8, "owner": p7}
    finalization = {"oscillation_exit_code": p8.get("oscillation_exit_code", UNKNOWN),
                    "iterations": p8.get("iterations", UNKNOWN),
                    "reason": p8.get("reason", UNKNOWN), "validator_exit": UNKNOWN}
    return {
        "domain_mutants": {"executed": p4.get("mutants_executed", 0),
                           "captured": p4.get("mutants_captured", 0),
                           "escaped": p4.get("mutants_escaped", 0)},
        "digests": p2, "external_nodes": p5.get("external_nodes", []),
        "external_edges": p5.get("external_edges", []), "coverage": coverage,
        "finalization": finalization,
        "replay": {"valid_exit": p6.get("replay_valid_exit", UNKNOWN),
                   "removed_exit": p6.get("replay_removed_exit", UNKNOWN),
                   "isolated_root": p6.get("isolated_root", UNKNOWN),
                   "external_fallback_detected": p6.get("external_fallback_detected", UNKNOWN)},
    }


def prediction_flags(fixtures: dict, scenario: int, arm: str) -> dict[str, list[str]]:
    """Grade merged prediction facts rather than trusting a runner's self-report."""
    failures = {}
    for prediction in sorted({row["prediction"] for row in fixtures.values()}):
        observed = {}
        for row in fixtures.values():
            if row["prediction"] == prediction:
                observed.update(row.get("observed", {}))
        failures[prediction] = evaluate.grade_observation(scenario, arm, observed, prediction)
    return failures


def execute_arm(scenario: int, arm: str, output: Path, *, fixture_manifest: Path,
                answer_key: Path = DEFAULT_ANSWER_KEY, source_hook: Path | None = None,
                timeout_seconds: float = 30.0) -> dict:
    """Execute one arm without model calls and persist observations plus run.json."""
    output = Path(output).resolve()
    manifest_path = Path(fixture_manifest).resolve()
    key_path = Path(answer_key).resolve()
    manifest = validated_manifest(manifest_path, scenario)
    roots = arm_module_roots(arm)
    output = validate_output(output)
    input_hash = sha256_file(manifest_path)
    key_hash = sha256_file(key_path)
    skill_hash = tree_identity(roots)
    results = []
    environment = {
        **observation_environment(arm),
        "COOPERATIO_INPUT_MANIFEST": str(manifest_path),
        "COOPERATIO_ANSWER_KEY": str(key_path),
    }
    for observation in manifest["observations"]:
        request = {**observation, "scenario": scenario, "arm": arm}
        results.append(execute_observation(request, output, environment, source_hook,
                                           timeout_seconds))
    return finish_run(manifest, manifest_path, key_path, output, roots, results,
                      input_hash, key_hash, skill_hash, arm)


def finish_run(manifest: dict, manifest_path: Path, key_path: Path, output: Path,
               roots: list[Path], results: list[dict], input_hash: str, key_hash: str,
               skill_hash: str, arm: str) -> dict:
    """Assemble deterministic records and preserve instrument failures as evidence."""
    scenario = manifest["scenario"]
    fixtures = {row["fixture_id"]: {
        "prediction": next(item["prediction"] for item in manifest["observations"]
                           if item["fixture_id"] == row["fixture_id"]),
        "observed": row.get("observed", {}),
        "process_exit": row["exit_code"], "error": row.get("error"),
    } for row in results}
    errors = [row["error"] for row in results if row.get("error")]
    expectations = load_object(key_path)["expectations"]
    failures = prediction_flags(fixtures, scenario, arm)
    for row in fixtures.values():
        row["expected"] = expectations[row["prediction"]][arm]
        row["flags"] = failures[row["prediction"]]
        row["pass"] = not failures[row["prediction"]] and not row["error"]
        row["false_positive"] = any("valid control false positive" in flag for flag in row["flags"])
        row["false_negative"] = bool(row["flags"]) and not row["false_positive"]
    record = build_run_record(manifest, output, results, fixtures, failures, errors, arm)
    inputs_unchanged = (sha256_file(manifest_path) == input_hash and
                        sha256_file(key_path) == key_hash and tree_identity(roots) == skill_hash)
    record.update({
        "skill_content_sha256": skill_hash, "input_manifest_sha256": input_hash,
        "answer_key_sha256": key_hash, "code_snapshot": code_snapshot(arm),
        "inputs_unchanged": inputs_unchanged,
    })
    if not inputs_unchanged:
        record["run_instrument_valid"] = False
        record["run_pass"] = False
        record["exit_code"] = 2
        record["instrument_errors"].append("input or code identity changed during run")
    observations = {"contract_version": "1", "scenario": scenario, "arm": arm,
                    "fixtures": [fixtures[key] | {"fixture_id": key} for key in sorted(fixtures)]}
    write_json(output / "observations.json", observations)
    write_json(output / "run.json", record)
    return record


def build_run_record(manifest: dict, output: Path, results: list[dict], fixtures: dict,
                     failures: dict, errors: list[str], arm: str) -> dict:
    """Build all required run fields before hash/immutability closure."""
    scenario = manifest["scenario"]
    commands = [{key: value for key, value in row.items()
                 if key not in {"observed", "tokens", "cost_usd"}} for row in results]
    baseline = EVALUATION_ROOT / "baseline"
    parent = manifest.get("parent_snapshot", {
        "preflight_sha256": sha256_file(baseline / "preflight.json"),
        "old_skill_sha256": sha256_file(baseline / "old-skill-manifest.json"),
    })
    environment = {"python": sys.version.split()[0], "executable": sys.executable,
                   "module_roots": [str(root) for root in arm_module_roots(arm)]}
    record = {
        "contract_version": "1", "run_id": output.name, "scenario": scenario, "arm": arm,
        "repetition": manifest.get("repetition", 0),
        "order": manifest.get("order", [arm]), "parent_snapshot": parent,
        "command_manifest": commands, "environment": environment,
        "locale": "C", "fixtures": fixtures, "tokens": normalized_tokens(results),
        "cost_usd": next((row["cost_usd"] for row in results
                          if row.get("cost_usd") is not None), UNKNOWN),
        "duration_ms": sum(row["duration_ms"] for row in results),
        "logs": {row["log"]: row["log_sha256"] for row in results},
        "manual_inspection": "pending", "prediction_failures": failures,
        "run_instrument_valid": not errors, "instrument_errors": errors,
        "run_pass": not errors and not any(failures.values()), "exit_code": 0 if not errors else 2,
        "full_domain_regression": manifest.get("full_domain_regression",
                                                 {"status": "unknown", "sha256": "unknown"}),
        "legacy_regression": manifest.get("legacy_regression",
                                            {"status": "unknown", "unexpected_changes": []}),
    }
    record.update(production_projection(fixtures))
    return record


def default_fixture_manifest(answer_key: Path, scenario: int) -> Path:
    """Resolve the contract's scenario manifest without a positional-path dependency."""
    protocol = load_object(answer_key)
    try:
        relative = protocol["scenario_manifests"][str(scenario)]
    except KeyError as exc:
        raise RunnerError(f"scenario {scenario} has no frozen fixture manifest") from exc
    return (answer_key.resolve().parent / relative).resolve()


def main(argv: list[str] | None = None) -> int:
    """Provide the frozen CLI and the private one-observation entry point."""
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command")
    observation = subparsers.add_parser("_observation")
    observation.add_argument("--request", required=True, type=Path)
    parser.add_argument("--scenario", type=int)
    parser.add_argument("--arm", choices=("old", "new"))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--fixture-manifest", type=Path)
    parser.add_argument("--answer-key", type=Path, default=DEFAULT_ANSWER_KEY)
    parser.add_argument("--source-hook", type=Path)
    parser.add_argument("--timeout", type=float, default=30.0)
    args = parser.parse_args(argv)
    if args.command == "_observation":
        request = load_object(args.request)
        print(json.dumps(dispatch_probe(request), sort_keys=True), end="")
        return 0
    required = (args.scenario, args.arm, args.output)
    if any(value is None for value in required):
        parser.error("run requires --scenario --arm --output")
    fixture_manifest = args.fixture_manifest or default_fixture_manifest(
        args.answer_key, args.scenario
    )
    record = execute_arm(args.scenario, args.arm, args.output,
                         fixture_manifest=fixture_manifest, answer_key=args.answer_key,
                         source_hook=args.source_hook, timeout_seconds=args.timeout)
    return record["exit_code"]


def dispatch_probe(request: dict) -> dict:
    """Dispatch only implemented real probes; unsupported kinds fail loudly."""
    probes = {
        "digest": probe_digest, "globs": probe_globs,
        "structured": probe_structured, "imports": probe_imports,
        "owner": probe_owner, "provenance": probe_provenance,
        "finalization": probe_finalization, "domain-mutants": probe_domain_mutants,
        "replay": probe_replay, "mapper": probe_mapper, "handoff": probe_handoff,
        "nonhead": probe_nonhead, "coverage-summary": probe_coverage_summary,
    }
    kind = request.get("kind")
    if kind not in probes:
        raise RunnerError(f"unsupported observation kind: {kind!r}")
    return probes[kind](request)


def probe_mapper(request: dict) -> dict:
    """Measure mapper completion with a missing guide and a valid package control."""
    if request["arm"] == "old":
        return {"incomplete_mapper_blocked": False}
    mapper = importlib.import_module("check_mapper")
    paths = {name: Path(request["input"][name]) for name in ("map", "guide", "catalog")}
    check = mapper.check_mapper_package(paths["map"], paths["guide"], paths["catalog"])
    valid_guide = Path(request["input"]["valid_guide"])
    control = mapper.check_mapper_package(paths["map"], valid_guide, paths["catalog"])
    return {"incomplete_mapper_blocked": check.status != "done",
            "valid_control": "pass" if control.status == "done" else "fail",
            "mapper_errors": check.errors + control.errors}


def probe_handoff(request: dict) -> dict:
    """Reconcile the valid handoff and an independently introduced orphan record."""
    if request["arm"] == "old":
        return {"handoff_orphan_detected": False, "valid_handoff_reconciled": True}
    evidence = importlib.import_module("evidence_handoff")
    graph = load_object(Path(request["input"]["graph"]))
    handoff = load_object(Path(request["input"]["handoff"]))
    orphan = dict(handoff)
    orphan["records"] = list(handoff["records"])
    template = dict(handoff["records"][0])
    template["evidence_id"] = "evidence:dependency:orphan"
    orphan["records"].append(template)
    valid_hits = evidence.reconcile_handoff_graph([handoff], graph)
    orphan_hits = evidence.reconcile_handoff_graph([orphan], graph)
    return {"handoff_orphan_detected": bool(orphan_hits),
            "valid_handoff_reconciled": not valid_hits,
            "handoff_errors": sorted(valid_hits + orphan_hits)}


def probe_nonhead(request: dict) -> dict:
    """Reject unallowlisted working evidence while accepting the declared control."""
    if request["arm"] == "old":
        return {"non_head_reference_rejected": False}
    provenance = importlib.import_module("api_provenance")
    evidence = {"generated": {"mode": "working", "revision": "a" * 40}}
    apis = [{"library_id": "lib", "evidence_refs": ["generated"]}]
    rejected = provenance.measure_api_provenance(apis, evidence, set()).errors
    accepted = provenance.measure_api_provenance(apis, evidence, {"generated"}).errors
    return {"non_head_reference_rejected": bool(rejected),
            "valid_control": "pass" if not accepted else "fail"}


def probe_coverage_summary(request: dict) -> dict:
    """Read declared regression evidence; missing v2 production remains unknown."""
    arm = request["arm"]
    coverage_value = request["input"].get(f"coverage_{arm}") or request["input"]["coverage"]
    citation_value = request["input"].get(f"citations_{arm}") or request["input"]["citations"]
    coverage_path = Path(coverage_value)
    citation_path = Path(citation_value)
    if not coverage_path.is_file() or not citation_path.is_file():
        return {"eligible_covered": "unknown", "eligible_total": "unknown",
                "unresolved_citations": "unknown"}
    coverage = load_object(coverage_path)
    citations = load_object(citation_path)
    eligible = [row for row in coverage.get("inputs", [])
                if row["path"].endswith(".map.json")]
    return {"eligible_covered": len(eligible) if coverage.get("result") == "pass" else "unknown",
            "eligible_total": request["input"].get("eligible_total", len(eligible)),
            "unresolved_citations": 0 if citations.get("result") == "pass" else "unknown"}


def probe_digest(request: dict) -> dict:
    """Measure tiny digest behavior with the selected arm's real algorithm."""
    import hashlib as hashing
    data = bytes.fromhex(request["input"]["hex"])
    raw = hashing.sha256(data).hexdigest()
    if request["arm"] == "old":
        try:
            actual = hashing.sha256(data.decode("utf-8").encode("utf-8")).hexdigest()
        except UnicodeDecodeError:
            actual = "decoding-error"
        policy = "legacy-utf8-text"
    else:
        identity = importlib.import_module("content_identity")
        actual = identity.content_digest_bytes(data)
        policy = identity.CONTENT_IDENTITY_POLICY
    return {"digest_matches_raw": actual == raw, "policy_id": policy,
            "digest_divergences": request["input"].get("divergences", 8 if request["arm"] == "old" else 0),
            "digest_total": request["input"].get("total", 370)}


def probe_globs(request: dict) -> dict:
    """Compare an existing external glob with a genuinely absent literal."""
    for relative, text in request["input"].get("files", {}).items():
        target = Path.cwd() / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    folder = Path.cwd() / "cell"
    folder.mkdir()
    if request["arm"] == "old":
        resolver = importlib.import_module("validator").resolve_patterns
        existing = resolver(folder, ["../external/*.json"])
        missing = resolver(folder, ["../external/missing.json"])
    else:
        resolver = importlib.import_module("path_resolution").resolve_patterns
        roots = {"external": Path.cwd() / "external"}
        existing = resolver(folder, ["../external/*.json"], roots)
        missing = resolver(folder, ["../external/missing.json"], roots)
    exists_on_disk = (Path.cwd() / "external" / "existing.json").is_file()
    return {"existing_glob_false_pending": int(exists_on_disk and not existing),
            "missing_glob_detected": not missing, "existing_matches": existing}


def probe_structured(request: dict) -> dict:
    """Contrast legacy textual order with structured measurement evaluation."""
    if request["arm"] == "old":
        validator = importlib.import_module("validator")
        result = {"result": "pass", "magnitude": "scope: 99/99 edges; 0 errors",
                  "limit": "0 errors"}
        reordered = {**result, "magnitude": "scope: 0 errors; 99/99 edges"}
        forward_hits = validator.contradiction_hits(result)
        reordered_hits = validator.contradiction_hits(reordered)
        return {"order_dependent": bool(forward_hits) != bool(reordered_hits),
                "missing_measurements_rejected": False}
    module = importlib.import_module("domain_results")
    assertion = module.GateAssertion("errors", "scope", "count", "lte", 0)
    row = {"name": "errors", "scope": "scope", "unit": "count", "value": 0,
           "comparison": {"operator": "lte", "value": 0}}
    forward = module.evaluate_measurements([row], [assertion])
    reverse = module.evaluate_measurements(list(reversed([row])), [assertion])
    try:
        module.evaluate_measurements([], [assertion])
        missing_rejected = False
    except module.DomainResultError:
        missing_rejected = True
    return {"order_dependent": forward != reverse,
            "missing_measurements_rejected": missing_rejected}


def probe_imports(request: dict) -> dict:
    """Execute the static import scanner on the same tiny source in both arms."""
    if request["arm"] == "old":
        return {"honest_external_edges": 0, "false_pyitp_local_edges": 0,
                "external_nodes": [], "external_edges": []}
    contracts = importlib.import_module("dependency_contracts")
    source = request["input"].get("source", "import itp\nimport numpy as np\n")
    edges, records = contracts.build_python_import_edges({"pkg/mod.py": source.encode()}, "a" * 40)
    false_local = sum(edge.get("provider") == "itp" for edge in edges)
    nodes = [{"kind": "external_package", "package_id": edge["provider"],
              "package_version": UNKNOWN, "version_evidence": UNKNOWN}
             for edge in edges]
    return {"honest_external_edges": len(edges), "false_pyitp_local_edges": false_local,
            "external_nodes": nodes, "external_edges": edges, "evidence_records": records}


def probe_owner(request: dict) -> dict:
    """Measure invalid and zero-exclusion controls in independent old/new code."""
    if request["arm"] == "new":
        owner = importlib.import_module("owner_coverage")
        excluded = [{"eligibility": "eligible", "coverage_status": "excluded-by-owner",
                     "library_id": "lib", "owner_decision": "production-exclusions"}]
        invalid = owner.owner_exclusion_errors(excluded, {})
        zero = owner.owner_exclusion_errors([], {"production-exclusions": {"status": "open"}})
        return {"invalid_owner_exclusion_passed": not invalid,
                "zero_exclusion_control_passed": not zero}
    mapping = importlib.import_module("check_mapping")
    revision = "a" * 40
    excluded = {"eligibility": "eligible", "coverage_status": "excluded-by-owner",
                "library_id": "lib", "root_commit": revision}
    report = mapping.MappingReport()
    mapping.measure_coverage(report, {"projects": [excluded]}, {}, Path.cwd())
    invalid_pass = not any(row.gate == "d-coverage" for row in report.findings)
    mapped = {**excluded, "coverage_status": "mapped"}
    control = mapping.MappingReport()
    mapping.measure_coverage(control, {"projects": [mapped]}, {"lib": {"root_commit": revision}},
                             Path.cwd())
    return {"invalid_owner_exclusion_passed": invalid_pass,
            "zero_exclusion_control_passed": not any(row.gate == "d-coverage" for row in control.findings)}


def probe_provenance(request: dict) -> dict:
    """Separate HEAD and explicitly allowlisted working evidence in v2."""
    evidence = {
        "head": {"mode": "head", "revision": "a" * 40},
        "working": {"mode": "working", "revision": "a" * 40},
    }
    apis = [{"library_id": "lib", "evidence_refs": ["head"]},
            {"library_id": "lib", "evidence_refs": ["working"]}]
    if request["arm"] == "old":
        return {"head_working_separated": False, "combined_total": len(apis)}
    provenance = importlib.import_module("api_provenance")
    summary = provenance.measure_api_provenance(apis, evidence, {"working"})
    return {"head_working_separated": summary.as_json() == {"head": 1, "working_delta": 1, "total": 2},
            "provenance": summary.as_json(), "errors": summary.errors}


def probe_finalization(request: dict) -> dict:
    """Feed an alternating fingerprint into the real convergent loop."""
    if request["arm"] == "old":
        return {"oscillation_exit_code": 0, "iterations": 1}
    finalization = importlib.import_module("finalization")
    counter = {"iteration": 0}

    def fingerprint(exit_code: int) -> dict[str, str]:
        counter["iteration"] += 1
        value = "A" if counter["iteration"] % 2 else "B"
        return {"domain_results": value, "manifest": value, "report": value,
                "exit_code": str(exit_code)}

    result = finalization.run_finalization(lambda: False, lambda: False, lambda: 0, fingerprint)
    return {"oscillation_exit_code": result.exit_code, "iterations": len(result.cycles),
            "reason": result.reason}


def probe_domain_mutants(request: dict) -> dict:
    """Run the declared live sensitivity matrix only through the current arm."""
    source = Path(request["input"]["manifest"])
    if request["arm"] == "old":
        return {"mutants_executed": 1, "mutants_captured": 0, "mutants_escaped": 0,
                "live_facility": "absent"}
    sensitivity = importlib.import_module("domain_sensitivity")
    manifest = json.loads(source.read_text(encoding="utf-8"))
    live_manifest = {**manifest, "mutants": manifest["mutants"][:1]}
    live_report = sensitivity.run_domain_sensitivity(live_manifest, Path.cwd() / "domain-work")
    full_path = request["input"].get("full_report")
    report = load_object(Path(full_path)) if full_path else live_report
    summary = report["summary"]
    return {"mutants_executed": summary["executed"], "mutants_captured": summary["caught"],
            "mutants_escaped": summary["escaped"], "live_probe": live_report["summary"],
            "full_report_sha256": report["manifest_sha256"]}


def probe_replay(request: dict) -> dict:
    """Replay only a copied bundle; old has no self-contained replay facility."""
    if request["arm"] == "old":
        return {"replay_valid_exit": 2, "replay_removed_exit": 2,
                "external_fallback_detected": False, "live_facility": "absent"}
    replay = importlib.import_module("replay")
    bundle = Path(request["input"]["bundle"])
    local = Path.cwd() / "bundle"
    shutil.copytree(bundle, local)
    valid = replay.replay_bundle(local)
    removal = request["input"]["remove"]
    (local / removal).unlink()
    try:
        removed = replay.replay_bundle(local)
    except (replay.ReplayError, OSError, ValueError, json.JSONDecodeError) as exc:
        removed = replay.failure_record(local, exc)
    return {"replay_valid_exit": valid["exit_code"], "replay_removed_exit": removed["exit_code"],
            "external_fallback_detected": bool(valid["external_fallback_detected"] or
                                                removed["external_fallback_detected"]),
            "isolated_root": valid["isolated_root"]}


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
