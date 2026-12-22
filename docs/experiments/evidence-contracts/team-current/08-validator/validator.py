#!/usr/bin/env python3
"""Validator for the reflexive-application production.

Reads the production canon (01-canon.md), the artifact list (02-artifacts.md)
and the gates (04-gates-and-rubric.md), then measures every gate on every
document the artifact list assigns it to. The artifact list is the one
source of the map from gate to artifact (v0.5.0); the Artifact column of the
gate table is checked against it under p-references. Lists and limits live
in those Markdown files only; this script keeps no copy of them.

The layout (which file holds which control document, which parser a gate
uses) can be remapped with --layout; the default is the markdown layout of
this corpus. The prior-instance registry and the prior method documents
(--case, repeatable: each one is identified by its sha256 in the registry)
are optional inputs. Without a registry, the prior gate is reported as
pending (not measured); with a registry but without a prior document, the
labels are measured and the numbers of that prior are not; without the
forbidden-identifier list, that part of the anonymity gate is pending. A
pending gate is neither a pass nor a fail. An input that cannot be read or
decoded as UTF-8, or a layout key this validator does not know, is a tool
failure (exit 2), never a finding.

Exit codes: 0 every gate measured and no high/blocking note; 1 at least one
high/blocking note; 2 invalid input or tool failure; 4 no such note, but a
gate was not measured (pending) and the caller did not accept it with
--allow-pending (v0.5.0: exit 0 used to mix "all passed" with "nothing was
measured"). The report is deterministic: no date, relative paths, sorted
output.

Gates of the target's domain (ids 'd-<name>') are not run here: the cell's
own code measures them and writes a result file in the contract
domain-result.schema.json, which the layout names under 'domain-results';
this validator reads each result, checks the sha256 of its inputs and turns
it into a row (v0.6.0). Requires Python 3.9 or later (exit 2 below that).
"""

from __future__ import annotations

import argparse
import ast
import fnmatch
import hashlib
import json
import math
import os
import posixpath
import re
import shlex
import subprocess
import sys
import tempfile
import traceback
from collections.abc import Callable
from dataclasses import dataclass
from dataclasses import field as dataclass_field
from decimal import Decimal, InvalidOperation
from pathlib import Path

import schema_engine

# No bytecode cache in the material (v0.4.2). This module imports the
# perturbation set at run time (perturbation_set.py, a local module written
# next to it; since v0.6.0 it no longer imports the sensitivity script), and
# a -B on the caller's command line does not reach every run: the switch
# lives here, before that import, and every child process gets -B
# explicitly (python_command), since a child inherits neither.
sys.dont_write_bytecode = True
NO_BYTECODE_FLAG = "-B"
# The oldest interpreter the instrument is tested on (v0.6.0). An older one
# that still compiles this file gets exit 2 from main(); below 3.7 the
# interpreter itself refuses the file before any line of it runs.
MIN_PYTHON = (3, 9)
# Every child process writes UTF-8 whatever the console's code page is: a
# cp1252 console used to end a run in UnicodeEncodeError (exit 2) on '≥'.
CHILD_ENCODING = "utf-8"

CANON_FILE = "01-canon.md"
ARTIFACTS_FILE = "02-artifacts.md"
GATES_FILE = "04-gates-and-rubric.md"
ROLES_DIR = "03-roles"
VALIDATOR_DIR = "80-validator"
REPORT_FILE = f"{VALIDATOR_DIR}/report.md"
# The corpus default of the layout key artifacts.sensitivity; a cell points
# it at its own sensitivity report (e.g. 08-validator/sensitivity.md).
SENSITIVITY_FILE = f"{VALIDATOR_DIR}/sensitivity.md"
# The sha256 recorded in the provenance header of a sensitivity report
# (since v0.3.0): the gate refuses a report the running
# instrument cannot have produced.
SENSITIVITY_SHA_LINE = re.compile(r"^validator sha256: ([0-9a-f]{64})$", re.M)
SENSITIVITY_SET_LINE = re.compile(r"^perturbations: (\d+) \((.*)\)$", re.M)
# Since v0.5.0 the provenance also pins the inputs that define what is
# measured: the gate section of the gates file and the canon. Deleting the
# gate table used to leave the report green, because only the validator's
# own sha was compared.
SENSITIVITY_INPUT_LINES = {
    "gates": re.compile(r"^gates sha256: ([0-9a-f]{64})$", re.M),
    "canon": re.compile(r"^canon sha256: ([0-9a-f]{64})$", re.M),
    # v0.6.0: the resolved map from gate to document (sorted pairs of gate
    # and path), so repointing a file of an artifact makes the report stale.
    "map": re.compile(r"^map sha256: ([0-9a-f]{64})$", re.M),
}
# Specificity and coverage by pair, written by sensitivity.py (v0.6.0).
SENSITIVITY_NOISY_LINE = re.compile(r"^Noisy: (\d+) of (\d+)\.$", re.M)
SENSITIVITY_PAIRS_LINE = re.compile(r"^Pairs covered: (\d+) of (\d+)\.$", re.M)
# The prior documents a report was made with (v0.6.0, rework): a synthetic
# prior is told by its sha256 differing from the registry's pin, never by a
# line that declares it.
SENSITIVITY_CASE_LINE = re.compile(r"^case sha256: (?:none|(\S+) ([0-9a-f]{64}))$", re.M)
SYNTHETIC_GATE = "p-sensitivity-synthetic"
# The closing pass of v0.6.0: a case line holds a public pin, so a hand edit
# could copy it; the attestation hashes the document's text itself with the
# report's provenance, which nobody computes without the document.
SENSITIVITY_ATTESTATION_LINE = re.compile(r"^case attestation: (\S+) ([0-9a-f]{64})$", re.M)


def case_attestation(text: str, digests: dict[str, str], validator_sha: str) -> str:
    """The attestation of one prior document in a sensitivity report: the
    sha256 of its text followed by the validator, gates, canon and map
    digests the report records, one per line. Only whoever holds the text
    computes it; a run with the document recomputes and compares it."""
    tail = "\n".join((validator_sha, digests["gates"], digests["canon"], digests["map"]))
    return sha256_text(text + "\n" + tail + "\n")
# [hypothesis] the floor of the (document, gate) pairs a report has to
# perturb before its "every gate covered" is read as calibration: the panel
# that reviewed v0.5.0 measured 18 %; a quarter is the first floor this
# version commits to, to be raised, never lowered. Below it the gate is
# pending with the reason.
PAIR_COVERAGE_MINIMUM_PERCENT = 25
SENSITIVITY_ROW_RESULT = re.compile(r"^\|.*\| (caught|MISSED|not measured) \|$", re.M)
# The expected gate of a row of the report's table (the third cell).
SENSITIVITY_ROW_GATE = re.compile(
    r"^\| .+ \| `[^`]*` \| `([^`]+)` \| (?:caught|MISSED|not measured) \|$", re.M)
# Coverage per gate (v0.5.0): every gate the artifact
# table assigns needs a perturbation, except p-sensitivity itself (its
# perturbation would be circular) and the measurements of the instrument.
SENSITIVITY_GATE = "p-sensitivity"
MEASUREMENT_PREFIX = "m-"
SENSITIVITY_LIMIT = (f"every gate covered, ≥ {PAIR_COVERAGE_MINIMUM_PERCENT} % of pairs, "
                     "0 missed, 0 noisy")
GATES_HEADING = "## Gates"
RUBRIC_HEADING = "## Rubric"
# The placeholder a scaffolded cell ships in its rubric pin until the owner
# freezes the rubric for real: freezing replaces it, a real pin is refused.
RUBRIC_UNFROZEN = "not-frozen"
# The review ledger is frozen history: vocabulary rules apply to living
# documents, never retroactively to `90-review/` (exemption by design).
FROZEN_LEDGER_PREFIX = "90-review/"
# One reading of a prior mark for every gate (v0.6.0): any bracketed
# '[prior:...]' is a mark, and its id has to follow the grammar of a
# registered id. Three readings used to coexist, so '[prior:004-AB-x]'
# satisfied p-prior-mark while p-prior checked none of the unit's numbers.
PRIOR_MARK = re.compile(r"\[prior:([^\]]*)\]")
PRIOR_ID = re.compile(r"[0-9a-z-]+")
# Headings of the prior method document that open a numbered section
# ("## 1.4 ..." / "### Passo 15 ..."); used by the section check of p-prior.
CASE_SECTION_HEADING = re.compile(r"^#{1,6}\s+(?:Passo\s+)?(\d+(?:\.\d+)*)", re.M)
SECTION_TOKEN = re.compile(r"\d+(?:\.\d+)*")
# The note ledger of the first round was frozen with the vocabulary of v0.1;
# its targets are mapped to the renamed artifacts instead of editing history.
ARTIFACT_ALIASES = {"bible": "canon"}
# [hypothesis] a gate that rejects more than this is better read from its
# magnitude than from a flood of notes; the value has no recorded support.
# It only truncates the listing (an "omitted" note follows); it never
# decides a pass or a fail.
MAX_NOTES_PER_GATE = 50
# The numeric limits of p-limit and p-recipe are read from their rows of the
# gate table (v0.5.0): the script used to keep 6 and 12 as constants
# and print them whatever the table said.
MIN_WORDS_IN_ROW = re.compile(r"fewer than (\d+) words")
MIN_STEPS_IN_ROW = re.compile(r"≥\s*(\d+) steps")
# A placeholder left in a card field, a gate row, an instantiation cell or
# an artifact record (v0.5.0): '<fill in>' and any '<word ...>', or the
# markers TBD and TODO. Read outside code spans, where '<id>' is notation.
PLACEHOLDER = re.compile(r"<[A-Za-z][^<>\n]*>|\bTBD\b|\bTODO\b")
VALID_SEVERITIES = ("low", "medium", "high", "blocking")
BLOCKING = ("high", "blocking")
NOTE_FIELDS = ("target_artifact", "severity", "text", "origin", "evidence", "round")
OWNER_HUMAN = "owner"
NO_DEPENDENCY = {"\u2014", "-", ""}
AVOID_ALTERNATIVE_SEPARATOR = " / "
# Letters of Latin-1 count as word characters, so that an accented word is
# never split in two by a boundary (escapes keep the source plain ASCII).
WORD_CHARS = r"0-9A-Za-z\u00C0-\u00D6\u00D8-\u00F6\u00F8-\u00FF_"
EXIT_OK, EXIT_BLOCKING, EXIT_TOOL_FAILURE = 0, 1, 2
# A gate not measured that the caller did not accept with --allow-pending
# (v0.5.0): distinct from 1 (notes) and 2 (tool failure).
EXIT_PENDING = 4
REGISTRY_DEFAULT_REL = "../instances/registry.json"
# The registry path is resolved against the production folder (not the root
# that contains it), so the same spelling works in the corpus and in a cell.
# The default layout is this corpus's markdown layout; --layout overlays a
# file onto it (artifact names to paths, gate names to parsers).
PARSERS = ("builtin-markdown", "builtin-json-canon")
# Keywords the stdlib mini-validator applies; a schema that uses a keyword
# outside this set gets a note (the keyword is measured, never silently
# ignored as if fully validated).
SUPPORTED_KEYWORDS = frozenset(
    ("$schema", "$id", "title", "description", "type", "enum", "pattern",
     "required", "properties", "additionalProperties", "items", "oneOf", "minimum",
     "contract_version"))
# Every contract declares the version of its shape at its top level (since
# v0.5.0), and this validator reads one version: a contract without it, or
# of another version, is a note of p-contract-shape, never read as if it
# were the shape the code expects.
CONTRACT_VERSION_KEY = "contract_version"
CONTRACT_VERSION = "1"
SUPPORTED_CONTRACT_VERSIONS = frozenset(("1", "2"))
BUILTIN_GATES = ("p-terms", "p-canon-link", "p-anonymity", "p-form", "p-size",
                 "p-table", "p-sections", "p-card", "p-limit", "p-references",
                 "p-prior", "p-prior-mark", "p-prior-pin", "p-contract-shape",
                 "p-recipe", "p-components", "p-efficacy-mark")
# The gates measured once per run, not per document (check_global).
GLOBAL_GATES = ("p-notes", "p-frozen-rubric", "p-sensitivity", "p-declared")
# A gate of the target's domain (v0.6.0): never run here, read from the
# result file the cell's code writes (see the module docstring).
DOMAIN_GATE = re.compile(r"d-[a-z0-9][a-z0-9-]*")
DOMAIN_RESULTS = ("pass", "fail", "tool-failure")
DOMAIN_RESULT_KEYS = ("contract_version", "gate", "magnitude", "limit", "result", "inputs")
# The only gates whose pending a caller may accept by name (v0.6.0): the
# halves that need an input the material does not distribute (the
# forbidden list, the owner-held prior document). Every other gate is
# measured or the run is not green; accepting p-sensitivity by name made
# deleting the report cheaper than keeping it current.
ACCEPTABLE_PENDING = ("p-anonymity", "p-prior", "p-prior-pin", "p-sensitivity-synthetic")
OWNER_HELD_NOTICE = "owner-held evidence, not measured here"
# The record of the experiments about the method itself (v0.4.0): the
# [experiment:<id>] label of p-efficacy-mark cites an id registered there.
EXPERIMENTS_FILE = "60-experiments.md"
# The declared semantics of the gates (v0.4.1): the long prose split out of
# the gate table, so the gates file stays under its ceiling. No gate reads a
# table from it; it is measured as a document under the gates of its own
# artifact row. The key is known so that a cell may name its own.
GATE_SEMANTICS_FILE = "06-gate-semantics.md"
# The state of each note (v0.5.0): one JSON line per tracked note or
# panel finding, with its status and the version that closed it. The frozen
# ledger is never edited; its state lives here, and p-notes reads it.
NOTES_STATUS_FILE = "state/notes-status.jsonl"
NOTE_STATUSES = ("open", "fixed", "disputed", "out of scope")
# The round record, the lessons and the validator report, as layout keys
# (v0.6.0): the ledger chain, the [lessons:<title>] label and the
# m-determinism row read them through the layout, never a fixed path.
ROUND_RECORD_FILE = "state/round-record.jsonl"
# v0.6.0: the brief, whose non-negotiables carry ids ('nn-<name>') a note
# names in 'affects', and the ledger of the owner's decisions.
BRIEF_FILE = "00-brief.md"
OWNER_DECISIONS_FILE = "state/owner-decisions.jsonl"
DECIDED = "decided"
LESSONS_FILE = "99-lessons.md"
ROUND_KINDS = ("production", "maintenance")
REVIEWER_RELATIONS = ("another family", "same family, separate session",
                      "same model, separate route", "none")
# A reference to a note of the ledger passed with --notes ('notes:<n>',
# 1-based, the order of the file) or to a finding of a critical panel
# ('panel:<version>:<id>', e.g. 'panel:0.4.2:CR1').
STATUS_REF = re.compile(r"^(?:notes:([1-9]\d*)|panel:\d+\.\d+\.\d+:[A-Z]+\d+)$")
DEFAULT_LAYOUT: dict = {
    "version": 1,
    "artifacts": {
        "canon": CANON_FILE,
        "artifacts": ARTIFACTS_FILE,
        "gates-and-rubric": GATES_FILE,
        "roles-dir": ROLES_DIR,
        "sensitivity": SENSITIVITY_FILE,
        "experiments": EXPERIMENTS_FILE,
        "gate-semantics": GATE_SEMANTICS_FILE,
        "notes-status": NOTES_STATUS_FILE,
        "round-record": ROUND_RECORD_FILE,
        "lessons": LESSONS_FILE,
        "report": REPORT_FILE,
        "brief": BRIEF_FILE,
        "owner-decisions": OWNER_DECISIONS_FILE,
    },
    "gates": {gate: "builtin-markdown" for gate in BUILTIN_GATES},
    "registry": REGISTRY_DEFAULT_REL,
    "domain-results": [],
}
# The closed key sets of a layout file (v0.4.0): a key this
# validator never reads is a typo until proven otherwise, so it is refused
# (exit 2) instead of silently falling back to the default it meant to
# override. 'rubric' and 'perturbations' are the artifact keys with no
# default: a cell names its dedicated rubric file, the corpus falls back to
# the gates file; a cell names the data file of its perturbations (v0.5.0),
# the corpus keeps its set in sensitivity.py.
LAYOUT_TOP_KEYS = ("version", "artifacts", "gates", "registry", "domain-results", "domain-assertions",
                   "external-roots", "version-label", "finalization-max-iterations")
LAYOUT_ARTIFACT_KEYS = (
    *DEFAULT_LAYOUT["artifacts"], "rubric", "perturbations", "evaluation-protocol",
    "scenario-fixtures", "pilot-runs", "objective-grading", "manual-inspection", "audit-replay",
)
# The number formats a registered prior declares (v0.4.0): a token
# of a prior method document has one value reading, in its own format. The
# documents of this production are point-decimal (form rule 1, English).
NUMBER_FORMATS = ("point-decimal", "comma-decimal")
DOCUMENT_NUMBER_FORMAT = "point-decimal"
FORMAT_SEPARATORS = {"point-decimal": (",", "."), "comma-decimal": (".", ",")}
# The labels that back a claim of efficacy about the method (v0.4.0): a prior,
# an experiment of the experiments record, the lessons of this application,
# or an explicit hypothesis.
EXPERIMENT_TAG = re.compile(r"\[(?:experiment|against):([0-9A-Za-z-]+)\]")
# Since v0.6.0 the lessons label names the entry it rests on, by the title
# of its heading in the lessons file ('[lessons:<title>]'), and the gate
# checks that the heading exists; a bare '[lessons]' pointed at a whole file.
LESSONS_TAG = re.compile(r"\[lessons:([^\]]+)\]")
BARE_LESSONS = "[lessons]"
# '[against:<id>]' (v0.6.0) cites an executed experiment whose result goes
# against the claim: counter-evidence is labeled like evidence.
EFFICACY_LABEL = re.compile(r"\[(?:prior:[0-9a-z-]+|(?:experiment|against):[0-9A-Za-z-]+|lessons:[^\]]+"
                            r"|hypothesis)\]")
HYPOTHESIS_LABEL = "[hypothesis]"
# A hypothesis that states a number or a universal quantifier is a claim
# with the shape of a measurement and no measurement behind it (v0.6.0): a
# low note, the label stays valid.
UNIVERSAL_CLAIM = re.compile(r"(?<![\w])(?:every|always|none)(?![\w])|\d+\s*%", re.I)
# Every bracketed mark is removed before the numbers of a unit are read, so
# that the digits of an id ('000-...', 'E1') are never checked as numbers;
# a malformed id is reported as such, never read as numbers either.
MARK_TAGS = re.compile(r"\[(?:prior|experiment):[^\]]*\]")
# An experiment of the experiments record is a level-2 heading 'E<n> — ...'
# whose block declares its status, as a 'Status' row of its field table or a
# 'Status:' line (since v0.4.1: any heading word used to register an id, and
# a designed experiment backed a claim as well as an executed one).
EXPERIMENT_HEADING = re.compile(r"^##\s+(E\d+)\s+[—-]\s", re.M)
EXPERIMENT_STATUS = re.compile(r"^(?:\|\s*Status\s*\||Status:)\s*`?([a-z]+)", re.M)
LEVEL_TWO_HEADING = re.compile(r"^##\s", re.M)
EXECUTED = "executed"
# An executed experiment backs a label only with its provenance (v0.6.0): a
# '### Provenance' table in its block with at least one input and one output
# file, each with its sha256. A status is a word the producer writes; the
# hashes are what an owner holding the raw files can re-verify.
PROVENANCE_HEADING = "### Provenance"
PROVENANCE_KINDS = ("input", "output")
SHA256_HEX = re.compile(r"\b[0-9a-f]{64}\b")
# The contract of a registry entry by status (v0.4.1): one list is the
# single source of instances, and the status decides the fields an entry
# carries. The mini-validator applies no if/then, so the rule lives here and
# is reported under p-contract-shape: an executed entry carries all four
# fields, a designed one none of them.
STATUS_FIELDS = ("document", "sha256", "locator", "number_format")
LOCATOR_OWNER_HELD = "owner-held, not distributable"
NON_RELATIVE_LOCATOR = re.compile(r"^(?:/|~|[A-Za-z]:[\\/]|[A-Za-z][A-Za-z0-9+.-]*://)")


class InputError(Exception):
    """Raised when an input file is missing or lacks a required structure."""


class SelfTestError(Exception):
    """Raised when a self-test case does not give the expected result."""


@dataclass(frozen=True)
class Note:
    target: str
    severity: str
    text: str
    evidence: str

    def sort_key(self) -> tuple[str, str, str, str]:
        return (self.target, self.severity, self.text, self.evidence)


@dataclass(frozen=True)
class Measurement:
    document: str
    gate: str
    magnitude: str
    limit: str
    passed: bool | None  # None = not measured (pending)


# ---------------------------------------------------------------- parsing

# The one reader of fenced blocks (v0.6.0), in the CommonMark rules: a fence
# of three or more backticks or tildes, indented by up to three spaces,
# closed by a line of the same character at least as long. Three readers
# used to know only a backtick fence at column 0, so a '~~~' block or an
# indented one inside a list item went unread.
FENCE_OPEN = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


@dataclass(frozen=True)
class Fence:
    start: int        # 0-based index of the opening line
    end: int          # index of the closing line (the last line if unclosed)
    info: str         # the info string after the opening fence, stripped
    closed: bool


def fence_opening(line: str) -> tuple[str, str] | None:
    """The fence string and info string of an opening line, or None."""
    m = FENCE_OPEN.match(line)
    if m is None or (m.group(1)[0] == "`" and "`" in m.group(2)):
        return None
    return m.group(1), m.group(2).strip()


def fences(lines: list[str]) -> list[Fence]:
    """Every fenced block of the lines, in order."""
    out, i = [], 0
    while i < len(lines):
        opening = fence_opening(lines[i])
        if opening is None:
            i += 1
            continue
        fence, info = opening
        close = re.compile(rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}[ \t]*$")
        end = next((j for j in range(i + 1, len(lines)) if close.match(lines[j])), None)
        out.append(Fence(i, end if end is not None else len(lines) - 1, info, end is not None))
        i = (end if end is not None else len(lines)) + 1
    return out


def fenced_line_indexes(lines: list[str]) -> set[int]:
    """The indexes of the lines that belong to a fenced block, fences included."""
    return {k for f in fences(lines) for k in range(f.start, f.end + 1)}


def blank_fences(text: str) -> str:
    """Replace every fenced block by its line breaks, so that a line number
    measured on the result is the line number of the document."""
    lines = text.split("\n")
    inside = fenced_line_indexes(lines)
    return "\n".join("" if k in inside else line for k, line in enumerate(lines))


def strip_code(text: str) -> str:
    """Remove fenced blocks, inline code spans and link targets.

    A fenced block leaves its line breaks behind, so that a line number
    measured on the stripped text is the line number of the document.
    """
    text = blank_fences(text)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return text


def section(text: str, heading_regex: str, level: int = 2) -> str:
    """Return the body of the first heading matching heading_regex at level."""
    hashes = "#" * level
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        is_heading = re.match(rf"^{hashes} (?!#)", line) is not None
        upper = re.match(rf"^#{{1,{level - 1}}} (?!#)", line) is not None if level > 1 else False
        if inside and (is_heading or upper):
            break
        if is_heading and re.search(heading_regex, line[len(hashes) + 1:]):
            inside = True
            continue
        if inside:
            out.append(line)
    return "\n".join(out)


def parse_tables(text: str) -> list[list[list[str]]]:
    """Return every Markdown table as a list of rows (header first), cells stripped."""
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    lines = text.splitlines()
    fenced = fenced_line_indexes(lines)
    for k, line in enumerate(lines):
        stripped = line.strip()
        if k not in fenced and stripped.startswith("|") and stripped.endswith("|"):
            cells = [c.strip() for c in stripped[1:-1].split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                continue
            current.append(cells)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def first_table(text: str) -> list[list[str]]:
    tables = parse_tables(text)
    if not tables:
        raise InputError("expected table not found")
    return tables[0]


def column(table: list[list[str]], name: str) -> int:
    header = [h.lower() for h in table[0]]
    if name.lower() not in header:
        raise InputError(f"column '{name}' missing from the table with header {table[0]}")
    return header.index(name.lower())


def cell_at(row: list[str], index: int, where: str) -> str:
    """One cell of a table row; a truncated row is malformed input (since
    v0.5.0): it used to raise IndexError and leave with exit 1, the code
    of a blocking note, instead of 2."""
    if index >= len(row):
        raise InputError(f"{where}: a table row has {len(row)} cells, expected at least "
                         f"{index + 1}: | {' | '.join(row)} |")
    return row[index]


def backticked(cell: str) -> list[str]:
    return re.findall(r"`([^`]+)`", cell)


def clean_cell(cell: str) -> str:
    return re.sub(r"[*`]", "", cell).strip()


def prior_ids(text: str) -> list[str]:
    """The ids of the well-formed prior marks of the text, in order."""
    return [pid for pid in PRIOR_MARK.findall(text) if PRIOR_ID.fullmatch(pid)]


def malformed_prior_marks(text: str) -> list[str]:
    """The prior marks whose id breaks the grammar of a registered id."""
    return [m.group(0) for m in PRIOR_MARK.finditer(text) if not PRIOR_ID.fullmatch(m.group(1))]


@dataclass
class RecordedFact:
    """One row of the canon's 'Recorded facts' table: numbers and the
    sections of the prior's method document where each one lives. The row's
    [prior:<id>] mark names the prior those sections belong to (v0.4.0, one
    table for several priors); a row without a mark applies to every prior."""
    numbers: list[str]
    sections: list[str]
    prior_id: str | None = None


@dataclass
class Canon:
    avoid_terms: list[str]
    instantiation_rows: list[str]
    instance_sections: list[str]
    card_fields: list[str]
    limit_tags: list[str]
    components: list[str]
    prior_triggers: list[str]
    recorded_facts: list[RecordedFact]
    efficacy_triggers: list[str] = dataclass_field(default_factory=list)
    # Append-only documents measured by p-efficacy-mark from a declared
    # heading on (v0.5.0): document -> heading line.
    efficacy_starts: dict[str, str] = dataclass_field(default_factory=dict)
    # v0.6.0: the documents of the folder outside every artifact, by glob;
    # the ledgers whose lines after the first n carry the chain; the sha256
    # of each cited section of a prior's method document.
    exempt_documents: list[str] = dataclass_field(default_factory=list)
    chained_ledgers: dict[str, int] = dataclass_field(default_factory=dict)
    section_commitments: list[SectionCommitment] = dataclass_field(default_factory=list)
    # v0.6.0: document -> paths that are declared false positives of p-anonymity.
    accepted_paths: dict[str, list[str]] = dataclass_field(default_factory=dict)
    # v0.6.0: frozen records -> (sha256, the heading the frozen part stops
    # before, or "" for the whole file).
    frozen_files: dict[str, tuple[str, str]] = dataclass_field(default_factory=dict)
    # Rework of v0.6.0: the month names and the one-segment machine roots a
    # cell adds to what p-anonymity knows.
    anonymity: AnonymityTables = dataclass_field(default_factory=lambda: AnonymityTables())


@dataclass(frozen=True)
class AnonymityTables:
    """The canon's additions to p-anonymity (rework of v0.6.0): the month
    names of a language the validator does not carry ('Month names'), and
    the roots of one segment that name a machine here ('Machine roots')."""
    month_names: dict[str, list[str]] = dataclass_field(default_factory=dict)
    machine_roots: list[str] = dataclass_field(default_factory=list)


MONTH_NAMES_HEADING = r"^Month names$"
MACHINE_ROOTS_HEADING = r"^Machine roots$"


def load_anonymity_tables(text: str) -> AnonymityTables:
    """The optional tables 'Month names' (a language code, its twelve month
    names in code spans) and 'Machine roots' (a root like `/scr01`)."""
    where = "canon: the table of month names"
    months: dict[str, list[str]] = {}
    for row in optional_table(text, MONTH_NAMES_HEADING, 3):
        names = backticked(cell_at(row, 1, where))
        if len(names) != MONTHS_PER_YEAR:
            raise InputError(f"{where}: each language lists {MONTHS_PER_YEAR} names in code spans")
        months[clean_cell(cell_at(row, 0, where)).lower()] = names
    where = "canon: the table of machine roots"
    roots = [root for row in optional_table(text, MACHINE_ROOTS_HEADING, 3)
             for root in backticked(cell_at(row, 0, where))]
    shapeless = [root for root in roots if not re.fullmatch(r"/[\w.-]+", root)]
    if shapeless:
        raise InputError(f"{where}: a root is one segment, like `/scr01` (not "
                         f"{', '.join(map(repr, shapeless))})")
    return AnonymityTables(months, roots)


@dataclass(frozen=True)
class SectionCommitment:
    """One row of the canon's 'Section commitments' table: the sha256 of the
    text of one section of a prior's method document, as the section reader
    of p-prior delimits it."""
    prior_id: str
    section: str
    sha256: str


EXEMPT_DOCUMENTS_HEADING = r"^Documents outside the artifact table$"
CHAINED_LEDGERS_HEADING = r"^Chained ledgers$"
SECTION_COMMITMENTS_HEADING = r"^Section commitments$"


def optional_table(text: str, heading: str, level: int) -> list[list[str]]:
    """The rows (header excluded) of the first table under an optional
    heading; an absent heading or an empty table gives no rows."""
    try:
        return first_table(section(text, heading, level))[1:]
    except InputError:
        return []


ACCEPTED_PATHS_HEADING = r"^Accepted paths$"
FROZEN_FILES_HEADING = r"^Frozen records$"


def load_frozen_files(text: str) -> dict[str, tuple[str, str]]:
    """The canon's table of frozen records (v0.6.0): a file, the sha256 of
    its text, and optionally the heading its frozen part stops before (the
    history of an append-only document)."""
    where = "canon: the table of frozen records"
    frozen = {}
    for row in optional_table(text, FROZEN_FILES_HEADING, 3):
        files, digest = backticked(cell_at(row, 0, where)), clean_cell(cell_at(row, 1, where))
        upto = backticked(row[2]) if len(row) > 2 else []
        if len(files) != 1 or not SHA256_HEX.fullmatch(digest):
            raise InputError(f"{where}: each row names one file in a code span and a sha256")
        frozen[files[0]] = (digest, upto[0] if upto else "")
    return frozen


def frozen_part(text: str, upto: str) -> str | None:
    """The frozen part of a record: all of it, or the lines above the
    heading; None when the heading is not a line of the text."""
    if not upto:
        return text
    lines = text.split("\n")
    return "\n".join(lines[:lines.index(upto)]) if upto in lines else None


def load_accepted_paths(text: str) -> dict[str, list[str]]:
    """The canon's table of paths p-anonymity accepts, per document, each
    in a code span, with the reason in a third column."""
    where = "canon: the table of accepted paths"
    accepted: dict[str, list[str]] = {}
    for row in optional_table(text, ACCEPTED_PATHS_HEADING, 3):
        docs, paths = backticked(cell_at(row, 0, where)), backticked(cell_at(row, 1, where))
        if len(docs) != 1 or not paths:
            raise InputError(f"{where}: each row names one document and its paths, in code spans")
        shapeless = [path for path in paths if not accepted_path_entry(path)]
        if shapeless:
            raise InputError(f"{where}: an accepted entry is a path, nothing else (not "
                             f"{', '.join(map(repr, shapeless))})")
        accepted.setdefault(docs[0], []).extend(paths)
    return accepted


def load_exempt_documents(text: str) -> list[str]:
    where = "canon: the table of documents outside the artifact table"
    return [glob for row in optional_table(text, EXEMPT_DOCUMENTS_HEADING, 3)
            for glob in backticked(cell_at(row, 0, where))]


def load_chained_ledgers(text: str) -> dict[str, int]:
    where = "canon: the table of chained ledgers"
    ledgers = {}
    for row in optional_table(text, CHAINED_LEDGERS_HEADING, 3):
        names, count = backticked(cell_at(row, 0, where)), clean_cell(cell_at(row, 1, where))
        if len(names) != 1 or not count.isdigit():
            raise InputError(f"{where}: each row names one ledger in a code span and the "
                             "number of its lines written before the chain")
        ledgers[names[0]] = int(count)
    return ledgers


def load_section_commitments(text: str) -> list[SectionCommitment]:
    where = "canon: the table of section commitments"
    rows = []
    for row in optional_table(text, SECTION_COMMITMENTS_HEADING, 3):
        ids, label = prior_ids(cell_at(row, 0, where)), clean_cell(cell_at(row, 1, where))
        digest = clean_cell(cell_at(row, 2, where))
        if len(ids) != 1 or not SECTION_TOKEN.fullmatch(label) or not SHA256_HEX.fullmatch(digest):
            raise InputError(f"{where}: each row names one prior mark, one section label and "
                             "one sha256")
        rows.append(SectionCommitment(ids[0], label, digest))
    return rows


def split_alternatives(cell: str) -> list[str]:
    """An avoid-table cell such as 'client / sponsor' holds alternatives."""
    return [t.strip() for t in cell.split(AVOID_ALTERNATIVE_SEPARATOR) if t.strip()]


def load_recorded_facts(text: str) -> list[RecordedFact]:
    """The canon's 'Recorded facts' table; a canon without a prior has none."""
    try:
        table = first_table(section(text, r"^Recorded facts$", 2))
    except InputError:
        return []
    facts = []
    where = "canon: the 'Recorded facts' table"
    for row in table[1:]:
        ids = prior_ids(cell_at(row, 1, where))
        # The Number cell is read as numbers ('1,200' is one token), the
        # section cell as section labels.
        facts.append(RecordedFact(
            numbers=NUMBER.findall(clean_cell(row[0])),
            sections=SECTION_TOKEN.findall(clean_cell(cell_at(row, 2, where))),
            prior_id=ids[0] if ids else None))
    return facts


def load_canon(path: Path) -> Canon:
    text = read(path)
    check_canon_version(canon_schema_row_version(text), "the Sections table of the corpus canon")

    def single_column(heading: str, level: int) -> list[str]:
        table = first_table(section(text, heading, level))
        return [clean_cell(r[0]) for r in table[1:]]

    def optional_column(heading: str, level: int) -> list[str]:
        """A canon without a prior needs no trigger list or recorded facts."""
        try:
            return single_column(heading, level)
        except InputError:
            return []

    components_text = section(text, r"^Method components$", 3)
    match = re.search(r":\s*(.+?)\.\s*$", components_text.replace("\n", " ").strip())
    if not match:
        raise InputError("canon: list of method components not found")
    components = [c.strip() for c in match.group(1).split(",") if c.strip()]
    avoid_terms = [t for cell in single_column(r"^Terms to avoid$", 2) for t in split_alternatives(cell)]
    return Canon(
        avoid_terms=avoid_terms,
        instantiation_rows=single_column(r"^Instantiation table rows$", 3),
        instance_sections=single_column(r"^Mandatory sections of an instance$", 3),
        card_fields=single_column(r"^Role card fields$", 3),
        limit_tags=single_column(r"^Origin labels of a limit$", 3),
        components=components,
        prior_triggers=optional_column(r"^Prior-statement triggers$", 3),
        recorded_facts=load_recorded_facts(text),
        efficacy_triggers=optional_column(r"^Efficacy triggers$", 3),
        efficacy_starts=load_efficacy_starts(text),
        exempt_documents=load_exempt_documents(text),
        chained_ledgers=load_chained_ledgers(text),
        section_commitments=load_section_commitments(text),
        accepted_paths=load_accepted_paths(text),
        frozen_files=load_frozen_files(text),
        anonymity=load_anonymity_tables(text),
    )


EFFICACY_STARTS_HEADING = r"^Efficacy mark in append-only documents$"


def load_efficacy_starts(text: str) -> dict[str, str]:
    """The canon's optional table of append-only documents the efficacy gate
    reads from a declared heading on: the units above it are history,
    exempt the way the frozen ledger is exempt from the vocabulary."""
    try:
        table = first_table(section(text, EFFICACY_STARTS_HEADING, 3))
    except InputError:
        return {}
    starts = {}
    for row in table[1:]:
        document, heading = (backticked(cell_at(row, i, "the efficacy-mark start table"))
                             for i in (0, 1))
        if len(document) != 1 or len(heading) != 1:
            raise InputError("canon: each row of the efficacy-mark start table names one "
                             "document and one heading, each in a code span")
        starts[document[0]] = heading[0]
    return starts


# Keys of the JSON canon (emitted by the scaffold) that this validator
# consumes; the scaffold writes them all, as empty lists for a new cell.
JSON_CANON_KEYS = ("terms to avoid", "instantiation table rows",
                   "mandatory sections", "role card fields", "origin labels",
                   "method components", "prior-statement triggers",
                   "recorded facts")
# Optional keys of the JSON canon: added after cells were already running
# (v0.4.0), so a canon without them still loads, with the list empty.
JSON_CANON_OPTIONAL_KEYS = ("efficacy triggers", "documents outside the artifact list")
# The canon schema version this validator consumes (v0.3.1): a
# canon that declares a different version is refused, not misread — the
# requirement the recipe's validator step states. The markdown corpus
# canon declares it in the "Canon schema" row of its Sections table; a
# JSON canon declares it in the top-level "version" field.
CANON_SCHEMA_VERSION = "v1"


def check_canon_version(version: str | None, source: str) -> None:
    if version is None:
        raise InputError(f"canon: {source} does not declare the canon schema "
                         f"version (expected '{CANON_SCHEMA_VERSION}')")
    if version != CANON_SCHEMA_VERSION:
        raise InputError(f"canon: this validator reads canon schema version "
                         f"'{CANON_SCHEMA_VERSION}', {source} declares '{version}'")


def canon_schema_row_version(text: str) -> str | None:
    """The version declared in the 'Canon schema' row of the Sections table
    (the first table of the corpus canon)."""
    for row in first_table(text)[1:]:
        if clean_cell(row[0]).lower() == "canon schema":
            return clean_cell(row[2]) if len(row) > 2 else ""
    return None


def load_canon_json(path: Path) -> Canon:
    """Load the Canon from the JSON the scaffold emits (builtin-json-canon)."""
    try:
        data = json.loads(read(path))
    except json.JSONDecodeError as exc:
        raise InputError(f"canon: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
    if not isinstance(data, dict):
        raise InputError("canon: the JSON canon has to be an object")
    check_canon_version(data.get("version"), "the JSON canon")
    missing = [key for key in JSON_CANON_KEYS if key not in data]
    if missing:
        raise InputError(f"canon: JSON canon misses the sections {missing}")
    for key in (*JSON_CANON_KEYS, *(k for k in JSON_CANON_OPTIONAL_KEYS if k in data)):
        if key == "recorded facts":
            continue
        if not isinstance(data[key], list) or not all(isinstance(v, str) for v in data[key]):
            raise InputError(f"canon: section '{key}' has to be a list of strings")
    return Canon(
        avoid_terms=[t for cell in data["terms to avoid"] for t in split_alternatives(cell)],
        instantiation_rows=data["instantiation table rows"],
        instance_sections=data["mandatory sections"],
        card_fields=data["role card fields"],
        limit_tags=data["origin labels"],
        components=data["method components"],
        prior_triggers=data["prior-statement triggers"],
        recorded_facts=json_recorded_facts(data["recorded facts"]),
        efficacy_triggers=data.get("efficacy triggers", []),
        exempt_documents=data.get("documents outside the artifact list", []),
    )


JSON_FACT_FIELDS = ("number", "context", "section")


def json_recorded_facts(items: object) -> list[RecordedFact]:
    """The 'recorded facts' of a JSON canon: the numbers the cell itself
    states about registered priors, each with the sections of that prior's
    method document where it lives (v0.4.0 rework: the list used to have to
    be empty, which left a cell no way to cite a prior number once the gate
    required a row). The prior is the [prior:<id>] mark in the context, as
    in the markdown table; a fact without a mark applies to every prior."""
    expected = ('a list of objects {"number": "18", "context": "roles with a card '
                '[prior:<id>]", "section": "1.1"}')
    if not isinstance(items, list):
        raise InputError(f"canon: 'recorded facts' has to be {expected}")
    facts = []
    for i, item in enumerate(items):
        if (not isinstance(item, dict) or set(item) != set(JSON_FACT_FIELDS)
                or not all(isinstance(item[key], str) for key in JSON_FACT_FIELDS)):
            raise InputError(f"canon: 'recorded facts' item {i} is malformed; expected {expected}")
        numbers, sections = NUMBER.findall(item["number"]), SECTION_TOKEN.findall(item["section"])
        if not numbers or not sections:
            raise InputError(f"canon: 'recorded facts' item {i} needs a number in 'number' "
                             f"and a section label in 'section'; expected {expected}")
        ids = prior_ids(item["context"])
        facts.append(RecordedFact(numbers, sections, ids[0] if ids else None))
    return facts


@dataclass
class Artifact:
    name: str
    files: list[str]
    owner: str
    deps: list[str]
    schema: str = ""  # first *.schema.json cited in the Schema cell, if any
    proposed: bool = False  # declared but not yet produced (v0.3.0)
    # The gates the artifact list assigns (v0.5.0: the one source of the
    # map from gate to artifact; the gate table's Artifact column mirrors it).
    gates: list[str] = dataclass_field(default_factory=list)
    # Every raw field, for the placeholder check of p-references (v0.5.0).
    fields: list[str] = dataclass_field(default_factory=list)
    # The command that produces the artifact (a JSON record's 'command',
    # v0.6.0: resolved against the paths it names, never run).
    command: str = ""


def column_if_present(table: list[list[str]], name: str) -> int | None:
    return column(table, name) if name.lower() in [h.lower() for h in table[0]] else None


def load_artifact_table(table: list[list[str]]) -> dict[str, Artifact]:
    i_name, i_owner = column(table, "Artifact"), column(table, "Owner")
    i_deps, i_gates = column(table, "Depends on"), column(table, "Gates")
    i_file, i_schema = column_if_present(table, "File"), column_if_present(table, "Schema")
    artifacts: dict[str, Artifact] = {}
    where = "artifacts: the artifact table"
    for row in table[1:]:
        names = backticked(cell_at(row, i_name, where))
        if not names:
            continue
        cells = [cell_at(row, i, where) for i in (i_owner, i_deps, i_gates)]
        files = backticked(cell_at(row, i_file, where)) if i_file is not None else []
        deps = [] if cells[1].strip() in NO_DEPENDENCY else backticked(cells[1])
        refs = [r for r in backticked(cell_at(row, i_schema, where)) if r.endswith(".schema.json")] \
            if i_schema is not None else []
        artifacts[names[0]] = Artifact(names[0], files, clean_cell(cells[0]).lower(), deps,
                                       refs[0] if refs else "", gates=backticked(cells[2]),
                                       fields=list(row))
    return artifacts


def load_artifact_records(data: object) -> dict[str, Artifact]:
    """Load the artifacts from the JSON list the scaffold emits."""
    if not isinstance(data, list) or not all(isinstance(rec, dict) for rec in data):
        raise InputError("artifacts: the JSON artifact list has to be a list of objects")
    artifacts: dict[str, Artifact] = {}
    for rec in data:
        if not isinstance(rec.get("name"), str) or not rec["name"]:
            raise InputError("artifacts: every record needs a non-empty string 'name'")
        paths, deps, gates = (rec.get(key, []) for key in ("paths", "depends_on", "gates"))
        if not all(isinstance(value, list) for value in (paths, deps, gates)):
            raise InputError(f"artifacts: 'paths', 'depends_on' and 'gates' of '{rec['name']}' "
                             "have to be lists")
        schema = rec.get("schema")
        schema = schema if isinstance(schema, str) and schema.endswith(".schema.json") else ""
        owner = rec.get("owner", "")
        proposed = rec.get("proposed", False)
        if not isinstance(proposed, bool):
            raise InputError(f"artifacts: 'proposed' of '{rec['name']}' has to be a boolean")
        fields = [str(value) for value in (rec["name"], owner, *paths, *deps, *gates)]
        command = rec.get("command")
        artifacts[rec["name"]] = Artifact(rec["name"], list(paths), str(owner).lower(),
                                         list(deps), schema, proposed, [str(g) for g in gates],
                                         fields, command if isinstance(command, str) else "")
    return artifacts


def schema_refs(artifacts: dict[str, Artifact]) -> list[tuple[str, str]]:
    """(artifact, *.schema.json) pairs cited by the artifact documents."""
    return [(artifacts[name].name, artifacts[name].schema)
            for name in sorted(artifacts) if artifacts[name].schema]


def schema_ref_hits(refs: list[tuple[str, str]], folder: Path) -> list[str]:
    """Cited *.schema.json paths must exist and parse.

    An artifact without a schema (or a cell that says "free text") passes:
    the gate measures the promise a schema cell makes, not the absence of a
    schema.
    """
    hits = []
    for name, ref in refs:
        path = folder / ref
        if not path.exists():
            hits.append(f"{name}: schema '{ref}' does not exist")
            continue
        try:
            json.loads(read(path))
        except json.JSONDecodeError as exc:
            hits.append(f"{name}: schema '{ref}' is not valid JSON ({exc.msg})")
    return hits


def alias_target(target: str) -> str:
    """Map a note target written with the v0.1 vocabulary to its v0.2 name."""
    return ARTIFACT_ALIASES.get(target, target)


def validate_registry(data: object) -> dict:
    """Check the shape of an already-parsed instance registry."""
    if not isinstance(data, dict) or not isinstance(data.get("instances"), list):
        raise InputError("registry: expected an object with an 'instances' list")
    for i, inst in enumerate(data["instances"]):
        if not isinstance(inst, dict) or not isinstance(inst.get("id"), str) or not inst["id"]:
            raise InputError(f"registry: instance {i} has no non-empty string 'id'")
    return data


def load_registry(path: Path) -> dict:
    try:
        data = json.loads(read(path))
    except json.JSONDecodeError as exc:
        raise InputError(f"registry: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
    return validate_registry(data)


def check_layout_keys(override: dict, artifacts: dict) -> None:
    """Refuse a layout key this validator never reads (v0.4.0):
    a misspelled key would otherwise leave the default in force in silence."""
    for where, keys, known in (("top-level", override, LAYOUT_TOP_KEYS),
                               ("'artifacts'", artifacts, LAYOUT_ARTIFACT_KEYS)):
        unknown = sorted(str(key) for key in keys if key not in known)
        if unknown:
            raise InputError(f"layout: unknown {where} key(s) {', '.join(map(repr, unknown))}; "
                             f"the known {where} keys are {', '.join(known)}")


def mixed_parsers_message(base: dict, gates: dict) -> str:
    """Name the gates a layout's map leaves on the default parser: a cell
    layout from before a gate existed (p-efficacy-mark, v0.4.0) lacks it."""
    left = sorted(gate for gate in base["gates"] if gate not in gates)
    hint = (f"; gates the layout does not map, left on the default parser: {', '.join(left)} "
            "(add them to the layout's gate map)" if gates and left else "")
    return ("layout: the merged gate map names more than one parser; "
            "a layout runs on exactly one of them" + hint)


def merge_domain_assertions_layout(merged: dict, override: dict) -> None:
    """Merge the optional cell-owned assertion config path."""
    if "domain-assertions" not in override:
        return
    assertions = override["domain-assertions"]
    if not isinstance(assertions, str) or not assertions:
        raise InputError("layout: 'domain-assertions' has to be a non-empty path string")
    merged["domain-assertions"] = assertions


def merge_external_roots_layout(merged: dict, override: dict) -> None:
    """Carry explicit roots; CheckerCore validates them against the cell once."""
    if "external-roots" in override:
        merged["external-roots"] = override["external-roots"]


def merge_finalization_layout(merged: dict, override: dict) -> None:
    """Merge a positive bound for producer/validator convergence cycles."""
    if "finalization-max-iterations" not in override:
        return
    max_iterations = override["finalization-max-iterations"]
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int) or max_iterations < 1:
        raise InputError("layout: 'finalization-max-iterations' has to be a positive integer")
    merged["finalization-max-iterations"] = max_iterations


def merge_layout(base: dict, override: dict) -> dict:
    """Overlay a layout file onto the default layout, validating its shape."""
    if not isinstance(override, dict) or override.get("version") != base["version"]:
        raise InputError("layout: expected an object with 'version' equal to "
                         f"{base['version']}")
    artifacts = override.get("artifacts", {})
    gates = override.get("gates", {})
    if not isinstance(artifacts, dict) or not isinstance(gates, dict):
        raise InputError("layout: 'artifacts' and 'gates' have to be objects")
    check_layout_keys(override, artifacts)
    for gate, parser in gates.items():
        if gate not in base["gates"]:
            raise InputError(f"layout: gate '{gate}' is not one of the builtin gates")
        if parser not in PARSERS:
            raise InputError(f"layout: gate '{gate}' asks for the '{parser}' parser; "
                             f"available parsers are 'builtin-markdown' and "
                             f"'builtin-json-canon'")
    merged = dict(base)
    merged["artifacts"] = {**base["artifacts"], **artifacts}
    merged["gates"] = {**base["gates"], **gates}
    if len(set(merged["gates"].values())) != 1:
        raise InputError(mixed_parsers_message(base, gates))
    if "registry" in override:
        if not isinstance(override["registry"], str):
            raise InputError("layout: 'registry' has to be a path string")
        merged["registry"] = override["registry"]
    if "domain-results" in override:
        results = override["domain-results"]
        if not isinstance(results, list) or not all(isinstance(p, str) for p in results):
            raise InputError("layout: 'domain-results' has to be a list of path strings "
                             "(the result files the cell's domain gates write)")
        merged["domain-results"] = list(results)
    merge_domain_assertions_layout(merged, override)
    merge_external_roots_layout(merged, override)
    merge_finalization_layout(merged, override)
    if "version-label" in override:
        if not isinstance(override["version-label"], str) or not override["version-label"]:
            raise InputError("layout: 'version-label' has to be a non-empty string (e.g. 'v2')")
        merged["version-label"] = override["version-label"]
    return merged


def layout_parser(layout: dict) -> str:
    """The single parser the layout's gate map names."""
    parsers = set(layout["gates"].values())
    if len(parsers) != 1:
        raise InputError("layout: the gate map has to name exactly one parser "
                         f"({', '.join(PARSERS)})")
    return parsers.pop()


def check_parser_extension(parser: str, layout: dict) -> None:
    """A parser reads one file kind: markdown or JSON, never a mix."""
    expected = ".json" if parser == "builtin-json-canon" else ".md"
    for key in ("canon", "artifacts"):
        path = layout["artifacts"][key]
        if not path.endswith(expected):
            raise InputError(f"layout: the '{parser}' parser reads '{expected}' files; "
                             f"the '{key}' artifact is '{path}'")


# ------------------------------------------------- mini schema validator

def schema_keyword_set(schema: object, found: set[str] | None = None) -> set[str]:
    """Every keyword used in schema position; the names inside 'properties'
    are field names, not keywords, so the census never reports them."""
    if found is None:
        found = set()
    if not isinstance(schema, dict):
        return found
    found.update(str(key) for key in schema)
    for key, value in schema.items():
        if key == "properties" and isinstance(value, dict):
            for subschema in value.values():
                schema_keyword_set(subschema, found)
        elif key in ("items", "oneOf"):
            subschemas = value if isinstance(value, list) else [value]
            for subschema in subschemas:
                schema_keyword_set(subschema, found)
        elif key == "additionalProperties" and isinstance(value, dict):
            schema_keyword_set(value, found)
    return found


def unsupported_keywords(schema: object) -> list[str]:
    return sorted(k for k in schema_keyword_set(schema) if k not in SUPPORTED_KEYWORDS)


def type_matches(value: object, expected: str) -> bool:
    if expected == "object":
        return isinstance(value, dict)
    if expected == "array":
        return isinstance(value, list)
    if expected == "string":
        return isinstance(value, str)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)
    if expected == "boolean":
        return isinstance(value, bool)
    if expected == "null":
        return value is None
    return True


def one_of_hits(value: object, schema: dict, path: str) -> list[str]:
    """Validate oneOf, retaining branch paths when zero or several branches match."""
    outcomes = [check_against_schema(value, branch, f"{path}.oneOf[{index}]")
                for index, branch in enumerate(schema["oneOf"])]
    if sum(not branch_hits for branch_hits in outcomes) == 1:
        return []
    matched = sum(not branch_hits for branch_hits in outcomes)
    hits = [f"{path}: expected exactly one oneOf branch to match ({matched} matched)"]
    return hits + [hit for branch_hits in outcomes for hit in branch_hits]


def check_against_schema(value: object, schema: dict, path: str) -> list[str]:
    """Apply the supported subset of JSON Schema; unknown keywords are ignored
    here (they are a note of the keyword census, never a silent pass)."""
    hits: list[str] = []
    if "oneOf" in schema:
        hits = one_of_hits(value, schema, path)
        if hits:
            return hits
    if "type" in schema:
        types = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(type_matches(value, t) for t in types):
            hits.append(f"{path}: expected type {' or '.join(map(str, types))}")
            return hits
    if "enum" in schema and value not in schema["enum"]:
        hits.append(f"{path}: {value!r} is not one of the allowed values")
    if "pattern" in schema and isinstance(value, str) and not re.search(schema["pattern"], value):
        hits.append(f"{path}: {value!r} does not match the required pattern")
    if ("minimum" in schema and isinstance(value, (int, float))
            and not isinstance(value, bool) and value < schema["minimum"]):
        hits.append(f"{path}: {value} is below the minimum {schema['minimum']}")
    if isinstance(value, dict):
        for required in schema.get("required", []):
            if required not in value:
                hits.append(f"{path}: required field '{required}' is missing")
        properties = schema.get("properties", {})
        additional = schema.get("additionalProperties")
        for key in sorted(value):
            if key in properties:
                continue
            if additional is False:
                hits.append(f"{path}: unknown field '{key}'")
            elif isinstance(additional, dict):
                hits += check_against_schema(value[key], additional, f"{path}.{key}")
        for key in sorted(properties):
            if key in value:
                hits += check_against_schema(value[key], properties[key], f"{path}.{key}")
    if isinstance(value, list) and isinstance(schema.get("items"), dict):
        for i, item in enumerate(value):
            hits += check_against_schema(item, schema["items"], f"{path}[{i}]")
    return hits


def validate_data_text(text: str, schema: dict, origin: str,
                       schema_path: Path | None = None) -> list[str]:
    """Validate JSON with the full engine, retaining the established hit shape."""
    schema_origin = str(schema_path) if schema_path is not None else origin
    if isinstance(schema, dict) and "$schema" not in schema:
        # Legacy validate_data_text callers predate mandatory draft declarations.
        schema = {**schema, "$schema": schema_engine.DRAFT7}
    result = schema_engine.validate_instance(text, schema, schema_origin)
    metaschema = [f"{origin}: metaschema {error}" for error in result.metaschema_errors]
    if schema_path is not None and schema_origin != origin:
        prefix = f"{schema_origin}: "
        hits = [origin + error.removeprefix(schema_origin) if error.startswith(prefix) else error
                for error in result.instance_errors]
    else:
        hits = list(result.instance_errors)
    return metaschema + hits


def no_repeated_keys(pairs: list[tuple[str, object]], repeated: list[str]) -> dict:
    """An object of a JSON document, its repeated keys recorded (v0.6.0: the
    last value used to win in silence)."""
    keys = [key for key, _ in pairs]
    repeated += sorted({key for key in keys if keys.count(key) > 1})
    return dict(pairs)


def role_name(card: Path) -> str:
    """Role name from the card title '# Role card: <name>'."""
    content = read(card)
    first = content.splitlines()[0] if content else ""
    m = re.match(r"^# Role card: (.+)$", first)
    if not m:
        raise InputError(f"card {card.name} has no title '# Role card: name'")
    return m.group(1).strip().lower()


def read(path: Path) -> str:
    """The text of a file under the one hash policy of the material (v0.6.0):
    UTF-8, a byte-order mark dropped, every line break read as LF. Every
    sha256 the instrument computes (documents, --case, rubric, validator)
    is the sha256 of this text, so a CRLF checkout or a BOM changes no pin."""
    try:
        return path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise InputError(f"could not read {path.name}: {exc.strerror}") from exc
    except UnicodeDecodeError as exc:
        # Since v0.4.0: undecodable bytes are a tool failure (exit 2),
        # never a finding about the document's content.
        raise InputError(f"could not decode {path.name} as UTF-8 at byte {exc.start} "
                         f"({exc.reason}); the documents are read as UTF-8 only") from exc


# ---------------------------------------------------------------- checks

ABS_PATH = re.compile(rf"(?<![{WORD_CHARS}.\]/~-])/(?:[{WORD_CHARS}.-]+/)+[{WORD_CHARS}.-]*|~/|\b[A-Z]:\\")
ISO_DATE = re.compile(r"\b(?:19|20)\d{2}-\d{2}-\d{2}\b")
DMY_DATE = re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4}\b")
# The languages whose month names the validator carries (rework of v0.6.0:
# English, Portuguese and Spanish since v0.6.0, French, German and Italian
# added). A language a brief declares outside these needs the canon's table
# 'Month names', or the dates in it are pending by name.
MONTHS_PER_YEAR = 12
BUILTIN_MONTHS = {
    "en": "January February March April May June July August September October November December "
          "Jan Feb Mar Apr Jun Jul Aug Sep Sept Oct Nov Dec",
    "pt": "janeiro fevereiro mar\u00e7o abril maio junho julho agosto setembro outubro novembro "
          "dezembro",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre setiembre octubre "
          "noviembre diciembre",
    "fr": "janvier f\u00e9vrier mars avril mai juin juillet ao\u00fbt septembre octobre novembre "
          "d\u00e9cembre",
    "de": "Januar Februar M\u00e4rz April Mai Juni Juli August September Oktober November Dezember",
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre "
          "dicembre",
}


def month_alternation(names: list[str]) -> str:
    """A regex group of month names, longest first, whole words only."""
    unique = sorted({n for n in names}, key=lambda n: (-len(n), n))
    return "(?:" + "|".join(re.escape(n) for n in unique) + r")\b"


def named_date_pattern(month: str) -> re.Pattern[str]:
    """A date with the month's name, day first ('29 October 2026', '29 de
    outubro de 2026', '29. Oktober 2026') or month first ('October 29, 2026')."""
    return re.compile(rf"\b\d{{1,2}}\.?\s+(?:de\s+)?{month}\.?,?\s+(?:de\s+)?(?:19|20)\d{{2}}\b"
                      rf"|\b{month}\.?\s+\d{{1,2}},?\s+(?:19|20)\d{{2}}\b", re.I)


MONTH = month_alternation([n for names in BUILTIN_MONTHS.values() for n in names.split()])
MADE_ON = re.compile(rf"\b(?:made|written|generated)\s+on\s+(?:\d|{MONTH})", re.I)
# Since v0.5.0: the forms the gate let through — a date written with the
# month's name ("29 October 2026", "October 29, 2026", "Oct 29 2026") or
# with dots ("29.10.2026"), an absolute path of one segment under a common
# root ("/tmp", "/scratch"), a file URL, and a home folder by user name
# ("~joe/work"). A month and a year with no day is not a date.
NAMED_DATE = named_date_pattern(MONTH)
# v0.6.0: a date year first with slashes, a UNC path, an e-mail address and
# a host name under a private suffix (the forms the panel let through).
YMD_SLASH_DATE = re.compile(r"\b(?:19|20)\d{2}/\d{1,2}/\d{1,2}\b")
UNC_PATH = re.compile(r"\\\\[A-Za-z0-9_.$-]+\\[^\s\\`|]+")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+\b")
HOSTNAME = re.compile(r"\b[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)*\.(?:local|lan|internal|intranet|corp)\b", re.I)
HASHED_ENTRY = re.compile(r"^sha256:([0-9a-f]{64})$")
DOTTED_DATE = re.compile(r"\b\d{1,2}\.\d{1,2}\.(?:19|20)\d{2}\b")
ROOT_SEGMENT = re.compile(rf"(?<![{WORD_CHARS}.\]/~-])/(?:tmp|etc|home|users?|usr|var|opt|root"
                          rf"|srv|mnt|media|scratch|data|proj|private|Volumes)(?![{WORD_CHARS}./-])",
                          re.I)
FILE_URL = re.compile(r"\bfile:/+", re.I)
# A tilde after a tilde is a fence ('~~~python'), not a home folder (v0.6.0).
USER_HOME = re.compile(rf"(?<![{WORD_CHARS}/~])~[a-z_][a-z0-9_.-]*", re.I)
# An HTML comment hides text from every reader but this gate (v0.6.0).
HTML_TAG = re.compile(r"<!--|</?[A-Za-z][A-Za-z0-9-]*(?:\s[^<>\n]*)?/?>")
# A number with optional decimal/thousands separators; a group joined by a
# no-break space or a narrow no-break space is a thousands group.
NUMBER = re.compile(r"\d{1,3}(?:[\u00A0\u202F]\d{3})+(?![\d.,])|\d+(?:[.,]\d+)*")
# A number written in this production's documents, as the prior-number gate
# reads it: a digit attached to a letter is a name ('p95', 'v1', 'D6', 'E1'),
# not a count. The prior's own document keeps the plain NUMBER reading.
DOCUMENT_NUMBER = re.compile(rf"(?<![{WORD_CHARS}.,])(?:{NUMBER.pattern})")
# A reference to a section of the prior's method document ('section 2.1',
# 'sections 1.10 and 4.14', 'step 16'): checked as a section label that has
# to exist there, not as a number that needs a recorded fact.
# A continuation label ('and 4.14') is taken only when what follows it is
# punctuation, the end, another connector or 'of' — never another word: in
# 'section 1.4 and 7 rounds' the 7 counts rounds (re-review of v0.4.0).
SECTION_REF = re.compile(r"\b(?:sections?|steps?)\s+(\d+(?:\.\d+)*(?:(?:\s*,\s*|\s+and\s+|\s+or\s+)"
                         r"\d+(?:\.\d+)*(?=\s*(?:[,.;:)\]]|$)|\s+(?:and|or|of)\b))*)", re.I)
# The two spaces of a formatted reading: a value
# only meets a value, a literal only meets a literal.
VALUE_TAG, LITERAL_TAG = "value:", "literal:"
PLURAL_SUFFIX = "(?:s|es)?"


def word_pattern(term: str) -> str:
    """Whole-word, plural-tolerant pattern for an avoid-word or identifier."""
    return rf"(?<![{WORD_CHARS}]){re.escape(term)}{PLURAL_SUFFIX}(?![{WORD_CHARS}])"


def count_avoid_terms(text: str, terms: list[str]) -> list[tuple[str, int]]:
    body = strip_code(text)
    found = []
    for term in terms:
        n = len(re.findall(word_pattern(term), body, flags=re.I))
        if n:
            found.append((term, n))
    return found


def anonymity_hits(text: str, forbidden: list[str] | None, accepted: tuple[str, ...] = (),
                   extra: tuple[tuple[str, re.Pattern[str]], ...] = ()) -> list[str]:
    """The paths, dates, addresses and forbidden identifiers of a text. A
    path the canon accepts for the document is dropped by equality with the
    whole match (rework of v0.6.0); nothing is blanked before the checks, so
    an accepted entry hides no identifier and no date. 'extra' holds the
    canon's own forms, each with its kind ('absolute path', 'date')."""
    paths = (ABS_PATH, ROOT_SEGMENT, FILE_URL, USER_HOME, UNC_PATH)
    # The closing pass of v0.6.0: a sentence's final period is no part of
    # the path it ends ('/usr/share/doc.' is the accepted '/usr/share/doc').
    hits = [f"absolute path '{m.group(0)}'" for pattern in paths for m in pattern.finditer(text)
            if m.group(0).rstrip(".") not in accepted]
    hits += [f"{kind} '{m.group(0)}'" for kind, pattern in extra for m in pattern.finditer(text)
             if m.group(0).rstrip(".") not in accepted]
    hits += [f"date '{m.group(0)}'" for pattern in (ISO_DATE, DMY_DATE, NAMED_DATE, DOTTED_DATE,
                                                    YMD_SLASH_DATE)
             for m in pattern.finditer(text)]
    hits += [f"authoring date '{m.group(0)}'" for m in MADE_ON.finditer(text)]
    hits += [f"e-mail address '{m.group(0)}'" for m in EMAIL.finditer(text)]
    hits += [f"host name '{m.group(0)}'" for m in HOSTNAME.finditer(text)]
    return hits + forbidden_hits(text, forbidden or [])


TABLE_TOKEN = re.compile(r"[|:-]+")


def anonymity_scope(text: str) -> str:
    """The text p-anonymity reads (v0.6.0): an interpreter line ('#!') on
    line 1 is no path of a machine and is blanked, the line numbers kept.
    The paths the canon accepts are dropped by anonymity_hits, by equality."""
    lines = text.split("\n")
    if lines and lines[0].startswith("#!"):
        lines[0] = ""
    return "\n".join(lines)


def canon_anonymity_patterns(tables: AnonymityTables) -> tuple[tuple[str, re.Pattern[str]], ...]:
    """The forms the canon adds to p-anonymity (rework of v0.6.0): a date
    with a month name of a language it lists, and a root of one segment it
    names. A root of one segment the canon does not name is read only when
    another segment follows (ABS_PATH) or it is one of ROOT_SEGMENT's."""
    out = []
    months = [name for names in tables.month_names.values() for name in names]
    if months:
        out.append(("date", named_date_pattern(month_alternation(months))))
    if tables.machine_roots:
        roots = "|".join(re.escape(r) for r in sorted(tables.machine_roots, key=len, reverse=True))
        out.append(("absolute path", re.compile(
            rf"(?<![{WORD_CHARS}.\]/~-])(?:{roots})(?![{WORD_CHARS}.-])")))
    return tuple(out)


BRIEF_LANGUAGES = re.compile(r"^Languages?:\s*(.*)$", re.M)
LANGUAGE_GATE = "p-anonymity-language"
LANGUAGE_LIST = re.compile(r"[a-z]{2}(?:,\s*[a-z]{2})*")


def brief_languages(text: str) -> list[str]:
    """The languages a brief declares on its line 'Languages: en, pt' (ISO
    639-1 codes); a line of another shape is a tool failure, never ignored."""
    m = BRIEF_LANGUAGES.search(text)
    if m is None:
        return []
    value = m.group(1).strip()
    if not LANGUAGE_LIST.fullmatch(value):
        raise InputError(f"brief: the line 'Languages:' lists two-letter codes separated by "
                         f"commas ('en, pt'), not {value!r}")
    return [code.strip() for code in value.split(",")]


def accepted_path_entry(path: str) -> bool:
    """An entry of 'Accepted paths' is a path and nothing else (rework of
    v0.6.0): the whole entry has the shape of an absolute, root or UNC path."""
    return any(pattern.fullmatch(path) for pattern in (ABS_PATH, ROOT_SEGMENT, UNC_PATH))


def forbidden_hits(text: str, forbidden: list[str]) -> list[str]:
    """The identifiers of the external list found in the text. An entry
    'sha256:<hex>' (v0.6.0) is compared with the sha256 of each word of the
    text, lowercased, so a list can measure without containing what it
    forbids; such an entry matches one word, never a phrase."""
    hashed = {m.group(1) for item in forbidden if (m := HASHED_ENTRY.match(item))}
    words = {sha256_text(w.lower().strip(".-")) for w in re.findall(rf"[{WORD_CHARS}.@-]+", text)} if hashed else set()
    hits = ["forbidden identifier (from the external list, by its sha256)"
            for digest in sorted(hashed & words)]
    for item in forbidden:
        if HASHED_ENTRY.match(item):
            continue
        pattern = rf"(?<![{WORD_CHARS}]){re.escape(item)}(?![{WORD_CHARS}])"
        if re.search(pattern, text, flags=re.I):
            hits.append("forbidden identifier (from the external list)")
    return hits


def form_hits(text: str) -> list[str]:
    hits = [f"HTML tag '{m.group(0)}'" for m in HTML_TAG.finditer(strip_code(text))]
    for fence in fences(text.splitlines()):
        if fence.info != "text":
            hits.append(f"fenced block without the text mark at line {fence.start + 1}")
        if not fence.closed:
            hits.append("unclosed fenced block")
    return hits


def text_units(text: str) -> list[tuple[int, str]]:
    """Split Markdown into units (paragraph, list item, table row) with their first line.

    The prior-number gate first worked per line and missed a number whose
    sentence wrapped onto the line carrying the [prior:<id>] marker (caught
    by the sensitivity test); units fix that at the root.
    """
    units: list[tuple[int, str]] = []
    start, buf = 0, []
    for n, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        new_unit = (not stripped or stripped.startswith("|")
                    or re.match(r"^\s*(?:[-*]|\d+\.)\s", line) is not None or line.startswith("#"))
        if new_unit and buf:
            units.append((start, " ".join(buf)))
            buf = []
        if stripped:
            if not buf:
                start = n
            buf.append(stripped)
            if stripped.startswith("|") or line.startswith("#"):
                units.append((start, " ".join(buf)))
                buf = []
    if buf:
        units.append((start, " ".join(buf)))
    return units


def _decimal_text(digits: str) -> str | None:
    try:
        return format(Decimal(digits).normalize(), "f")
    except InvalidOperation:
        return None


def format_value(token: str, number_format: str) -> str | None:
    """The one value of a token in a declared number format, or None when
    the token does not parse in it (a separator counts as thousands only
    before groups of exactly three digits: '1.10' is no comma-decimal
    number, it is a section number)."""
    grouped = re.sub(r"[\u00A0\u202F]", "", token)
    if grouped != token:
        return _decimal_text(grouped)
    thousands, decimal = FORMAT_SEPARATORS[number_format]
    parts = token.split(decimal)
    if len(parts) > 2 or (len(parts) == 2 and thousands in parts[1]):
        return None
    groups = parts[0].split(thousands)
    if len(groups) > 1 and (not all(len(g) == 3 for g in groups[1:])
                            or not 1 <= len(groups[0]) <= 3):
        return None
    return _decimal_text("".join(groups) + ("." + parts[1] if len(parts) == 2 else ""))


def number_readings(token: str, number_format: str | None = None) -> set[str]:
    """Every value a number token can denote, as canonical decimal text.

    With a declared format (v0.4.0) the token has one value
    reading, in that format, or its literal spelling only when it does not
    parse there \u2014 so a comma-decimal '1.200' is 1200 and never 1.2, and
    '1.10' still matches itself. Values and literals live in separate
    spaces (tagged), so the value 1.2 never meets the literal '1.2' of a
    section number (rework of the v0.4.0 review). Without a format (legacy:
    a prior registered before the format was declared) the token is read
    both ways plus its literal, untagged, so that '0.546' equals '0,546' and
    '1,200' equals '1.200'. '39' never equals '139' or '0,39'.
    """
    if number_format is not None:
        value = format_value(token, number_format)
        return {VALUE_TAG + value} if value is not None else {LITERAL_TAG + token}
    readings = {token}
    for name in NUMBER_FORMATS:
        value = format_value(token, name)
        if value is not None:
            readings.add(value)
    return readings


def document_readings(token: str, case_format: str | None) -> set[str]:
    """The readings of a number written in this production's documents.

    Against a prior with a declared format, the document token is read in
    the documents' own format plus its literal spelling (the literal is what
    meets a section number that does not parse in the prior's format, and
    only another literal); a legacy prior keeps the two-way reading on both
    sides."""
    if case_format is None:
        return number_readings(token)
    return number_readings(token, DOCUMENT_NUMBER_FORMAT) | {LITERAL_TAG + token}


def case_number_index(case_text: str, number_format: str | None = None) -> set[str]:
    """All readings of every number in the case method document."""
    index: set[str] = set()
    for token in NUMBER.findall(case_text):
        index |= number_readings(token, number_format)
    return index


def trigger_pattern(trigger: str) -> str:
    """Whole-word pattern of a prior-statement trigger; plurals do not match
    ('prior instances' is not the trigger 'prior instance')."""
    words = [re.escape(word) for word in trigger.split()]
    return rf"(?<![{WORD_CHARS}])" + r"\s+".join(words) + rf"(?![{WORD_CHARS}])"


def prior_mark_hits(text: str, triggers: list[str]) -> list[str]:
    """Every unit that talks about a registered prior carries [prior:<id>].

    Kept from the first review: a qualitative claim about the prior, absent
    from the prior's document, passed every gate because only numeric claims
    had to be marked (regression turned into a gate). The phrases that
    require the mark come from the canon's 'Prior-statement triggers' table,
    not from a rule of this script.

    Since v0.5.0 the trigger and the
    mark are both read outside code, the reading p-prior gives the mark: a
    trigger in a code span is notation (the canon exempts it), and a mark in
    a code span is no mark. A mark between backticks used to satisfy this
    gate while p-prior, which strips code, checked none of the unit's
    numbers, so an invented number passed both.
    """
    hits = []
    for n, unit in text_units(blank_fences(text)):
        body = strip_code(unit)
        if prior_ids(body):
            continue
        trigger = first_trigger(body, triggers)
        if trigger is None:
            continue
        if malformed_prior_marks(body):
            where = f" (the mark {malformed_prior_marks(body)[0]} has a malformed id)"
        elif PRIOR_MARK.search(unit):
            where = " (the mark is inside a code span, which is not a mark)"
        else:
            where = ""
        hits.append(f"line {n}: statement about the prior ('{trigger}') "
                    f"without a [prior:<id>] mark{where}")
    return hits


def first_trigger(body: str, triggers: list[str]) -> str | None:
    """The first trigger phrase the text uses, whole-word, case-insensitive."""
    for trigger in triggers:
        if re.search(trigger_pattern(trigger), body, flags=re.I):
            return trigger
    return None


def case_section_indexes(case_text: str,
                         number_format: str | None = None) -> dict[str, set[str]]:
    """Number index of each numbered section of the prior method document.

    Headings such as '## 1.4 ...' or '### Passo 15 ...' open a section that
    runs to the next such heading; headings inside fenced blocks do not
    count (a comment line in a command block is not a section).
    """
    return {label: case_number_index("\n".join(lines), number_format)
            for label, lines in case_sections(case_text).items()}


def case_sections(case_text: str) -> dict[str, list[str]]:
    """The lines of each numbered section of a prior method document: the
    one section reader of p-prior and of the section commitments. A heading
    inside a fenced block opens no section; a label met twice keeps the
    last section that carries it."""
    lines = case_text.splitlines()
    fenced = fenced_line_indexes(lines)
    sections: dict[str, list[str]] = {}
    current, buf = None, []
    for k, line in enumerate(lines):
        m = None if k in fenced else CASE_SECTION_HEADING.match(line)
        if m:
            if current is not None:
                sections[current] = buf
            current, buf = m.group(1), []
        elif current is not None:
            buf.append(line)
    if current is not None:
        sections[current] = buf
    return sections


def section_digests(case_text: str) -> dict[str, str]:
    """The sha256 of the text of each numbered section (its lines joined by
    LF, the heading excluded), as the section commitments of the canon
    record them."""
    return {label: sha256_text("\n".join(lines)) for label, lines in case_sections(case_text).items()}


@dataclass(frozen=True)
class CaseDocument:
    """One prior method document passed with --case, indexed in the number
    format its registry entry declares (None: legacy two-way reading)."""
    index: frozenset[str]
    sections: dict[str, set[str]]
    number_format: str | None = None
    digests: dict[str, str] = dataclass_field(default_factory=dict)


def case_document(case_text: str, number_format: str | None = None) -> CaseDocument:
    return CaseDocument(frozenset(case_number_index(case_text, number_format)),
                        case_section_indexes(case_text, number_format), number_format,
                        section_digests(case_text))


def fact_rows_for(readings: set[str], facts: list[RecordedFact],
                  case_format: str | None = None) -> list[RecordedFact]:
    """The recorded-fact rows that carry a number with one of these readings."""
    return [fact for fact in facts
            if any(readings & document_readings(token, case_format) for token in fact.numbers)]


def facts_of(prior_id: str | None, facts: list[RecordedFact]) -> list[RecordedFact]:
    """The recorded-fact rows of one prior: its own rows and the unmarked ones."""
    return [fact for fact in facts if fact.prior_id in (None, prior_id)]


def number_hits(where: str, number: str, doc: CaseDocument, facts: list[RecordedFact],
                require_row: bool = False) -> tuple[list[str], bool]:
    """Check one number of a [prior:...] unit against one prior document.

    A number with a row in the canon's 'Recorded facts' is checked in the
    union of the sections that row cites. A number without a row fails when
    require_row is set (the gate, since the v0.4.0 review: presence in the
    whole document let an invented '21 roles' pass, because 21 occurs once
    in the prior's document in an unrelated sentence); otherwise (the
    single-document primitive of the reading rules) it is checked for
    presence in the whole document. Returns the hits and whether the
    presence check ran."""
    readings = document_readings(number, doc.number_format)
    rows = fact_rows_for(readings, facts, doc.number_format) if facts else []
    if not rows and require_row:
        return [f"{where}: '{number}' has no row of that prior in the canon's 'Recorded "
                "facts'; a number about a prior is checked in the section its row cites, "
                "never by presence in the whole document"], False
    if not rows:
        found = bool(readings & doc.index)
        return ([] if found else [f"{where}: '{number}' is not in the prior method document"]), True
    labels = sorted(set().union(*(row.sections for row in rows)))
    hits: list[str] = []
    index: set[str] = set()
    for label in labels:
        if label not in doc.sections:
            hits.append(f"{where}: '{number}' cites section '{label}' of the "
                        "prior method document, which does not exist")
        else:
            index |= doc.sections[label]
    # A cited section with no numbers verifies nothing: an empty union must
    # still be a hit, not a silent pass (rework fix of v0.2.1).
    if not readings & index:
        hits.append(f"{where}: '{number}' is not in section(s) {', '.join(labels)} of "
                    "the prior method document")
    return hits, False


def prior_number_findings(text: str, case_index: set[str],
                          facts: list[RecordedFact] | None = None,
                          sections: dict[str, set[str]] | None = None
                          ) -> tuple[list[str], int]:
    """Numbers in [prior:...] units checked against one prior's document.

    The single-document form (one prior, legacy number reading). Every mark
    (including its id digits) is removed before the numbers are read, so an
    id such as '004-adoption-guide' is never itself checked; the returned
    count of global checks lets the report say which verification ran.
    """
    doc = CaseDocument(frozenset(case_index), sections or {})
    hits: list[str] = []
    global_checks = 0
    for n, unit in text_units(strip_code(text)):
        if not PRIOR_MARK.search(unit):
            continue
        for number in NUMBER.findall(MARK_TAGS.sub("", unit)):
            found, was_global = number_hits(f"line {n}", number, doc, facts or [])
            hits += found
            global_checks += was_global
    return hits, global_checks


def prior_number_hits(text: str, case_index: set[str],
                      facts: list[RecordedFact] | None = None,
                      sections: dict[str, set[str]] | None = None) -> list[str]:
    return prior_number_findings(text, case_index, facts, sections)[0]


@dataclass
class PriorCheck:
    """The outcome of the number check of one document against several priors."""
    hits: list[str] = dataclass_field(default_factory=list)
    checked: int = 0
    references: int = 0
    unmeasured: set[str] = dataclass_field(default_factory=set)


def section_references(text: str) -> tuple[list[str], str]:
    """The section labels a unit cites ('section 2.1', 'step 16') and the
    text with those references removed, so the labels are not read as
    numbers that need a recorded fact."""
    labels = [label for m in SECTION_REF.finditer(text) for label in SECTION_TOKEN.findall(m.group(1))]
    return labels, SECTION_REF.sub(" ", text)


def without_instance_ids(text: str, instance_ids: frozenset[str]) -> str:
    """The text with every full registered id ('004-adoption-guide') removed:
    the full id names an instance, it is not a number about it. Only the full
    id counts (v0.4.1): a bare '004' is a number again, so 'the prior has 003
    phases' is checked like any count."""
    if not instance_ids:
        return text
    alternatives = "|".join(re.escape(i) for i in sorted(instance_ids, key=len, reverse=True))
    return re.sub(rf"(?<![{WORD_CHARS}-])(?:{alternatives})(?![{WORD_CHARS}-])", " ", text)


def unit_number_check(n: int, unit: str, docs: dict[str, CaseDocument],
                      facts: list[RecordedFact], out: PriorCheck,
                      instance_ids: frozenset[str] = frozenset()) -> None:
    """Check one marked unit against the document of each prior it cites
    (v0.4.0): every number and every cited section is verified in
    the document of each id, never in the document of another id; an id with
    no document passed leaves the unit unmeasured for that id, by name. A
    full registered id in the text names an instance and is not read. The
    unit is marked by a mark outside code spans; its numbers are read inside
    code spans too (v0.6.0: a number between backticks used to pass unread)."""
    ids = sorted(set(prior_ids(strip_code(unit))))
    opened = open_code_spans(unit)
    labels, body = section_references(without_instance_ids(MARK_TAGS.sub("", opened), instance_ids))
    numbers = DOCUMENT_NUMBER.findall(body)
    if not ids or not (labels or numbers):
        return
    for pid in ids:
        if pid not in docs:
            out.unmeasured.add(pid)
            continue
        where = f"line {n}, prior '{pid}'"
        for label in labels:
            out.references += 1
            if label not in docs[pid].sections:
                out.hits.append(f"{where}: cites section '{label}' of the prior method document, "
                                "which does not exist")
        for number in numbers:
            out.checked += 1
            out.hits += number_hits(where, number, docs[pid], facts_of(pid, facts), require_row=True)[0]


def multi_prior_findings(text: str, docs: dict[str, CaseDocument], facts: list[RecordedFact],
                         instance_ids: frozenset[str] = frozenset()) -> PriorCheck:
    """Numbers in [prior:<id>] units, each checked in the document of <id>."""
    out = PriorCheck()
    for n, unit in text_units(strip_fences_and_links(text)):
        unit_number_check(n, unit, docs, facts, out, instance_ids)
    return out


def strip_fences_and_links(text: str) -> str:
    """Fenced blocks blanked and link targets removed, code spans kept."""
    return re.sub(r"\]\([^)]*\)", "]", blank_fences(text))


def open_code_spans(text: str) -> str:
    """The text with the backticks of its code spans removed, their content kept."""
    return re.sub(r"`([^`\n]*)`", r"\1", text)


def instance_ids_of(registry: dict) -> frozenset[str]:
    """The full registered ids ('004-adoption-guide'):
    in a marked unit they name an instance, they are not numbers about it.
    Until v0.4.1 the bare numeric prefix ('004') was excluded too, which let
    a count with leading zeros ('003 phases') pass unread."""
    return frozenset(str(inst["id"]) for inst in registry.get("instances", [])
                     if isinstance(inst, dict) and inst.get("id"))


def pin_findings(cited_ids: set[str], registry: dict | None, case_digests: set[str] | None,
                 held: frozenset[str] = frozenset()) -> tuple[list[str], int]:
    """The sha256 pin of every executed prior cited in the corpus.

    The gate `p-prior-pin` was created after the critical panel found that a
    true pin existed only on the owner's machine: the sha256 in the registry
    was never compared with the documents actually passed as priors. A cited
    executed instance with no pinned sha256, or pinned to a sha256 that none
    of the --case documents has, is a blocking note; so is a --case document
    that is the pin of no executed instance. Without any prior document
    the gate is pending, never a pass. Since the rework of v0.6.0 a cited
    prior in `held` (owner-held) with no document is left to the caller as
    pending, unless a stray document was passed (it may be that prior).
    """
    if registry is None:
        return [], 0
    executed = {inst["id"]: inst for inst in registry.get("instances", [])
                if isinstance(inst, dict) and inst.get("status") == "executed"}
    cited = sorted(i for i in cited_ids if i in executed)
    pinned = {inst.get("sha256") for inst in executed.values()}
    stray = sorted((case_digests or set()) - pinned)
    # A document passed that pins nothing suggests a wrong or edited prior;
    # with none, the cited prior's document was simply not passed.
    cause = ("wrong or edited prior document" if stray
             else "its method document was not passed")
    hits: list[str] = []
    for pid in cited:
        recorded = executed[pid].get("sha256")
        if not isinstance(recorded, str) or not recorded:
            hits.append(f"cited prior '{pid}' is executed and has no sha256 "
                        "pinned in the registry")
        elif case_digests is not None and recorded not in case_digests:
            if pid in held and not stray:
                continue
            hits.append(f"cited prior '{pid}': no document passed as --case matches the "
                        f"sha256 pinned for it ({cause})")
    for digest in stray:
        hits.append(f"document passed as --case matches no executed instance "
                    f"(sha256 {digest[:12]}...)")
    return hits, len(cited)


def canon_links(doc_path: Path, text: str, canon_path: Path) -> tuple[int, list[str]]:
    """Links naming the canon file: how many resolve to it, and the targets
    that do not.

    The gate counted links by name until v0.4.0, so a card linking
    `02-canon.json` from inside `04-roles/` passed while leading nowhere
    (the v0.3.1 review); the target now has to resolve, relative to the
    folder of the document, to the canon file of the layout.
    """
    targets = re.findall(rf"\]\(([^)]*{re.escape(canon_path.name)})\)", text)
    canon = canon_path.resolve()
    unresolved = [target for target in targets if (doc_path.parent / target).resolve() != canon]
    return len(targets) - len(unresolved), unresolved


def efficacy_mark_hits(text: str, triggers: list[str]) -> list[str]:
    """Every unit that claims the method's efficacy carries its evidence
    label (v0.4.0): [prior:<id>], [experiment:<id>], [lessons] or
    [hypothesis]. The triggers and the labels are read outside code spans,
    link targets and fenced blocks (v0.5.0: one reading for the three mark
    gates; a label between backticks is notation, not a label). The gate
    is lexical: it reads the closed list of trigger phrases of the canon,
    and a paraphrase of a claim escapes it."""
    hits = []
    for n, unit in text_units(blank_fences(text)):
        body = strip_code(unit)
        if EFFICACY_LABEL.search(body):
            continue
        trigger = first_trigger(body, triggers)
        if trigger is not None:
            bare = (" (a bare [lessons] names no entry: write [lessons:<title of the entry>])"
                    if BARE_LESSONS in body else "")
            hits.append(f"line {n}: claim of efficacy ('{trigger}') without one of the "
                        f"labels [prior:<id>], [experiment:<id>], [lessons:<title>], "
                        f"[hypothesis]{bare}")
    return hits


def hypothesis_advisories(text: str, triggers: list[str]) -> list[str]:
    """Claims of efficacy labeled [hypothesis] that state a number or a
    universal quantifier (v0.6.0): the label stays valid, a low note says
    the claim has the shape of a measurement with none behind it."""
    out = []
    for n, unit in text_units(blank_fences(text)):
        body = strip_code(unit)
        if HYPOTHESIS_LABEL not in body or first_trigger(body, triggers) is None:
            continue
        # The number of an ordered list item is no number of the claim.
        claim = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", MARK_TAGS.sub("", body).replace(HYPOTHESIS_LABEL, ""))
        if UNIVERSAL_CLAIM.search(claim) or DOCUMENT_NUMBER.search(claim):
            out.append(f"line {n}: a [hypothesis] claim of efficacy states a number or a "
                       "universal quantifier; a hypothesis carries no measured shape")
    return out


def lessons_titles(text: str) -> set[str]:
    """The titles of the entries of the lessons file (its level-2 and
    level-3 headings), as a [lessons:<title>] label cites them."""
    return {m.group(1).strip() for m in re.finditer(r"^#{2,3} (?!#)(.+)$", text, re.M)}


def lessons_label_hits(text: str, titles: set[str], lessons_file: str) -> list[str]:
    """Every [lessons:<title>] label names an entry of the lessons file."""
    return [f"[lessons:{title}] names no entry (heading) of {lessons_file}"
            for title in sorted(set(LESSONS_TAG.findall(strip_code(text))))
            if title.strip() not in titles]


def from_heading(text: str, heading: str) -> str | None:
    """The text with every line above the declared heading blanked (line
    numbers kept), or None when the heading is not a line of the text."""
    lines = text.split("\n")
    if heading not in lines:
        return None
    start = lines.index(heading)
    return "\n" * start + "\n".join(lines[start:])


def experiment_statuses(text: str) -> dict[str, str | None]:
    """Every experiment of the record and the status its block declares
    (None when it declares none). The block of '## E1 — ...' runs to the next
    level-2 heading; a subheading ('### Question') never names an id."""
    statuses: dict[str, str | None] = {}
    for eid, block in experiment_blocks(text).items():
        status = EXPERIMENT_STATUS.search(block)
        statuses[eid] = status.group(1) if status else None
    return statuses


def experiment_blocks(text: str) -> dict[str, str]:
    """The block of each '## E<n> — ...' heading, up to the next level-2 heading."""
    blocks = {}
    for m in EXPERIMENT_HEADING.finditer(text):
        block = text[m.end():]
        end = LEVEL_TWO_HEADING.search(block)
        blocks[m.group(1)] = block[:end.start()] if end else block
    return blocks


def provenanced_experiments(text: str) -> set[str]:
    """The experiments whose block carries a provenance table (v0.6.0): under
    '### Provenance', rows whose Kind is input or output and whose sha256
    cell holds a sha256, with at least one input and one output."""
    out = set()
    for eid, block in experiment_blocks(text).items():
        body = heading_section_at(block, PROVENANCE_HEADING, 3)
        tables = parse_tables(body) if body is not None else []
        if not tables:
            continue
        table = tables[0]
        i_kind, i_sha = column_if_present(table, "Kind"), column_if_present(table, "sha256")
        if i_kind is None or i_sha is None:
            continue
        kinds = {clean_cell(r[i_kind]).lower() for r in table[1:]
                 if max(i_kind, i_sha) < len(r) and SHA256_HEX.search(r[i_sha])}
        if set(PROVENANCE_KINDS) <= kinds:
            out.add(eid)
    return out


def heading_section_at(text: str, heading: str, level: int) -> str | None:
    """The body under the heading line, up to the next heading of that level
    or higher, or None when the heading is not a line of the text."""
    lines = text.split("\n")
    if heading not in lines:
        return None
    body = lines[lines.index(heading) + 1:]
    stop = re.compile(rf"^#{{1,{level}}} (?!#)")
    end = next((k for k, line in enumerate(body) if stop.match(line)), len(body))
    return "\n".join(body[:end])


def registered_experiments(text: str) -> set[str]:
    """The ids the experiments record registers as evidence: the experiments
    whose block declares the status 'executed' (v0.4.1)."""
    return {eid for eid, status in experiment_statuses(text).items() if status == EXECUTED}


def experiment_label_hits(eid: str, statuses: dict[str, str | None], record: str,
                          provenanced: set[str] | None = None) -> list[str]:
    """An [experiment:<id>] label backs a claim only with an executed
    experiment: an unknown id is not registered, and a designed (or pending)
    one is not evidence yet. Since v0.6.0 an executed one also needs its
    provenance table; without it the label reads as [hypothesis], with a
    note (None skips the provenance part, for the legacy callers)."""
    if eid not in statuses:
        return [f"[experiment:{eid}] is not registered in {record}"]
    status = statuses[eid]
    if status == EXECUTED:
        if provenanced is not None and eid not in provenanced:
            return [f"[experiment:{eid}] cites an executed experiment with no provenance "
                    f"table (sha256 of its inputs and outputs) in {record}; the label reads "
                    "as [hypothesis]"]
        return []
    kind = f"a {status}" if status else "an undeclared-status"
    return [f"[experiment:{eid}] cites {kind} experiment as evidence; only an executed "
            "experiment backs a claim"]


def executed_entry_hits(where: str, inst: dict) -> list[str]:
    """An executed entry carries its document, its sha256 pin, its locator (a
    relative path or the reserved owner-held string) and its number format
    (v0.4.0: never a silent default)."""
    hits = [f"{where}: executed instance '{inst.get('id')}' declares no {name}"
            for name in ("document", "sha256", "locator")
            if not isinstance(inst.get(name), str) or not inst[name]]
    locator = inst.get("locator")
    if isinstance(locator, str) and locator and locator != LOCATOR_OWNER_HELD \
            and NON_RELATIVE_LOCATOR.match(locator):
        hits.append(f"{where}: the locator of '{inst.get('id')}' is neither a relative path "
                    f"nor '{LOCATOR_OWNER_HELD}'")
    if inst.get("number_format") not in NUMBER_FORMATS:
        hits.append(f"{where}: executed instance '{inst.get('id')}' declares no "
                    f"number_format (expected one of {', '.join(NUMBER_FORMATS)}); "
                    "its numbers are never read by a default")
    return hits


def designed_entry_hits(where: str, inst: dict) -> list[str]:
    """A designed entry has not run: it carries none of the fields of an
    executed one (null or absent), so it can never pass for a pinned prior."""
    return [f"{where}: designed instance '{inst.get('id')}' carries '{name}'; a designed "
            f"entry keeps {', '.join(STATUS_FIELDS)} null or absent until it runs"
            for name in STATUS_FIELDS if inst.get(name) is not None]


def registry_status_hits(text: str) -> list[str]:
    """The contract of each registry entry by its status (v0.4.1)."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return []  # reported by the schema validation of the same document
    hits = []
    for i, inst in enumerate(data.get("instances", []) if isinstance(data, dict) else []):
        if not isinstance(inst, dict):
            continue
        if inst.get("status") == EXECUTED:
            hits += executed_entry_hits(f"$.instances[{i}]", inst)
        elif inst.get("status") == "designed":
            hits += designed_entry_hits(f"$.instances[{i}]", inst)
    return hits


def find_cycle(graph: dict[str, list[str]]) -> list[str]:
    """Return one cycle as a list of nodes, or [] if the graph is acyclic."""
    white, grey, black = 0, 1, 2
    color = {node: white for node in graph}
    stack: list[str] = []

    def visit(node: str) -> list[str]:
        color[node] = grey
        stack.append(node)
        for dep in sorted(graph.get(node, [])):
            if dep not in color:
                continue
            if color[dep] == grey:
                return stack[stack.index(dep):] + [dep]
            if color[dep] == white:
                cycle = visit(dep)
                if cycle:
                    return cycle
        stack.pop()
        color[node] = black
        return []

    for node in sorted(graph):
        if color[node] == white:
            cycle = visit(node)
            if cycle:
                return cycle
    return []


def gate_tables(text: str) -> list[list[list[str]]]:
    return [t for t in parse_tables(text) if t and clean_cell(t[0][0]).lower() == "gate"]


def merged_gate_table(tables: list[list[list[str]]], where: str) -> list[list[str]]:
    """Every gate table of the gates file as one table (v0.6.0): a cell may
    keep its domain gates in a table of their own, and a row of a second
    table used to be read by no gate. The tables share their columns."""
    header = [h.lower() for h in tables[0][0]]
    for table in tables[1:]:
        if [h.lower() for h in table[0]] != header:
            raise InputError(f"{where}: every gate table has the columns {tables[0][0]}; "
                             f"one has {table[0]}")
    return [tables[0][0]] + [row for table in tables for row in table[1:]]


def limit_hits(text: str, tags: list[str], min_words: int) -> list[str]:
    """Gate rows with an empty field, a justification without an origin
    label or shorter than min_words (read from the p-limit row of the gate
    table), or a placeholder in any field (v0.5.0)."""
    hits = []
    for table in gate_tables(text):
        i_mag, i_lim, i_just = (column(table, c) for c in ("Magnitude", "Limit", "Justification"))
        for row in table[1:]:
            gate = clean_cell(row[0])
            for idx, label in ((i_mag, "magnitude"), (i_lim, "limit"), (i_just, "justification")):
                if idx >= len(row) or clean_cell(row[idx]) in NO_DEPENDENCY:
                    hits.append(f"{gate}: empty {label}")
            just = row[i_just].strip() if i_just < len(row) else ""
            if just and not any(just.startswith(t.replace("`", "")) for t in tags):
                hits.append(f"{gate}: justification without an origin label")
            if just and len(just.split()) < min_words:
                hits.append(f"{gate}: justification with fewer than {min_words} words")
            hits += [f"{gate}: placeholder {p}" for p in placeholders(" | ".join(row))]
    return hits


def placeholders(text: str) -> list[str]:
    """The placeholders of a field, outside code spans, quoted (v0.5.0)."""
    return [f"'{m.group(0)}'" for m in PLACEHOLDER.finditer(strip_code(text))]


def role_blocks(text: str) -> dict[str, str]:
    body = section(text, r"Role cards", 2)
    blocks: dict[str, str] = {}
    current = None
    for line in body.splitlines():
        m = re.match(r"^### (?!#)(.+)$", line)
        if m:
            current = clean_cell(m.group(1)).lower()
            blocks[current] = ""
        elif current is not None:
            blocks[current] += line + "\n"
    return blocks


def card_hits(text: str, fields: list[str], whole_document: bool) -> list[str]:
    blocks = {"card": text} if whole_document else role_blocks(text)
    if not blocks:
        return ["no card found in the role cards section"]
    hits = []
    for role, block in sorted(blocks.items()):
        for field in fields:
            if f"**{field}:**" not in block:
                hits.append(f"{role}: field '{field}' missing")
        # Since v0.5.0: a card whose fields still say '<fill in>' used to
        # pass with "0 fields missing"; a placeholder is an unfilled field.
        hits += [f"{role}: placeholder {p} in the card" for p in placeholders(blank_fences(block))]
    return hits


def heading_titles(text: str) -> set[str]:
    titles = set()
    for line in text.splitlines():
        m = re.match(r"^## (?!#)(?:\d+\.\s*)?(.+)$", line)
        if m:
            titles.add(m.group(1).strip().lower())
    return titles


def instantiation_hits(text: str, rows: list[str]) -> tuple[int, int, list[str]]:
    body = section(text, r"Instantiation table", 2)
    tables = parse_tables(body)
    if not tables:
        return 0, 0, ["instantiation table missing"]
    table = tables[0]
    present = {clean_cell(r[0]).lower(): r for r in table[1:]}
    hits, empty, found = [], 0, 0
    for row in rows:
        cells = present.get(row.lower())
        if cells is None:
            hits.append(f"row '{row}' missing")
            continue
        found += 1
        if len(cells) < 2 or clean_cell(cells[1]) in NO_DEPENDENCY:
            empty += 1
            hits.append(f"row '{row}' empty")
        elif placeholders(cells[1]):
            hits += [f"row '{row}' holds the placeholder {p}" for p in placeholders(cells[1])]
    return found, empty, hits


def instance_reference_hits(text: str) -> list[str]:
    art_tables = [t for t in parse_tables(section(text, r"Artifacts and graph", 2))
                  if t and clean_cell(t[0][0]).lower() == "artifact"]
    if not art_tables:
        return ["artifact table missing from the 'Artifacts and graph' section"]
    artifacts = load_artifact_table(art_tables[0])
    blocks = role_blocks(text)
    roles = set(blocks) | {OWNER_HUMAN}
    # v0.6.0: the placeholder check of an artifact record applies to the
    # artifact table of an instance as it does to the corpus's own.
    hits = reference_hits(artifacts, roles, gate_tables(text)) + artifact_placeholder_hits(artifacts)
    for role, block in sorted(blocks.items()):
        hits += note_target_hits(block, set(artifacts), role)
    return hits


def note_target_hits(card: str, artifact_names: set[str], role: str) -> list[str]:
    """Backticked names in the 'Notes it emits' field must be declared artifacts.

    Added after a card pointed notes at an artifact the instance did not declare
    and no gate caught it (regression turned into a rule).
    """
    m = re.search(r"\*\*Notes it emits:\*\*(.*?)(?=^\s*-?\s*\*\*[^*]+:\*\*|\Z)", card, flags=re.S | re.M)
    if not m:
        return []
    hits = []
    # Only names introduced as a destination ("to `x`", "to the `x`") are note
    # targets; other code spans in the field (`text`, `[prior:<id>]`) are not
    # (root-cause fix of the rule's first false positives).
    targets = re.findall(rf"(?<![{WORD_CHARS}])[Tt]o\s+(?:the\s+)?`([^`]+)`", m.group(1))
    for name in targets:
        # The alias maps the v0.1 name to the v0.2 one, so a card may still
        # aim notes at `bible` the way the frozen round-1 ledger does.
        if name in VALID_SEVERITIES or alias_target(name) in artifact_names:
            continue
        hits.append(f"{role}: note aimed at '{name}', which is not a declared artifact")
    return hits


def reference_hits(artifacts: dict[str, Artifact], roles: set[str],
                   gates: list[list[list[str]]]) -> list[str]:
    hits = []
    for art in sorted(artifacts.values(), key=lambda a: a.name):
        if art.owner not in roles:
            hits.append(f"{art.name}: owner '{art.owner}' is not a declared role")
        for dep in art.deps:
            if dep not in artifacts:
                hits.append(f"{art.name}: depends on '{dep}', not declared")
    for table in gates:
        i_art = column(table, "Artifact")
        for row in table[1:]:
            for name in backticked(cell_at(row, i_art, "a gate table")):
                if name not in artifacts:
                    hits.append(f"gate {clean_cell(row[0])}: artifact '{name}' not declared")
    cycle = find_cycle({a.name: a.deps for a in artifacts.values()})
    if cycle:
        hits.append("cycle in the graph: " + " -> ".join(cycle))
    return hits


def declared_gate_map(artifacts: dict[str, Artifact]) -> dict[str, list[str]]:
    """Gate -> the artifacts the artifact list assigns it to: the one source
    of the map (v0.5.0). A placeholder in place of a gate id is no gate (it
    is a finding of p-references, not a gate to run)."""
    gate_map: dict[str, list[str]] = {}
    for art in sorted(artifacts.values(), key=lambda a: a.name):
        for gate in art.gates:
            if not PLACEHOLDER.fullmatch(gate):
                gate_map.setdefault(gate, []).append(art.name)
    return gate_map


def gate_map_hits(artifacts: dict[str, Artifact], table: list[list[str]]) -> list[str]:
    """The Artifact column of the gate table against the artifact list
    (v0.5.0): a gate the list assigns with no row, or a row that
    names another set of artifacts, is a finding. Deleting the gate table
    used to leave every gate silently unmeasured and the report green."""
    declared = declared_gate_map(artifacts)
    i_art = column(table, "Artifact")
    rows = {clean_cell(r[0]): set(backticked(cell_at(r, i_art, "the gate table"))) for r in table[1:]}
    hits = []
    for gate, arts in sorted(declared.items()):
        if gate not in rows:
            hits.append(f"gate `{gate}` declared for {', '.join(f'`{a}`' for a in arts)} "
                        "has no row in the gates table")
            continue
        missing = sorted(set(arts) - rows[gate])
        extra = sorted(a for a in rows[gate] - set(arts) if a in artifacts)
        hits += [f"the row of gate `{gate}` does not name `{a}`, which the artifact table "
                 "assigns it to" for a in missing]
        hits += [f"the row of gate `{gate}` names `{a}`, which the artifact table does not "
                 "assign it to" for a in extra]
    hits += [f"gate `{gate}` has a row in the gates table and no artifact the artifact "
             "table assigns it to" for gate in sorted(set(rows) - set(declared))]
    return hits


def artifact_placeholder_hits(artifacts: dict[str, Artifact]) -> list[str]:
    """Since v0.5.0: an artifact record that still carries a placeholder."""
    return [f"artifact '{art.name}': placeholder {p}"
            for art in sorted(artifacts.values(), key=lambda a: a.name)
            for p in placeholders(" | ".join(art.fields))]


RECIPE_STEP_FIELDS = ("Reads", "Creates", "Does", "Done when")


def recipe_hits(text: str) -> tuple[int, list[str]]:
    blocks = re.split(r"^### (?=Step )", text, flags=re.M)[1:]
    hits = []
    for block in blocks:
        title = block.splitlines()[0].strip()
        for label in RECIPE_STEP_FIELDS:
            if f"**{label}:**" not in block:
                hits.append(f"{title}: field '{label}' missing")
    return len(blocks), hits


def inflected(word: str) -> str:
    """Singular or plural of one English word ('criterion'/'criteria', 'gate'/'gates')."""
    if word.lower().endswith("erion"):
        return re.escape(word[:-2]) + "(?:on|a)"
    if word.lower().endswith("y") and len(word) > 1 and word[-2].lower() not in "aeiou":
        return re.escape(word[:-1]) + "(?:y|ies)"
    return re.escape(word) + PLURAL_SUFFIX


def component_pattern(term: str) -> str:
    """Whole-word pattern of a method component, each word singular or plural."""
    words = [inflected(word) for word in term.split()]
    return rf"(?<![{WORD_CHARS}])" + r"\s+".join(words) + rf"(?![{WORD_CHARS}])"


def missing_components(text: str, components: list[str]) -> list[str]:
    return [c for c in components if not re.search(component_pattern(c), text, flags=re.I)]


def heading_section(text: str, heading: str) -> str | None:
    """The level-2 section that opens with the heading line, up to the next
    level-2 heading (subsections included), or None when it is absent."""
    start = text.find("\n" + heading + "\n")
    if start < 0:
        return None
    body = text[start + 1:]
    nxt = re.search(r"^## (?!#)", body[len(heading):], flags=re.M)
    return body[: len(heading) + nxt.start()] if nxt else body


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def rubric_hash(gates_text: str, gates_file: str = GATES_FILE) -> str:
    body = heading_section(gates_text, RUBRIC_HEADING)
    if body is None:
        raise InputError("section 'Rubric' missing from " + gates_file)
    return sha256_text(body)


def layout_external_roots(folder: Path, layout: dict) -> dict[str, Path] | None:
    """Load explicit roots only when the layout opts into secure resolution."""
    if "external-roots" not in layout:
        return None
    import path_resolution as resolution
    try:
        return resolution.declared_external_roots(folder, layout)
    except resolution.PathResolutionError as exc:
        raise InputError(str(exc)) from exc


def provenance_inputs(folder: Path, layout: dict) -> dict[str, str]:
    """The sha256 of the inputs that define what the gates measure
    (v0.5.0): the gate section of the gates file (its '## Gates' section,
    or the whole file when it has none, as in a cell's gates file) and the
    canon file. A sensitivity report records both, and p-sensitivity
    refuses a report made against other ones."""
    gates_text = read(folder / layout["artifacts"]["gates-and-rubric"])
    gates_section = heading_section(gates_text, GATES_HEADING)
    _, artifacts = load_control_documents(folder, layout)
    pairs = gate_map_pairs(folder, artifacts, layout_external_roots(folder, layout),
                           layout.get("version-label"))
    return {"gates": sha256_text(gates_text if gates_section is None else gates_section),
            "canon": sha256_text(read(folder / layout["artifacts"]["canon"])),
            "map": map_digest(pairs)}


def resolve_patterns(folder: Path, patterns: list[str], external_roots: dict[str, Path] | None = None,
                     version_label: str | None = None) -> list[str]:
    """Legacy parent literals, or declared-root secure literal/glob resolution."""
    if external_roots is not None:
        import path_resolution as resolution
        try:
            return resolution.resolve_patterns(folder, patterns, external_roots, version_label)
        except resolution.PathResolutionError as exc:
            raise InputError(str(exc)) from exc
    out = []
    for pattern in patterns:
        if pattern.startswith("../"):
            literal = folder / pattern
            if literal.is_file():
                out.append(Path(os.path.relpath(literal, folder)).as_posix())
            continue
        out.extend(sorted(p.relative_to(folder).as_posix() for p in folder.glob(pattern)))
    return out


def gate_map_pairs(folder: Path, artifacts: dict[str, Artifact],
                   external_roots: dict[str, Path] | None = None,
                   version_label: str | None = None) -> list[tuple[str, str]]:
    """The resolved map: every (gate, document path) the artifact list
    assigns, sorted and without repetition."""
    pairs = {(gate, path) for gate, arts in declared_gate_map(artifacts).items()
             for art in arts for path in resolve_patterns(
                 folder, artifacts[art].files, external_roots, version_label)}
    return sorted(pairs)


def map_digest(pairs: list[tuple[str, str]]) -> str:
    """The sha256 of the resolved map, one 'gate<TAB>path' line per pair:
    a reformatted artifact table keeps it, a repointed file changes it."""
    return sha256_text("".join(f"{gate}\t{path}\n" for gate, path in pairs))


def load_control_documents(folder: Path, layout: dict) -> tuple[Canon, dict[str, Artifact]]:
    """The canon and the artifact list, through the layout's parser."""
    parser = layout_parser(layout)
    canon_path = folder / layout["artifacts"]["canon"]
    artifacts_path = folder / layout["artifacts"]["artifacts"]
    if parser == "builtin-json-canon":
        try:
            data = json.loads(read(artifacts_path))
        except json.JSONDecodeError as exc:
            raise InputError(f"artifacts: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
        artifacts = load_artifact_records(data)
        return load_canon_json(canon_path), with_version(artifacts, layout.get("version-label"))
    table = first_table(section(read(artifacts_path), r"^Table$"))
    return load_canon(canon_path), with_version(load_artifact_table(table), layout.get("version-label"))


VERSION_FIELD = "{version}"


def with_version(artifacts: dict[str, Artifact], label: object) -> dict[str, Artifact]:
    """The paths and commands of the artifacts with '{version}' replaced by
    the cell's version label (layout key 'version-label', v0.6.0): a cell
    that moves from v1 to v2 changes one key, not every path, and its old
    version's artifacts no longer fall out of the gates in silence."""
    uses = [a.name for a in artifacts.values()
            if any(VERSION_FIELD in x for x in (*a.files, a.command))]
    if not uses:
        return artifacts
    if not isinstance(label, str) or not label:
        raise InputError(f"artifacts: {', '.join(sorted(uses))} use '{VERSION_FIELD}' and the "
                         "layout declares no 'version-label'")
    for art in artifacts.values():
        art.files = [f.replace(VERSION_FIELD, label) for f in art.files]
        art.command = art.command.replace(VERSION_FIELD, label)
    return artifacts


COMMAND_PATH = re.compile(r"[\w.-]*/[\w./-]*|[\w.-]+\.(?:py|sh|md|jsonl?|csv|txt)")


def command_hits(artifacts: dict[str, Artifact], folder: Path) -> list[str]:
    """The command of each artifact resolved against the folder (v0.6.0):
    every path it names (the script, its inputs and outputs) has to exist.
    The command is never run; an option, a URL or an absolute path is not
    read as a path of the cell."""
    hits = []
    for art in sorted(artifacts.values(), key=lambda a: a.name):
        try:
            tokens = shlex.split(art.command)
        except ValueError as exc:
            hits.append(f"artifact '{art.name}': its command does not parse ({exc})")
            continue
        for token in tokens:
            value = token.split("=", 1)[1] if token.startswith("--") and "=" in token else token
            if value.startswith(("-", "/")) or "://" in value or not COMMAND_PATH.fullmatch(value):
                continue
            if not (folder / value).exists():
                hits.append(f"artifact '{art.name}': its command names `{value}`, which does "
                            "not exist")
    return hits


MACHINE_DOCUMENT_SUFFIXES = (".json", ".py")
PILOT_RUN_IDS = tuple(
    sorted(f"s{scenario}-r{repetition:02d}-{arm}"
           for scenario in (1, 2) for repetition in range(1, 6) for arm in ("old", "new"))
)
PILOT_ANALYSIS_MODE_ENV = "VALIDATOR_PILOT_ANALYSIS_MODE"
PILOT_PROBE_ENV = "VALIDATOR_PILOT_PROBE"
PILOT_PROBE_TRACE_ENV = "VALIDATOR_PILOT_TRACE"
PILOT_EXPECTED_DOCUMENTS = 40
PILOT_EXPECTED_DECLARED_FILES = 180
PILOT_EXPECTED_COMMAND_RECORDS = 140
_PILOT_PROBE_COUNTERS: dict[str, int] = {}
_PILOT_PROBE_TRACE: list[tuple[str, str, object, tuple[tuple[str, object], ...]]] = []


def pilot_probe_active() -> bool:
    """Whether the private diagnostic counters are enabled."""
    return os.environ.get(PILOT_PROBE_ENV) == "1"


def pilot_probe_trace_active() -> bool:
    """Whether the private diagnostic computation trace is enabled."""
    return pilot_probe_active() and os.environ.get(PILOT_PROBE_TRACE_ENV) == "1"


def pilot_probe_bump(name: str, amount: int = 1) -> None:
    """Increment one private diagnostic counter when enabled."""
    if pilot_probe_active():
        _PILOT_PROBE_COUNTERS[name] = _PILOT_PROBE_COUNTERS.get(name, 0) + amount


def pilot_probe_trace(operation: str, target: str, result: object = None,
                      properties: dict | None = None) -> None:
    """Append one private diagnostic computation-trace entry when enabled."""
    if pilot_probe_trace_active():
        _PILOT_PROBE_TRACE.append((operation, target, result,
                                   tuple(sorted((properties or {}).items()))))


def reset_pilot_probe() -> None:
    """Reset private diagnostics for one measurement run."""
    _PILOT_PROBE_COUNTERS.clear()
    _PILOT_PROBE_TRACE.clear()


def pilot_probe_snapshot() -> dict:
    """Snapshot private diagnostics without changing behavior."""
    return {"counters": dict(_PILOT_PROBE_COUNTERS), "trace": list(_PILOT_PROBE_TRACE)}
AUDIT_MANIFEST_FIELDS = (
    "contract_version", "digest_policy", "byte_budget", "total_bytes",
    "regular_file_count", "instrument_digests", "working_deltas", "files",
)
AUDIT_ROW_FIELDS = (
    "id", "kind", "source_root", "source_revision", "path", "bundle_path",
    "mode", "sha256", "bytes",
)
AUDIT_KINDS = frozenset(("contract", "instrument", "map-input", "source"))
EVALUATE_FUNCTIONS = ("build_schedule", "grade_observation", "validate_run_record")
EVALUATE_ASSIGNMENTS = ("PREDICTION", "EVAL_METADATA", "GRADER", "REQUIRED_RUN_FIELDS")
PILOT_GATE_FUNCTIONS = ("aggregate_runs", "pilot_verdict", "validate_objective_summary")
RUN_FIXTURE_FIELDS = (
    "error", "expected", "false_negative", "false_positive", "flags", "observed",
    "pass", "prediction", "process_exit",
)
OBSERVATION_FIXTURE_FIELDS = ("fixture_id",) + RUN_FIXTURE_FIELDS
PILOT_PREDICTIONS = {"1": ["P1", "P2", "P3", "P4", "P5", "P6"],
                     "2": ["P4", "P7", "P8"]}
ANSWER_KEY_FIELDS = (
    "prediction_id", "contract_version", "valid_control", "scenario_observations",
    "scenario_manifests", "manual_inspection", "objective_summary_schema",
    "arm_sources", "expectations",
)


@dataclass(frozen=True)
class MachineDocument:
    """One structured document resolved under the live mapping root."""

    checker: object
    doc: str
    relative: str
    mapping_root: Path
    evaluation_root: Path


def is_machine_document(doc: str) -> bool:
    """Whether a p-references document uses the JSON/Python structured contract."""
    return doc.lower().endswith(MACHINE_DOCUMENT_SUFFIXES)


def derived_mapping_root(absolute_doc: Path) -> tuple[Path, str] | None:
    """Resolve the mapping root and handler-relative name from a real doc path."""
    candidate = Path(os.path.abspath(str(absolute_doc)))
    for ancestor in (candidate.parent, *candidate.parent.parents):
        try:
            relative = candidate.relative_to(ancestor).as_posix()
        except ValueError:
            continue
        if structured_handler(relative) is not None:
            return ancestor, relative
    return None


def structured_reference_hits(checker, doc: str, text: str) -> list[str]:
    """Dispatch a machine document to its typed checker under active roots."""
    roots = checker.external_roots if isinstance(checker.external_roots, dict) else None
    folder = Path(os.path.abspath(str(checker.folder)))
    absolute_doc = Path(os.path.abspath(str(folder / doc)))
    declared_mapping = roots.get("mapping") if roots is not None else None
    if declared_mapping is not None:
        mapping_root = Path(os.path.abspath(str(declared_mapping)))
        evaluation = roots.get("evaluation")
        evaluation_root = (Path(os.path.abspath(str(evaluation)))
                           if evaluation is not None else mapping_root / "evaluation")
        if not within_root(evaluation_root, mapping_root):
            raise InputError("p-references: evaluation root lies outside the declared mapping root")
        if not within_root(absolute_doc, mapping_root):
            return [f"machine document '{doc}' lies outside the declared mapping root"]
        relative = absolute_doc.relative_to(mapping_root).as_posix()
    else:
        derived = derived_mapping_root(absolute_doc)
        if derived is None:
            return [f"machine document '{doc}' does not identify a recognized mapping root"]
        mapping_root, relative = derived
        evaluation_root = mapping_root / "evaluation"
    handler = structured_handler(relative)
    if handler is None:
        return [f"no structured reference checker for machine document '{doc}'"]
    context = MachineDocument(checker, doc, relative, mapping_root, evaluation_root)
    return handler(context, text)


def structured_handler(relative: str):
    """Select the one typed reference handler for a relative document name."""
    handlers = {
        "audit-preflight.json": audit_preflight_hits,
        "replay/valid/replay.json": replay_hits,
        "replay/removed-input/replay.json": replay_hits,
        "evaluation/answer-key.json": answer_key_hits,
        "evaluation/evaluate.py": evaluate_source_hits,
        "evaluation/objective-summary.schema.json": objective_schema_hits,
        "evaluation/pilot/objective-summary.json": objective_summary_hits,
        "evaluation/pilot_gate.py": pilot_gate_source_hits,
    }
    if relative in handlers:
        return handlers[relative]
    parts = relative.split("/")
    if (len(parts) == 5 and parts[:3] == ["evaluation", "pilot", "runs"]
            and parts[4] in ("run.json", "observations.json")):
        return pilot_record_hits
    return None


def is_text_value(value: object) -> bool:
    """A nonempty string used as a label or textual value."""
    return isinstance(value, str) and bool(value.strip())


def is_integer_value(value: object) -> bool:
    """A strict integer, excluding booleans."""
    return isinstance(value, int) and not isinstance(value, bool)


def is_sha256_text(value: object) -> bool:
    """A lowercase 64-character hexadecimal sha256 string."""
    return isinstance(value, str) and bool(re.fullmatch(r"[0-9a-f]{64}", value))


def missing_keys(value: dict, required: tuple[str, ...], label: str) -> list[str]:
    """Required fields absent from one mapping."""
    return [f"{label}: required field '{field}' is missing"
            for field in required if field not in value]


def unexpected_keys(value: dict, allowed: tuple[str, ...] | set[str] | frozenset[str],
                    label: str) -> list[str]:
    """Unknown fields present in one closed mapping."""
    return [f"{label}: unexpected field '{field}'"
            for field in sorted(set(value) - set(allowed))]


def within_root(path: Path, root: Path) -> bool:
    """Lexical containment of a normalized path below one declared root."""
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def json_object(text: str, label: str) -> dict:
    """Parse one JSON object strictly, refusing invalid or repeated-key input."""
    def pairs_hook(pairs: list[tuple[str, object]]) -> dict:
        keys = [key for key, _value in pairs]
        repeated = sorted({key for key in keys if keys.count(key) > 1})
        if repeated:
            raise InputError(f"{label}: repeated JSON object key {repeated[0]!r}")
        return dict(pairs)
    pilot_probe_bump("json_parses")
    pilot_probe_trace("json_parse", label, None, {"chars": len(text)})
    try:
        data = json.loads(text, object_pairs_hook=pairs_hook)
    except json.JSONDecodeError as exc:
        raise InputError(f"{label}: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
    if not isinstance(data, dict):
        raise InputError(f"{label}: JSON document is not an object")
    return data


def digest_policy_name() -> str:
    """The material's canonical content-identity policy name."""
    from content_identity import CONTENT_IDENTITY_POLICY
    return CONTENT_IDENTITY_POLICY


def content_digest_bytes(data: bytes) -> str:
    """Canonical content digest of bytes under the material's policy."""
    from content_identity import content_digest_bytes as canonical_digest
    return canonical_digest(data)


def absolute_normalized_path(raw: object) -> Path | None:
    """An absolute normalized path string, refusing traversal or empty input."""
    if not isinstance(raw, str) or not raw or "\\" in raw or "\x00" in raw:
        return None
    if not os.path.isabs(raw) or os.path.normpath(raw) != raw:
        return None
    path = Path(raw)
    if ".." in path.parts or "." in raw.split("/"):
        return None
    return path


def safe_relative_path(raw: object) -> str | None:
    """A normalized POSIX-style relative path without traversal or empties."""
    if not isinstance(raw, str) or not raw or "\\" in raw or "\x00" in raw:
        return None
    parts = raw.split("/")
    if raw.startswith("/") or any(part in ("", ".", "..") for part in parts):
        return None
    normalized = Path(raw).as_posix()
    return normalized if normalized == raw else None


def symlink_free_components(root: Path, relative: str) -> bool:
    """Whether no component below root (including the leaf) is a symlink."""
    current = root
    for part in relative.split("/"):
        current = current / part
        if current.is_symlink():
            return False
    return True


def live_regular_file(root: Path, relative: str) -> tuple[Path | None, str | None]:
    """Resolve one regular non-symlink file under its live root."""
    if root.is_symlink():
        return None, "is behind a symlink"
    if not symlink_free_components(root, relative):
        return None, "is behind a symlink"
    path = root / relative
    if not path.exists():
        return None, "is missing"
    if not path.is_file():
        return None, "is not a regular file"
    return path, None


def live_required_json(root: Path, relative: str, label: str, hits: list[str]) -> dict | None:
    """Load a required referenced JSON object, recording absence as a finding."""
    path, reason = live_regular_file(root, relative)
    if path is None:
        hits.append(f"{label}: {relative} {reason}")
        return None
    return json_object(read(path), label)


def logical_under_root(path: Path, declared_root: Path) -> str | None:
    """Logical relative suffix of an absolute declared path under its root."""
    if not within_root(path, declared_root):
        return None
    suffix = path.relative_to(declared_root).as_posix()
    return safe_relative_path(suffix)


def schema_values(node: object):
    """Yield every JSON object node in one schema tree."""
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from schema_values(value)
    elif isinstance(node, list):
        for item in node:
            yield from schema_values(item)


def schema_document_hits(schema: dict, label: str) -> list[str]:
    """Validate a JSON Schema document's declared draft, metaschema and refs."""
    draft = schema.get("$schema")
    if not isinstance(draft, str) or draft not in schema_engine.SUPPORTED_DRAFTS:
        return [f"{label}: unsupported or missing $schema draft {draft!r}"]
    hits = []
    if schema.get("type") != "object":
        hits.append(f"{label}: schema type must be 'object'")
    try:
        result = schema_engine.check_metaschema(schema)
    except schema_engine.SchemaEngineError as exc:
        hits.append(f"{label}: metaschema check failed ({exc})")
        return hits
    hits += [f"{label}: metaschema error: {error}" for error in result.metaschema_errors]
    for node in schema_values(schema):
        reference = node.get("$ref")
        if isinstance(reference, str) and not reference.startswith("#"):
            hits.append(f"{label}: remote schema reference refused: {reference}")
    return hits


def validate_instance_hits(text: str, schema: dict, label: str) -> list[str]:
    """Run the full local schema engine, turning engine refusals into findings."""
    try:
        result = schema_engine.validate_instance(text, schema, label)
    except schema_engine.SchemaEngineError as exc:
        return [f"{label}: schema validation refused ({exc})"]
    hits = [f"{label}: metaschema {error}" for error in result.metaschema_errors]
    hits += list(result.instance_errors)
    return hits


def audit_preflight_hits(context: MachineDocument, text: str) -> list[str]:
    """Check the audit preflight inventory arithmetic and policy identity."""
    data = json_object(text, context.doc)
    hits = missing_keys(data, ("contract_version", "digest_policy", "measurement_order",
                               "pre_copy", "frozen_bundle"), "audit-preflight")
    hits += unexpected_keys(data, ("contract_version", "digest_policy", "measurement_order",
                                   "pre_copy", "frozen_bundle"), "audit-preflight")
    if data.get("contract_version") != "1":
        hits.append("audit-preflight: contract_version must be '1'")
    if data.get("digest_policy") != digest_policy_name():
        hits.append("audit-preflight: digest_policy differs from the canonical policy")
    if not is_text_value(data.get("measurement_order")):
        hits.append("audit-preflight: measurement_order must be a nonempty string")
    hits += audit_pre_copy_hits(data.get("pre_copy"))
    hits += audit_frozen_hits(data.get("frozen_bundle"), data.get("pre_copy"))
    return hits


def inventory_totals(value: object) -> tuple[int, int] | None:
    """The (file count, total bytes) pair of one typed inventory bucket."""
    if not isinstance(value, dict):
        return None
    count, total = value.get("regular_file_count"), value.get("total_bytes")
    if not is_integer_value(count) or count < 0:
        return None
    if not is_integer_value(total) or total < 0:
        return None
    return count, total


def inventory_group_hits(rows: object, label: str, count: int | None,
                         total: int | None) -> list[str]:
    """Check one by-kind/by-mode grouping sums to the declared pre-copy totals."""
    if not isinstance(rows, dict) or not rows:
        return [f"audit-preflight pre_copy.{label} must be a nonempty object"]
    hits, count_sum, byte_sum = [], 0, 0
    for name in sorted(rows):
        bucket = inventory_totals(rows[name])
        if bucket is None:
            hits.append(f"audit-preflight pre_copy.{label}.{name} has invalid count or bytes")
            continue
        count_sum += bucket[0]
        byte_sum += bucket[1]
    if count is not None and count_sum != count:
        hits.append(f"audit-preflight pre_copy.{label}: regular_file_count {count_sum} "
                    f"differs from {count}")
    if total is not None and byte_sum != total:
        hits.append(f"audit-preflight pre_copy.{label}: total_bytes {byte_sum} differs from {total}")
    return hits


def audit_pre_copy_hits(pre_copy: object) -> list[str]:
    """Check the pre-copy measurements, grouped totals and budget flag."""
    if not isinstance(pre_copy, dict):
        return ["audit-preflight: pre_copy is not an object"]
    required = ("regular_file_count", "total_bytes", "byte_budget", "within_budget",
                "by_kind", "by_mode", "errors")
    hits = missing_keys(pre_copy, required, "audit-preflight pre_copy")
    hits += unexpected_keys(pre_copy, required, "audit-preflight pre_copy")
    count, total, budget = (pre_copy.get("regular_file_count"), pre_copy.get("total_bytes"),
                            pre_copy.get("byte_budget"))
    if not is_integer_value(count) or count < 0:
        hits.append("audit-preflight pre_copy: regular_file_count must be a nonnegative integer")
        count = None
    if not is_integer_value(total) or total < 0:
        hits.append("audit-preflight pre_copy: total_bytes must be a nonnegative integer")
        total = None
    if not is_integer_value(budget) or budget <= 0:
        hits.append("audit-preflight pre_copy: byte_budget must be a positive integer")
        budget = None
    within = pre_copy.get("within_budget")
    if not isinstance(within, bool):
        hits.append("audit-preflight pre_copy: within_budget must be a boolean")
    elif total is not None and budget is not None and within is not (total <= budget):
        hits.append("audit-preflight pre_copy: within_budget contradicts total_bytes and byte_budget")
    hits += inventory_group_hits(pre_copy.get("by_kind"), "by_kind", count, total)
    hits += inventory_group_hits(pre_copy.get("by_mode"), "by_mode", count, total)
    errors = pre_copy.get("errors")
    if not isinstance(errors, list) or errors:
        hits.append("audit-preflight pre_copy: errors must be an empty array")
    return hits


def audit_frozen_hits(frozen: object, pre_copy: object) -> list[str]:
    """Check the frozen bundle totals dominate the measured pre-copy totals."""
    if not isinstance(frozen, dict):
        return ["audit-preflight: frozen_bundle is not an object"]
    fields = ("regular_file_count", "total_bytes")
    hits = missing_keys(frozen, fields, "audit-preflight frozen_bundle")
    hits += unexpected_keys(frozen, fields, "audit-preflight frozen_bundle")
    frozen_totals = inventory_totals(frozen)
    if frozen_totals is None:
        return hits + ["audit-preflight frozen_bundle: invalid count or bytes"]
    pre_totals = inventory_totals(pre_copy)
    if pre_totals is None:
        return hits
    if frozen_totals[0] < pre_totals[0] or frozen_totals[1] < pre_totals[1]:
        hits.append("audit-preflight frozen_bundle: counts or bytes fall below pre_copy totals")
    return hits


def replay_hits(context: MachineDocument, text: str) -> list[str]:
    """Check one replay record against its declared bundle and live evidence."""
    case = context.relative.split("/")[1]
    expected_status = "pass" if case == "valid" else "error"
    data = json_object(text, context.doc)
    hits = replay_document_fields_hits(data, expected_status)
    expected_root = context.mapping_root / "replay" / case / "bundle"
    root = absolute_normalized_path(data.get("isolated_root"))
    if root is None:
        return hits + ["replay: isolated_root is not an absolute normalized path"]
    if root != expected_root:
        return hits + [f"replay: isolated_root {root} differs from declared root {expected_root}"]
    hits += replay_coverage_hits(data)
    expected_missing, error_hits = (replay_error_message(data) if expected_status == "error"
                                    else (None, []))
    if expected_status == "error":
        hits += error_hits
    bundle_hits, info = verify_bundle(root, expected_missing)
    hits += bundle_hits
    hits += replay_bundle_digest_hits(data, info)
    if expected_status == "pass":
        hits += replay_commands_hits(data.get("commands"), root)
    else:
        hits += replay_error_presence_hits(data, info, expected_missing)
    return hits


def replay_document_fields_hits(data: dict, expected_status: str) -> list[str]:
    """Validate the closed top-level replay record fields and status."""
    required = ("contract_version", "status", "exit_code", "bundle_digest", "isolated_root",
                "coverage", "commands", "external_fallback_detected")
    if expected_status == "error":
        required += ("error",)
    hits = missing_keys(data, required, "replay")
    hits += unexpected_keys(data, required, "replay")
    if data.get("contract_version") != "1":
        hits.append("replay: contract_version must be '1'")
    if data.get("status") != expected_status:
        hits.append(f"replay: status must be {expected_status!r} for this case")
    exit_code = data.get("exit_code")
    if not is_integer_value(exit_code):
        hits.append("replay: exit_code must be an integer")
    elif (expected_status == "pass" and exit_code != 0) or (expected_status == "error" and exit_code == 0):
        hits.append(f"replay: exit_code {exit_code} contradicts status {expected_status!r}")
    if data.get("external_fallback_detected") is not False:
        hits.append("replay: external_fallback_detected must be false")
    if not is_sha256_text(data.get("bundle_digest")):
        hits.append("replay: bundle_digest is not a sha256")
    return hits


def replay_coverage_hits(data: dict) -> list[str]:
    """Check the declared coverage scope and commands container type."""
    coverage = data.get("coverage")
    if not isinstance(coverage, dict):
        return ["replay: coverage is not an object"]
    hits = []
    if coverage.get("scope") != "small-fixture":
        hits.append("replay: coverage.scope must be 'small-fixture'")
    if coverage.get("full_corpus_replay") is not False:
        hits.append("replay: coverage.full_corpus_replay must be false")
    if coverage.get("full_corpus_status") != "not-ascertained":
        hits.append("replay: coverage.full_corpus_status must be 'not-ascertained'")
    if not isinstance(data.get("commands"), list):
        hits.append("replay: commands must be an array")
    return hits


def replay_error_message(data: dict) -> tuple[str | None, list[str]]:
    """Validate an error replay's structured failure and named missing file."""
    error = data.get("error")
    if not isinstance(error, dict):
        return None, ["replay error: error must be an object"]
    hits = missing_keys(error, ("type", "message"), "replay error")
    hits += unexpected_keys(error, ("type", "message"), "replay error")
    if not is_text_value(error.get("type")):
        hits.append("replay error: type must be a nonempty string")
    message = error.get("message")
    if not is_text_value(message):
        return None, hits + ["replay error: message must be a nonempty string"]
    prefix = "missing regular bundle file: "
    if not message.startswith(prefix):
        return None, hits + [f"replay error: unexpected message {message!r}"]
    relative = safe_relative_path(message[len(prefix):])
    if relative is None:
        return None, hits + [f"replay error: unsafe missing path in message {message!r}"]
    return relative, hits


def replay_error_presence_hits(data: dict, info: dict, expected_missing: str | None) -> list[str]:
    """Check the named missing file agrees with the manifest and live absence."""
    hits = []
    commands = data.get("commands")
    if not isinstance(commands, list) or commands:
        hits.append("replay: error status requires an empty commands array")
    if expected_missing is None:
        return hits
    if expected_missing not in info["declared_paths"]:
        hits.append(f"replay error: named missing file {expected_missing} is not declared "
                    "in the audit manifest")
    if expected_missing not in info["missing"]:
        hits.append(f"replay error: named missing file {expected_missing} is present in the bundle")
    return hits


def verify_bundle(root: Path, expected_missing: str | None) -> tuple[list[str], dict]:
    """Verify bundle metadata, declared payloads and deterministic digest."""
    info = {"computed_digest": None, "declared_paths": set(), "missing": set(), "declared_bytes": 0}
    if root.is_symlink() or not root.is_dir():
        return [f"replay bundle root is not a regular directory: {root}"], info
    manifest = None
    for name in ("audit-manifest.json", "audit-manifest.schema.json", "bundle-roots.json"):
        path, reason = live_regular_file(root, name)
        if path is None:
            return [f"replay bundle metadata {name} {reason}"], info
        payload = json_object(read(path), f"replay bundle {name}")
        if name == "audit-manifest.json":
            manifest = payload
    if manifest is None:
        return ["replay bundle metadata audit-manifest.json is unavailable"], info
    header_hits, rows = audit_manifest_header_hits(manifest)
    if not rows:
        return header_hits, info
    payload_hits, info = audit_manifest_payload_hits(root, rows, expected_missing)
    hits = header_hits + payload_hits + audit_manifest_totals_hits(manifest, info)
    return hits, info


def audit_manifest_header_hits(manifest: dict) -> tuple[list[str], list]:
    """Validate the closed audit-manifest header and return its file rows."""
    hits = missing_keys(manifest, AUDIT_MANIFEST_FIELDS, "replay audit manifest")
    hits += unexpected_keys(manifest, AUDIT_MANIFEST_FIELDS, "replay audit manifest")
    if manifest.get("contract_version") != "1":
        hits.append("replay audit manifest: contract_version must be '1'")
    if manifest.get("digest_policy") != digest_policy_name():
        hits.append("replay audit manifest: digest_policy differs from the canonical policy")
    for field in ("byte_budget", "total_bytes", "regular_file_count"):
        value = manifest.get(field)
        if not is_integer_value(value) or value < (1 if field == "byte_budget" else 0):
            hits.append(f"replay audit manifest: {field} has an invalid integer value")
    instruments = manifest.get("instrument_digests")
    if not isinstance(instruments, dict) or any(not is_sha256_text(item)
                                                for item in instruments.values()):
        hits.append("replay audit manifest: instrument_digests must map names to sha256 values")
    if not isinstance(manifest.get("working_deltas"), list):
        hits.append("replay audit manifest: working_deltas must be an array")
    rows = manifest.get("files")
    if not isinstance(rows, list) or not rows:
        return hits + ["replay audit manifest: files must be a nonempty array"], []
    return hits, rows


def audit_row_shape_hits(row: object, index: int) -> tuple[list[str], dict | None]:
    """Validate one closed audit-manifest file row and its safe identity."""
    label = f"replay audit manifest row {index}"
    if not isinstance(row, dict):
        return [f"{label}: not an object"], None
    hits = missing_keys(row, AUDIT_ROW_FIELDS, label)
    hits += unexpected_keys(row, AUDIT_ROW_FIELDS, label)
    bundle_path = safe_relative_path(row.get("bundle_path"))
    if bundle_path is None:
        hits.append(f"{label}: unsafe bundle_path {row.get('bundle_path')!r}")
    if not is_text_value(row.get("id")):
        hits.append(f"{label}: id must be a nonempty string")
    if row.get("kind") not in AUDIT_KINDS:
        hits.append(f"{label}: unknown kind {row.get('kind')!r}")
    if row.get("mode") not in ("head", "working"):
        hits.append(f"{label}: unknown mode {row.get('mode')!r}")
    for field in ("source_root", "path"):
        if safe_relative_path(row.get(field)) is None:
            hits.append(f"{label}: unsafe {field} {row.get(field)!r}")
    revision = row.get("source_revision")
    valid_revision = revision == "unknown" or (
        isinstance(revision, str) and bool(re.fullmatch(r"[0-9a-f]{40}", revision))
        and revision != "0" * 40)
    if not valid_revision:
        hits.append(f"{label}: ambiguous source_revision {revision!r}")
    if not is_sha256_text(row.get("sha256")):
        hits.append(f"{label}: sha256 is not a sha256")
    if not is_integer_value(row.get("bytes")) or row["bytes"] < 0:
        hits.append(f"{label}: bytes must be a nonnegative integer")
    if bundle_path is None or not is_sha256_text(row.get("sha256")) or not is_integer_value(row.get("bytes")):
        return hits, None
    return hits, {"bundle_path": bundle_path, "bytes": row["bytes"],
                  "sha256": row["sha256"], "id": row.get("id")}


def audit_payload_file_hits(root: Path, row: dict, expected_missing: str | None,
                            info: dict) -> list[str]:
    """Verify one declared payload's presence, byte count and content digest."""
    bundle_path = row["bundle_path"]
    path, reason = live_regular_file(root, bundle_path)
    if path is None:
        info["missing"].add(bundle_path)
        if bundle_path != expected_missing or reason != "is missing":
            return [f"replay bundle payload {bundle_path} {reason}"]
        return []
    if bundle_path == expected_missing:
        return [f"replay bundle payload {bundle_path} should be missing"]
    try:
        data = path.read_bytes()
    except OSError as exc:
        return [f"replay bundle payload {bundle_path}: unreadable ({exc.strerror})"]
    hits = []
    if len(data) != row["bytes"]:
        hits.append(f"replay bundle payload {bundle_path}: byte count {len(data)} != {row['bytes']}")
    if content_digest_bytes(data) != row["sha256"]:
        hits.append(f"replay bundle payload {bundle_path}: content digest differs")
    return hits


def audit_manifest_payload_hits(root: Path, rows: list,
                                expected_missing: str | None) -> tuple[list[str], dict]:
    """Verifies every manifest row and computes the declared bundle digest."""
    info = {"computed_digest": None, "declared_paths": set(), "missing": set(), "declared_bytes": 0}
    hits, identifiers, digest_rows = [], set(), []
    for index, row in enumerate(rows):
        shape_hits, normalized = audit_row_shape_hits(row, index)
        hits += shape_hits
        if normalized is None:
            continue
        bundle_path = normalized["bundle_path"]
        if bundle_path in info["declared_paths"]:
            hits.append(f"replay audit manifest: duplicate bundle path {bundle_path}")
            continue
        info["declared_paths"].add(bundle_path)
        if normalized["id"] in identifiers:
            hits.append(f"replay audit manifest: duplicate identity {normalized['id']}")
        identifiers.add(normalized["id"])
        info["declared_bytes"] += normalized["bytes"]
        digest_rows.append((bundle_path, normalized["bytes"], normalized["sha256"]))
        hits += audit_payload_file_hits(root, normalized, expected_missing, info)
    if digest_rows:
        digest = hashlib.sha256()
        for bundle_path, byte_count, sha256_value in sorted(digest_rows):
            digest.update(f"{bundle_path}\0{byte_count}\0{sha256_value}\n".encode("ascii"))
        info["computed_digest"] = digest.hexdigest()
    return hits, info


def audit_manifest_totals_hits(manifest: dict, info: dict) -> list[str]:
    """Cross-check declared regular-file count, total bytes and byte budget."""
    hits = []
    if is_integer_value(manifest.get("regular_file_count")):
        if manifest["regular_file_count"] != len(info["declared_paths"]):
            hits.append(f"replay audit manifest: regular_file_count {manifest['regular_file_count']} "
                        f"differs from declared rows {len(info['declared_paths'])}")
    if is_integer_value(manifest.get("total_bytes")):
        if manifest["total_bytes"] != info["declared_bytes"]:
            hits.append(f"replay audit manifest: total_bytes {manifest['total_bytes']} "
                        f"differs from row sum {info['declared_bytes']}")
    budget = manifest.get("byte_budget")
    if is_integer_value(budget) and info["declared_bytes"] > budget:
        hits.append("replay audit manifest: declared bytes exceed byte_budget")
    return hits


def replay_bundle_digest_hits(data: dict, info: dict) -> list[str]:
    """Compare the replay bundle_digest with the declared manifest digest."""
    declared = data.get("bundle_digest")
    computed = info.get("computed_digest")
    if not is_sha256_text(declared):
        return ["replay: bundle_digest is not a sha256"]
    if computed is None:
        return ["replay: bundle digest cannot be verified from the audit manifest"]
    if declared != computed:
        return [f"replay: bundle_digest {declared} does not match manifest digest {computed}"]
    return []


def replay_commands_hits(commands: object, root: Path) -> list[str]:
    """Validate every recorded replay command, its streams and outputs."""
    if not isinstance(commands, list) or not commands:
        return ["replay: valid status requires a nonempty commands array"]
    hits = []
    for index, command in enumerate(commands):
        hits += replay_command_hits(command, index, root)
    return hits


def replay_command_hits(command: object, index: int, root: Path) -> list[str]:
    """Validate one recorded command record against the isolated bundle."""
    label = f"replay command {index}"
    if not isinstance(command, dict):
        return [f"{label}: not an object"]
    required = ("id", "argv", "template_argv", "cwd", "environment", "exit_code", "stdout",
                "stderr", "stdout_sha256", "stderr_sha256", "outputs")
    hits = missing_keys(command, required, label)
    hits += unexpected_keys(command, required, label)
    if not is_text_value(command.get("id")):
        hits.append(f"{label}: id must be a nonempty string")
    hits += replay_argv_hits(command, root, label)
    cwd = absolute_normalized_path(command.get("cwd"))
    if cwd is None:
        hits.append(f"{label}: cwd is not an absolute normalized path")
    else:
        hits += bundle_directory_hits(str(cwd), root, label, "cwd")
    hits += replay_environment_hits(command.get("environment"), root, label)
    if command.get("exit_code") != 0:
        hits.append(f"{label}: exit_code must be 0 for a passing replay")
    hits += replay_stream_hits(command, label)
    hits += replay_outputs_hits(command.get("outputs"), root, label)
    return hits


def bundle_argument_hits(item: str, root: Path, label: str) -> list[str]:
    """Require one absolute command path argument to stay inside the bundle."""
    candidate = Path(os.path.normpath(item))
    if candidate == root:
        return [] if root.is_dir() else [f"{label}: bundle argument is not a directory: {item}"]
    if not within_root(candidate, root):
        return [f"{label}: absolute argument escapes the bundle: {item}"]
    relative = candidate.relative_to(root).as_posix()
    if not symlink_free_components(root, relative):
        return [f"{label}: absolute argument is behind a symlink: {item}"]
    if not candidate.exists():
        return [f"{label}: absolute argument does not exist: {item}"]
    return []


def replay_argv_hits(command: dict, root: Path, label: str) -> list[str]:
    """Check argv is the template expansion and every absolute argument exists."""
    argv, template = command.get("argv"), command.get("template_argv")
    if not isinstance(argv, list) or not argv or any(not isinstance(item, str) for item in argv):
        return [f"{label}: argv must be a nonempty array of strings"]
    hits = []
    if (not isinstance(template, list) or len(template) != len(argv)
            or any(not isinstance(item, str) for item in template)):
        hits.append(f"{label}: template_argv must be a string array matching argv")
    else:
        expanded = [item.replace("{bundle}", str(root)) for item in template]
        if any("{" in item or "}" in item for item in expanded):
            hits.append(f"{label}: template_argv has an unresolved placeholder")
        elif expanded != argv:
            hits.append(f"{label}: argv is not the expansion of template_argv")
    executable = Path(argv[0])
    if not executable.is_absolute() or not executable.is_file() or not os.access(executable, os.X_OK):
        hits.append(f"{label}: executable is not an absolute executable file: {argv[0]}")
    for item in argv[1:]:
        if item.startswith("/"):
            hits += bundle_argument_hits(item, root, label)
    return hits


def bundle_directory_hits(raw: object, root: Path, label: str, what: str) -> list[str]:
    """Require one environment path entry to be an existing bundle directory."""
    if not isinstance(raw, str) or not raw or not os.path.isabs(raw):
        return [f"{label}: {what} is not an absolute path: {raw!r}"]
    candidate = Path(os.path.normpath(raw))
    if candidate != root:
        if not within_root(candidate, root) or not symlink_free_components(
                root, candidate.relative_to(root).as_posix()):
            return [f"{label}: {what} escapes the bundle: {raw}"]
    if not candidate.is_dir():
        return [f"{label}: {what} is not a directory: {raw}"]
    return []


def environment_path_hits(value: object, root: Path, label: str, name: str,
                          allow_system: bool) -> list[str]:
    """Validate a declared PATH/PYTHONPATH list against the isolated bundle."""
    if not isinstance(value, str) or not value:
        return [f"{label}: environment {name} must be a colon-separated path list"]
    hits = []
    for entry in value.split(":"):
        if allow_system and entry in ("/usr/bin", "/bin"):
            continue
        hits += bundle_directory_hits(entry, root, label, f"{name} entry")
    return hits


def replay_environment_hits(environment: object, root: Path, label: str) -> list[str]:
    """Validate the deterministic replay environment and its rooted paths."""
    if not isinstance(environment, dict) or any(
            not isinstance(key, str) or not isinstance(value, str)
            for key, value in environment.items()):
        return [f"{label}: environment must be a string mapping"]
    hits = []
    expected = {"LC_ALL": "C", "LANG": "C", "TZ": "UTC",
                "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1"}
    for key, value in sorted(expected.items()):
        if environment.get(key) != value:
            hits.append(f"{label}: environment {key} must be {value!r}")
    hits += environment_path_hits(environment.get("PATH"), root, label, "PATH", True)
    hits += environment_path_hits(environment.get("PYTHONPATH"), root, label, "PYTHONPATH", False)
    return hits


def replay_stream_hits(command: dict, label: str) -> list[str]:
    """Validate captured stdout/stderr text and their declared sha256 values."""
    hits = []
    for name in ("stdout", "stderr"):
        text, recorded = command.get(name), command.get(f"{name}_sha256")
        if not isinstance(text, str):
            hits.append(f"{label}: {name} must be a string")
            continue
        if not is_sha256_text(recorded):
            hits.append(f"{label}: {name}_sha256 is not a sha256")
            continue
        actual = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if actual != recorded:
            hits.append(f"{label}: {name} does not match its recorded sha256")
    return hits


def replay_output_payload_hits(output: dict, path: Path, relative: str, label: str) -> list[str]:
    """Compare one JSON output's recorded payload with the bytes on disk."""
    if "payload" not in output:
        return [f"{label}: JSON output {relative} lacks a payload"]
    try:
        actual = json.loads(read(path))
    except json.JSONDecodeError as exc:
        return [f"{label}: output {relative} is not valid JSON ({exc.msg})"]
    if actual != output.get("payload"):
        return [f"{label}: output {relative} payload differs from file content"]
    return []


def replay_output_hits(output: object, root: Path, index: int, label: str) -> list[str]:
    """Verify one command output path, byte count, digest and payload."""
    where = f"{label} output {index}"
    if not isinstance(output, dict):
        return [f"{where}: not an object"]
    hits = ["{0}: carries an error".format(where)] if "error" in output else []
    absolute = absolute_normalized_path(output.get("path"))
    if absolute is None:
        return hits + [f"{where}: path is not absolute normalized"]
    if not within_root(absolute, root) or absolute == root:
        return hits + [f"{where}: path escapes the bundle"]
    relative = absolute.relative_to(root).as_posix()
    path, reason = live_regular_file(root, relative)
    if path is None:
        return hits + [f"{where}: {reason}"]
    try:
        data = path.read_bytes()
    except OSError as exc:
        return hits + [f"{where}: unreadable ({exc.strerror})"]
    if not is_integer_value(output.get("bytes")) or len(data) != output.get("bytes"):
        hits.append(f"{where}: byte count differs")
    if not is_sha256_text(output.get("sha256")) or content_digest_bytes(data) != output.get("sha256"):
        hits.append(f"{where}: sha256 differs")
    if relative.endswith(".json"):
        hits += replay_output_payload_hits(output, path, relative, where)
    return hits


def replay_outputs_hits(outputs: object, root: Path, label: str) -> list[str]:
    """Require a nonempty outputs array and verify every recorded output."""
    if not isinstance(outputs, list) or not outputs:
        return [f"{label}: outputs must be a nonempty array"]
    hits = []
    for index, output in enumerate(outputs):
        hits += replay_output_hits(output, root, index, label)
    return hits


def scenario_manifest_shape_hits(manifest: dict, label: str,
                                 expected_scenario: int | None) -> tuple[list[str], list[tuple[str, str]]]:
    """Validate one scenario fixture manifest and return (fixture, prediction) pairs."""
    fields = ("contract_version", "scenario", "full_domain_regression",
              "legacy_regression", "observations")
    hits = missing_keys(manifest, fields, label)
    hits += unexpected_keys(manifest, fields, label)
    if manifest.get("contract_version") != "1":
        hits.append(f"{label}: contract_version must be '1'")
    if expected_scenario is not None and manifest.get("scenario") != expected_scenario:
        hits.append(f"{label}: scenario {manifest.get('scenario')!r} != {expected_scenario}")
    if not isinstance(manifest.get("full_domain_regression"), dict):
        hits.append(f"{label}: full_domain_regression must be an object")
    if not isinstance(manifest.get("legacy_regression"), dict):
        hits.append(f"{label}: legacy_regression must be an object")
    observations = manifest.get("observations")
    if not isinstance(observations, list) or not observations:
        return hits + [f"{label}: observations must be a nonempty array"], []
    pairs, seen = [], set()
    for index, item in enumerate(observations):
        item_label = f"{label} observation {index}"
        if not isinstance(item, dict):
            hits.append(f"{item_label}: not an object")
            continue
        fields = ("fixture_id", "prediction", "kind", "input")
        hits += missing_keys(item, fields, item_label)
        hits += unexpected_keys(item, fields, item_label)
        fixture_id, prediction = item.get("fixture_id"), item.get("prediction")
        if not is_text_value(fixture_id) or not is_text_value(prediction):
            hits.append(f"{item_label}: fixture_id and prediction must be nonempty strings")
            continue
        if not is_text_value(item.get("kind")) or not isinstance(item.get("input"), dict):
            hits.append(f"{item_label}: kind must be text and input must be an object")
        if fixture_id in seen:
            hits.append(f"{item_label}: duplicate fixture_id {fixture_id}")
            continue
        seen.add(fixture_id)
        pairs.append((fixture_id, prediction))
    return hits, pairs


def answer_key_hits(context: MachineDocument, text: str) -> list[str]:
    """Check the answer key's closed shape and every declared local reference."""
    data = json_object(text, context.doc)
    hits = missing_keys(data, ANSWER_KEY_FIELDS, "answer-key")
    hits += unexpected_keys(data, ANSWER_KEY_FIELDS, "answer-key")
    if data.get("contract_version") != "1":
        hits.append("answer-key: contract_version must be '1'")
    if not is_text_value(data.get("prediction_id")):
        hits.append("answer-key: prediction_id must be a nonempty string")
    if not is_text_value(data.get("valid_control")):
        hits.append("answer-key: valid_control must be a nonempty string")
    hits += answer_key_scenarios_hits(context, data)
    hits += answer_key_manual_hits(context, data.get("manual_inspection"))
    hits += answer_key_schema_ref_hits(context, data.get("objective_summary_schema"))
    hits += answer_key_arm_hits(data.get("arm_sources"))
    hits += answer_key_expectations_hits(data.get("expectations"))
    return hits


def answer_key_scenarios_hits(context: MachineDocument, data: dict) -> list[str]:
    """Cross-check scenario observations against their fixture manifests."""
    observations, manifests = data.get("scenario_observations"), data.get("scenario_manifests")
    if not isinstance(observations, dict) or not observations:
        return ["answer-key: scenario_observations must be a nonempty object"]
    if not isinstance(manifests, dict):
        return ["answer-key: scenario_manifests must be an object"]
    hits = []
    if set(observations) != set(manifests):
        hits.append("answer-key: scenario_observations and scenario_manifests keys differ")
    if set(observations) != set(PILOT_PREDICTIONS):
        hits.append(f"answer-key: scenario keys must be {sorted(PILOT_PREDICTIONS)}, "
                    f"got {sorted(observations)}")
    for key in sorted(observations):
        predictions = observations.get(key)
        if (not isinstance(predictions, list) or not predictions
                or any(not is_text_value(item) for item in predictions)
                or len(set(predictions)) != len(predictions)):
            hits.append(f"answer-key: scenario_observations.{key} must hold unique labels")
            continue
        if any(not re.fullmatch(r"P[1-8]", item) for item in predictions):
            hits.append(f"answer-key: scenario_observations.{key} has a non-prediction label")
        hits += answer_key_scenario_manifest_hits(context, key, manifests.get(key), predictions)
    return hits


def answer_key_scenario_manifest_hits(context: MachineDocument, key: str,
                                      declared: object, predictions: list[str]) -> list[str]:
    """Verify one scenario manifest file, its fixtures and prediction set."""
    relative = safe_relative_path(declared)
    if relative is None:
        return [f"answer-key: scenario_manifests.{key} is not a safe relative path"]
    path, reason = live_regular_file(context.evaluation_root, relative)
    if path is None:
        return [f"answer-key: scenario_manifests.{key} {relative} {reason}"]
    manifest = json_object(read(path), f"answer-key scenario manifest {relative}")
    scenario = int(key) if key.isdigit() else None
    hits, pairs = scenario_manifest_shape_hits(manifest, f"answer-key scenario manifest {relative}",
                                               scenario)
    fixture_predictions = {prediction for _fixture_id, prediction in pairs}
    if fixture_predictions != set(predictions):
        hits.append(f"answer-key: scenario {key} fixture predictions differ from "
                    "scenario_observations")
    return hits


def answer_key_manual_hits(context: MachineDocument, manual: object) -> list[str]:
    """Verify the manual inspection template and schema references exist and parse."""
    if not isinstance(manual, dict):
        return ["answer-key: manual_inspection is not an object"]
    fields = ("template", "schema", "flags")
    hits = missing_keys(manual, fields, "answer-key manual_inspection")
    hits += unexpected_keys(manual, fields, "answer-key manual_inspection")
    for field in ("template", "schema"):
        relative = safe_relative_path(manual.get(field))
        if relative is None:
            hits.append(f"answer-key: manual_inspection.{field} is not a safe relative path")
            continue
        path, reason = live_regular_file(context.evaluation_root, relative)
        if path is None:
            hits.append(f"answer-key: manual_inspection.{field} {relative} {reason}")
            continue
        json_object(read(path), f"answer-key manual_inspection.{field}")
    flags = manual.get("flags")
    if (not isinstance(flags, list) or not flags
            or any(not is_text_value(item) for item in flags)
            or len(set(flags)) != len(flags)):
        hits.append("answer-key: manual_inspection.flags must hold unique nonempty labels")
    return hits


def answer_key_schema_ref_hits(context: MachineDocument, declared: object) -> list[str]:
    """Verify the referenced objective schema exists, parses and is a supported schema."""
    relative = safe_relative_path(declared)
    if relative is None:
        return ["answer-key: objective_summary_schema is not a safe relative path"]
    path, reason = live_regular_file(context.evaluation_root, relative)
    if path is None:
        return [f"answer-key: objective_summary_schema {relative} {reason}"]
    schema = json_object(read(path), "answer-key objective_summary_schema")
    return schema_document_hits(schema, "answer-key objective_summary_schema")


def answer_key_arm_hits(arm_sources: object) -> list[str]:
    """Verify old/new arm source directories are absolute existing directories."""
    if not isinstance(arm_sources, dict):
        return ["answer-key: arm_sources is not an object"]
    if set(arm_sources) != {"old", "new"}:
        return [f"answer-key: arm_sources keys must be old and new, got {sorted(arm_sources)}"]
    hits = []
    for arm in ("old", "new"):
        entries = arm_sources.get(arm)
        if not isinstance(entries, dict) or not entries:
            hits.append(f"answer-key: arm_sources.{arm} must be a nonempty object")
            continue
        for name in sorted(entries):
            raw = entries[name]
            path = absolute_normalized_path(raw)
            if path is None:
                hits.append(f"answer-key: arm_sources.{arm}.{name} is not absolute normalized: "
                            f"{raw!r}")
                continue
            if path.is_symlink() or not path.is_dir():
                hits.append(f"answer-key: arm_sources.{arm}.{name} is not an existing directory: "
                            f"{path}")
    return hits


def answer_key_expectations_hits(expectations: object) -> list[str]:
    """Verify the expectation block carries P1..P8 with nonempty old/new forms."""
    if not isinstance(expectations, dict):
        return ["answer-key: expectations is not an object"]
    expected_keys = {f"P{index}" for index in range(1, 9)}
    hits = []
    if set(expectations) != expected_keys:
        hits.append(f"answer-key: expectations keys must be P1..P8, got {sorted(expectations)}")
    for name in sorted(expectations):
        if name not in expected_keys:
            continue
        row = expectations.get(name)
        if not isinstance(row, dict) or set(row) != {"old", "new"}:
            hits.append(f"answer-key: expectations.{name} must have old and new fields")
            continue
        if not is_text_value(row.get("old")):
            hits.append(f"answer-key: expectations.{name}.old must be a nonempty string")
        new_values = row.get("new")
        if (not isinstance(new_values, list) or not new_values
                or any(not is_text_value(item) for item in new_values)
                or len(set(new_values)) != len(new_values)):
            hits.append(f"answer-key: expectations.{name}.new must hold unique nonempty labels")
    return hits


def objective_schema_hits(context: MachineDocument, text: str) -> list[str]:
    """Validate the standalone objective-summary schema document."""
    schema = json_object(text, context.doc)
    return schema_document_hits(schema, "objective-summary.schema.json")


def objective_summary_hits(context: MachineDocument, text: str) -> list[str]:
    """Validate the objective aggregate against its schema and the pilot manifest."""
    data = json_object(text, context.doc)
    hits = []
    schema_path, reason = live_regular_file(context.evaluation_root,
                                           "objective-summary.schema.json")
    if schema_path is None:
        hits.append(f"objective-summary: referenced schema objective-summary.schema.json {reason}")
    else:
        schema = json_object(read(schema_path), "objective-summary schema")
        hits += schema_document_hits(schema, "objective-summary schema")
        hits += validate_instance_hits(text, schema, "objective-summary.json")
    hits += objective_manifest_link_hits(context, data)
    return hits


def objective_manifest_link_hits(context: MachineDocument, data: dict) -> list[str]:
    """Bind summary runs/history/divergent ids to the real pilot manifest."""
    path, reason = live_regular_file(context.evaluation_root, "pilot/log-manifest.json")
    if path is None:
        return [f"objective-summary: pilot manifest pilot/log-manifest.json {reason}"]
    manifest = json_object(read(path), "pilot manifest")
    runs = manifest.get("runs")
    if not isinstance(runs, list):
        return ["objective-summary: pilot manifest runs is not an array"]
    raw_ids = [row.get("run_id") if isinstance(row, dict) else None for row in runs]
    hits = []
    if any(not is_text_value(item) for item in raw_ids) or len(set(raw_ids)) != len(raw_ids):
        hits.append("objective-summary: pilot manifest run ids are malformed or repeated")
    manifest_ids = {item for item in raw_ids if isinstance(item, str)}
    for field in ("runs", "history"):
        rows = data.get(field)
        if not isinstance(rows, list):
            continue
        ids = [row.get("run_id") if isinstance(row, dict) else None for row in rows]
        if any(not isinstance(item, str) for item in ids):
            hits.append(f"objective-summary: {field} entries must carry string run ids")
        elif len(set(ids)) != len(ids):
            hits.append(f"objective-summary: {field} has duplicate run ids")
        elif set(ids) != manifest_ids:
            hits.append(f"objective-summary: {field} run ids differ from the pilot manifest "
                        f"(missing={sorted(manifest_ids - set(ids))}, "
                        f"extra={sorted(set(ids) - manifest_ids)})")
    hits += objective_divergent_hits(data.get("divergent_cases"), manifest_ids)
    hits += objective_hash_hits(data.get("full_domain_regression_hashes"))
    return hits


def objective_divergent_hits(value: object, manifest_ids: set[str]) -> list[str]:
    """Check divergent_cases is a subset of manifest run ids."""
    if not isinstance(value, list):
        return []
    if any(not isinstance(item, str) for item in value):
        return ["objective-summary: divergent_cases must contain strings"]
    unknown = sorted(set(value) - manifest_ids)
    if unknown:
        return [f"objective-summary: divergent_cases names ids absent from the pilot manifest: "
                f"{unknown}"]
    return []


def objective_hash_hits(value: object) -> list[str]:
    """Check full_domain_regression_hashes holds sha256 identities, not paths."""
    if not isinstance(value, list):
        return []
    bad = [item for item in value if not is_sha256_text(item)]
    if bad:
        return [f"objective-summary: full_domain_regression_hashes contains non-sha256 "
                f"values: {bad}"]
    return []


def parse_python_source(text: str, label: str) -> ast.AST:
    """Parse Python statically; a syntax error is a typed input failure."""
    pilot_probe_bump("python_parses")
    pilot_probe_trace("python_parse", label, None, {"chars": len(text)})
    try:
        return ast.parse(text, filename=label)
    except SyntaxError as exc:
        raise InputError(f"{label}: invalid Python syntax ({exc.msg}, line {exc.lineno})") from exc


def module_definitions(tree: ast.AST) -> tuple[dict[str, ast.AST], set[str]]:
    """Collect top-level constant assignments and function names from a module."""
    constants, functions = {}, set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            functions.add(node.name)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    constants[target.id] = node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.value is not None:
                constants[node.target.id] = node.value
    return constants, functions


def literal_constant(constants: dict[str, ast.AST], name: str, label: str,
                     hits: list[str]) -> object:
    """Evaluate one assignment only if it is a pure Python literal."""
    node = constants.get(name)
    if node is None:
        hits.append(f"{label}: required assignment {name} is missing")
        return None
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError) as exc:
        hits.append(f"{label}: {name} is not a literal constant ({exc})")
        return None


def string_set_constant(constants: dict[str, ast.AST], name: str, label: str,
                        hits: list[str]) -> set[str] | None:
    """Read a literal collection of unique nonempty strings, allowing frozenset({...})."""
    node = constants.get(name)
    if node is None:
        hits.append(f"{label}: required assignment {name} is missing")
        return None
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id in ("frozenset", "set") and len(node.args) == 1
            and not node.keywords):
        node = node.args[0]
    try:
        value = ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError) as exc:
        hits.append(f"{label}: {name} is not a literal collection ({exc})")
        return None
    if (not isinstance(value, (set, frozenset, list, tuple)) or not value
            or any(not is_text_value(item) for item in value)
            or len(set(value)) != len(value)):
        hits.append(f"{label}: {name} must hold unique nonempty strings")
        return None
    return set(value)


def imported_module_names(tree: ast.AST) -> set[str]:
    """Top-level module names imported anywhere in one Python syntax tree."""
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    return imported


def local_import_hits(tree: ast.AST, evaluation_root: Path, label: str,
                      modules: tuple[str, ...]) -> list[str]:
    """Require statically imported local sibling modules to exist as regular files."""
    imported = imported_module_names(tree)
    hits = []
    for module in modules:
        if module not in imported:
            continue
        relative = f"{module}.py"
        path, reason = live_regular_file(evaluation_root, relative)
        if path is None:
            hits.append(f"{label}: imports local module {module}, but {relative} {reason}")
    return hits


def evaluate_metadata_hits(constants: dict[str, ast.AST]) -> tuple[list[str], str | None]:
    """Validate the frozen EVAL_METADATA literal and return its prediction id."""
    hits: list[str] = []
    metadata = literal_constant(constants, "EVAL_METADATA", "evaluate.py", hits)
    if not isinstance(metadata, dict):
        if metadata is not None:
            hits.append("evaluate.py: EVAL_METADATA must be a literal object")
        return hits, None
    fields = ("prediction_id", "scenarios", "arms", "repetitions", "tokens_unavailable",
              "speed_claim", "full_domain_regression")
    hits += missing_keys(metadata, fields, "evaluate.py EVAL_METADATA")
    prediction_id = metadata.get("prediction_id")
    if not is_text_value(prediction_id):
        hits.append("evaluate.py: EVAL_METADATA.prediction_id must be a nonempty string")
        prediction_id = None
    scenarios, arms = metadata.get("scenarios"), metadata.get("arms")
    if not isinstance(scenarios, (list, tuple)) or tuple(scenarios) != (1, 2):
        hits.append("evaluate.py: EVAL_METADATA.scenarios must be (1, 2)")
    if not isinstance(arms, (list, tuple)) or tuple(arms) != ("old", "new"):
        hits.append("evaluate.py: EVAL_METADATA.arms must be ('old', 'new')")
    repetitions = metadata.get("repetitions")
    if not is_integer_value(repetitions) or repetitions <= 0:
        hits.append("evaluate.py: EVAL_METADATA.repetitions must be a positive integer")
    if not is_text_value(metadata.get("tokens_unavailable")):
        hits.append("evaluate.py: EVAL_METADATA.tokens_unavailable must be text")
    if not isinstance(metadata.get("speed_claim"), bool):
        hits.append("evaluate.py: EVAL_METADATA.speed_claim must be a boolean")
    if not is_text_value(metadata.get("full_domain_regression")):
        hits.append("evaluate.py: EVAL_METADATA.full_domain_regression must be text")
    return hits, prediction_id


PREDICTION_BEGIN = "PREDICTION BEGIN\n"
PREDICTION_END = "\nPREDICTION END"


def evaluate_prediction_block(tree: ast.AST) -> tuple[str | None, list[str]]:
    """Extract the exact PREDICTION BEGIN/END block statically."""
    docstring = ast.get_docstring(tree)
    if (not isinstance(docstring, str)
            or not docstring.startswith(PREDICTION_BEGIN)
            or not docstring.endswith(PREDICTION_END)):
        return None, ["evaluate.py: PREDICTION block delimiter is missing or malformed "
                      "in the module docstring"]
    block = docstring[len(PREDICTION_BEGIN):-len(PREDICTION_END)]
    if not block:
        return None, ["evaluate.py: PREDICTION block is empty"]
    return block, []


def restricted_prediction_derivation(node: ast.AST, docstring: str) -> str | None:
    """Statically evaluate the documented __doc__ removeprefix/removesuffix shape."""
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.Add):
        return None
    if not (isinstance(node.right, ast.Constant) and node.right.value == "\n"):
        return None
    suffix_call = node.left
    if not (isinstance(suffix_call, ast.Call)
            and isinstance(suffix_call.func, ast.Attribute)
            and suffix_call.func.attr == "removesuffix"
            and len(suffix_call.args) == 1 and not suffix_call.keywords):
        return None
    if not (isinstance(suffix_call.args[0], ast.Constant)
            and suffix_call.args[0].value == "\nPREDICTION END"):
        return None
    prefix_call = suffix_call.func.value
    if not (isinstance(prefix_call, ast.Call)
            and isinstance(prefix_call.func, ast.Attribute)
            and prefix_call.func.attr == "removeprefix"
            and len(prefix_call.args) == 1 and not prefix_call.keywords):
        return None
    if not (isinstance(prefix_call.args[0], ast.Constant)
            and prefix_call.args[0].value == "PREDICTION BEGIN\n"):
        return None
    doc_node = prefix_call.func.value
    if not (isinstance(doc_node, ast.Name) and doc_node.id == "__doc__"):
        return None
    return docstring.removeprefix("PREDICTION BEGIN\n").removesuffix(
        "\nPREDICTION END") + "\n"


def prediction_binding_hits(node: ast.AST, block: str, docstring: str) -> list[str]:
    """Accept only a literal equal to block+newline or the documented derivation."""
    expected = block + "\n"
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        if node.value != expected:
            return ["evaluate.py: PREDICTION literal differs from the module docstring "
                    "block plus newline"]
        return []
    derived = restricted_prediction_derivation(node, docstring)
    if derived is None:
        return ["evaluate.py: PREDICTION binding is not a string literal or the documented "
                "__doc__ removeprefix/removesuffix derivation"]
    if derived != expected:
        return ["evaluate.py: PREDICTION derivation differs from the module docstring "
                "block plus newline"]
    return []


def evaluate_prediction_hits(constants: dict[str, ast.AST], tree: ast.AST,
                             prediction_id: str | None) -> list[str]:
    """Check the static PREDICTION binding and its module docstring block."""
    hits = []
    if "PREDICTION" not in constants:
        hits.append("evaluate.py: required assignment PREDICTION is missing")
    block, block_hits = evaluate_prediction_block(tree)
    hits += block_hits
    docstring = ast.get_docstring(tree) or ""
    if block is not None:
        if prediction_id is None:
            hits.append("evaluate.py: PREDICTION block requires a nonempty metadata "
                        "prediction_id")
        else:
            first_line = block.splitlines()[0] if block.splitlines() else ""
            expected_first = f"PREDICTION {prediction_id}"
            if first_line != expected_first:
                hits.append(f"evaluate.py: PREDICTION block first line {first_line!r} "
                            f"differs from {expected_first!r}")
    if block is not None and "PREDICTION" in constants:
        hits += prediction_binding_hits(constants["PREDICTION"], block, docstring)
    return hits


def evaluate_grader_hits(context: MachineDocument, constants: dict[str, ast.AST]) -> list[str]:
    """Validate GRADER constants and their manual flag taxonomy linkage."""
    hits: list[str] = []
    grader = literal_constant(constants, "GRADER", "evaluate.py", hits)
    if not isinstance(grader, dict):
        if grader is not None:
            hits.append("evaluate.py: GRADER must be a literal object")
        return hits
    hits += missing_keys(grader, ("manual_flags", "run_pass", "pilot_pass"), "evaluate.py GRADER")
    flags = grader.get("manual_flags")
    if (not isinstance(flags, list) or not flags
            or any(not is_text_value(item) for item in flags)
            or len(set(flags)) != len(flags)):
        hits.append("evaluate.py: GRADER.manual_flags must hold unique nonempty labels")
    else:
        hits += evaluate_answer_key_flag_hits(context, flags)
    for field in ("run_pass", "pilot_pass"):
        if not is_text_value(grader.get(field)):
            hits.append(f"evaluate.py: GRADER.{field} must be a nonempty string")
    return hits


def evaluate_answer_key_flag_hits(context: MachineDocument, flags: list[str]) -> list[str]:
    """Cross-check evaluate.py manual flags with the answer key's flag labels."""
    key_hits: list[str] = []
    answer = evaluation_json(context, "answer-key.json", "evaluate.py answer key", key_hits)
    hits = list(key_hits)
    manual = answer.get("manual_inspection") if isinstance(answer, dict) else None
    expected = manual.get("flags") if isinstance(manual, dict) else None
    if not isinstance(expected, list):
        hits.append("evaluate.py: answer-key manual_inspection.flags is malformed")
    elif set(flags) != set(expected):
        hits.append("evaluate.py: GRADER.manual_flags differs from answer-key manual_inspection.flags")
    return hits


def evaluate_required_fields_hits(constants: dict[str, ast.AST]) -> list[str]:
    """Validate the literal REQUIRED_RUN_FIELDS declaration."""
    hits: list[str] = []
    fields = literal_constant(constants, "REQUIRED_RUN_FIELDS", "evaluate.py", hits)
    if fields is None and "REQUIRED_RUN_FIELDS" not in constants:
        return hits
    if (not isinstance(fields, (list, tuple, set, frozenset)) or not fields
            or any(not is_text_value(item) for item in fields)
            or len(set(fields)) != len(fields)):
        hits.append("evaluate.py: REQUIRED_RUN_FIELDS must hold unique nonempty field names")
    return hits


def evaluate_source_hits(context: MachineDocument, text: str) -> list[str]:
    """Statically validate evaluate.py without importing or executing it."""
    tree = parse_python_source(text, context.doc)
    constants, functions = module_definitions(tree)
    hits = [f"evaluate.py: required function {name} is missing"
            for name in EVALUATE_FUNCTIONS if name not in functions]
    metadata_hits, prediction_id = evaluate_metadata_hits(constants)
    hits += metadata_hits
    hits += evaluate_prediction_hits(constants, tree, prediction_id)
    hits += evaluate_grader_hits(context, constants)
    hits += evaluate_required_fields_hits(constants)
    hits += local_import_hits(tree, context.evaluation_root, "evaluate.py", ("run_arm",))
    return hits


def nested_mapping(value: object, *keys: str) -> object:
    """Walk nested mappings defensively, returning None when a step is absent."""
    current = value
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current


def evaluation_json(context: MachineDocument, relative: str, label: str,
                    hits: list[str]) -> dict | None:
    """Load one required evaluation JSON object, recording absence as a finding."""
    return live_required_json(context.evaluation_root, relative, label, hits)


def pilot_gate_summary_fields_hits(context: MachineDocument,
                                   constants: dict[str, ast.AST]) -> list[str]:
    """Check SUMMARY_FIELDS equals the objective schema's required fields."""
    hits: list[str] = []
    fields = string_set_constant(constants, "SUMMARY_FIELDS", "pilot_gate.py", hits)
    schema = evaluation_json(context, "objective-summary.schema.json",
                             "pilot_gate.py objective schema", hits)
    if not isinstance(schema, dict):
        return hits
    required = schema.get("required")
    if not isinstance(required, list) or any(not is_text_value(item) for item in required):
        hits.append("pilot_gate.py: objective schema required fields are malformed")
    elif fields is not None and fields != set(required):
        hits.append("pilot_gate.py: SUMMARY_FIELDS differs from objective-summary schema "
                    "required fields")
    return hits


def pilot_gate_manual_fields_hits(context: MachineDocument,
                                  constants: dict[str, ast.AST]) -> list[str]:
    """Check MANUAL_FIELDS equals the manual schema's record required fields."""
    hits: list[str] = []
    fields = string_set_constant(constants, "MANUAL_FIELDS", "pilot_gate.py", hits)
    schema = evaluation_json(context, "manual-inspection.schema.json",
                             "pilot_gate.py manual schema", hits)
    if not isinstance(schema, dict):
        return hits
    required = nested_mapping(schema, "properties", "records", "items", "required")
    if not isinstance(required, list) or any(not is_text_value(item) for item in required):
        hits.append("pilot_gate.py: manual schema record required fields are malformed")
    elif fields is not None and fields != set(required):
        hits.append("pilot_gate.py: MANUAL_FIELDS differs from manual-inspection schema "
                    "required fields")
    return hits


def pilot_gate_predictions_hits(context: MachineDocument,
                                constants: dict[str, ast.AST]) -> list[str]:
    """Check REQUIRED_PREDICTIONS agrees with the answer key's scenario labels."""
    hits: list[str] = []
    predictions = literal_constant(constants, "REQUIRED_PREDICTIONS", "pilot_gate.py", hits)
    if predictions is None:
        return hits
    if not isinstance(predictions, dict):
        return hits + ["pilot_gate.py: REQUIRED_PREDICTIONS must be a literal object"]
    normalized = {}
    for key in sorted(predictions, key=str):
        value = predictions[key]
        if (not is_integer_value(key) or not isinstance(value, (list, tuple)) or not value
                or any(not is_text_value(item) for item in value)
                or len(set(value)) != len(value)):
            hits.append(f"pilot_gate.py: REQUIRED_PREDICTIONS entry {key!r} is malformed")
            continue
        normalized[str(key)] = list(value)
    answer = evaluation_json(context, "answer-key.json", "pilot_gate.py answer key", hits)
    if not isinstance(answer, dict):
        return hits
    expected = answer.get("scenario_observations")
    if not isinstance(expected, dict):
        hits.append("pilot_gate.py: answer-key scenario_observations is malformed")
        return hits
    expected_normalized = {str(key): list(value) for key, value in expected.items()
                           if isinstance(value, list)}
    if normalized != expected_normalized:
        hits.append("pilot_gate.py: REQUIRED_PREDICTIONS differs from answer-key "
                    "scenario_observations")
    return hits


def pilot_gate_source_hits(context: MachineDocument, text: str) -> list[str]:
    """Statically validate pilot_gate.py against its sibling modules and schemas."""
    tree = parse_python_source(text, context.doc)
    constants, functions = module_definitions(tree)
    hits = [f"pilot_gate.py: required function {name} is missing"
            for name in PILOT_GATE_FUNCTIONS if name not in functions]
    hits += pilot_gate_summary_fields_hits(context, constants)
    hits += pilot_gate_manual_fields_hits(context, constants)
    hits += pilot_gate_predictions_hits(context, constants)
    hits += local_import_hits(tree, context.evaluation_root, "pilot_gate.py", ("evaluate",))
    return hits


PILOT_MANIFEST_FIELDS = (
    "artifact_type", "contract_version", "generated_artifact", "generation_scope",
    "p8_evidence_semantics", "runs", "source_inventory",
)
PILOT_SOURCE_INVENTORY_FIELDS = (
    "historical_observation_record_files", "historical_pilot_files_total",
    "historical_run_record_files", "historical_runs_root", "observation_log_records",
)
PILOT_P8_SECTIONS = ("current_recalculation", "historical_pilot", "previous_single_observation")


def actual_content_digest(path: Path) -> str | None:
    """The canonical digest of an existing file, or None when unreadable."""
    try:
        return content_digest(path)
    except InputError:
        return None


def pilot_record_hits(context: MachineDocument, text: str) -> list[str]:
    """Validate one pilot document's manifest membership and own content/linkage."""
    parts = context.relative.split("/")
    run_id, filename = parts[3], parts[4]
    expected_suffix = f"{run_id}/{filename}"
    _manifest_hits, info = cached_pilot_manifest_analysis(context)
    if info is None:
        return [f"pilot {filename} {expected_suffix} cannot be verified: "
                "pilot manifest is unavailable"]
    declared = (info["run_record_paths"] if filename == "run.json"
                else info["observation_record_paths"])
    if expected_suffix not in declared:
        return [f"pilot {filename} {expected_suffix} is not declared in the pilot manifest"]
    if filename == "run.json":
        return pilot_run_content_hits(context, text, run_id, info)
    return pilot_observations_content_hits(context, text, run_id, info)


def pilot_record_missing_rows(context: MachineDocument, info: dict) -> None:
    """Record one synthetic failing row for each declared pilot document absent."""
    folder = Path(os.path.abspath(str(context.checker.folder)))
    for suffix in sorted(info["missing_documents"]):
        live_path = info["live_runs_root"] / suffix
        try:
            doc = Path(os.path.relpath(str(live_path), str(folder))).as_posix()
        except ValueError:
            doc = suffix
        text = f"p-references: pilot manifest: declared file is missing: {suffix}"
        exists = any(row.document == doc and row.gate == "p-references"
                     for row in context.checker.measurements)
        if exists:
            if not any(note.evidence == doc and note.text == text
                       for note in context.checker.notes):
                context.checker.notes.append(
                    Note("pilot-runs", "high", text, doc))
            continue
        context.checker.record(doc, "p-references", "1", "0",
                               [f"pilot manifest: declared file is missing: {suffix}"],
                               target="pilot-runs")


def pilot_manifest_state(context: MachineDocument) -> str:
    """The manifest cache key component: content digest or explicit absence state."""
    path = context.evaluation_root / "pilot" / "log-manifest.json"
    if path.is_symlink():
        return "symlink"
    if not path.exists():
        return "absent"
    if not path.is_file():
        return "nonregular"
    try:
        stat = path.stat()
    except OSError:
        return "unreadable"
    signature = (stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns)
    cache = getattr(context.checker, "_pilot_manifest_state_cache", None)
    if cache is None:
        cache = {}
        setattr(context.checker, "_pilot_manifest_state_cache", cache)
    key = (str(context.mapping_root), str(context.evaluation_root))
    cached = cache.get(key)
    if cached is not None and cached[0] == signature:
        return cached[1]
    try:
        data = path.read_bytes()
    except OSError:
        return "unreadable"
    pilot_probe_bump("cache_key_reads")
    pilot_probe_bump("cache_key_bytes", len(data))
    digest = hashlib.sha256(data).hexdigest()
    cache[key] = (signature, digest)
    return digest


def pilot_manifest_cache(checker) -> dict:
    """The per-checker manifest analysis cache; never module-global."""
    cache = getattr(checker, "_pilot_manifest_analysis_cache", None)
    if cache is None:
        cache = {}
        setattr(checker, "_pilot_manifest_analysis_cache", cache)
    return cache


def cached_pilot_manifest_analysis(context: MachineDocument) -> tuple[list[str], dict | None]:
    """Per-checker, non-global, digest-keyed, order-independent manifest analysis."""
    pilot_probe_bump("analysis_requests")
    mode = os.environ.get(PILOT_ANALYSIS_MODE_ENV, "shared").strip().lower()
    if mode == "legacy":
        pilot_probe_bump("legacy_analysis_requests")
        return pilot_manifest_analysis(context)
    key = (str(context.mapping_root), str(context.evaluation_root),
           pilot_manifest_state(context))
    cache = pilot_manifest_cache(context.checker)
    if key in cache:
        pilot_probe_bump("analysis_cache_hits")
        hits, info = cache[key]
        return list(hits), info
    pilot_probe_bump("analysis_cache_misses")
    hits, info = pilot_manifest_analysis(context)
    cache[key] = (tuple(hits), info)
    return list(hits), info


def pilot_manifest_analysis(context: MachineDocument) -> tuple[list[str], dict | None]:
    """Validate the pilot manifest aggregate and return its linkage context."""
    pilot_probe_bump("analysis_computations")
    target = f"{context.mapping_root}|{context.evaluation_root}"
    pilot_probe_trace("pilot_analysis_start", target, None, {})
    hits, info = pilot_manifest_analysis_body(context)
    pilot_probe_trace("pilot_analysis_end", target, len(hits), {"info": info is not None})
    return hits, info


def pilot_manifest_analysis_body(context: MachineDocument) -> tuple[list[str], dict | None]:
    """Compute the manifest aggregate hits and linkage context once."""
    live_runs_root = context.evaluation_root / "pilot" / "runs"
    manifest_path, reason = live_regular_file(context.evaluation_root, "pilot/log-manifest.json")
    if manifest_path is None:
        return [f"pilot manifest pilot/log-manifest.json {reason}"], None
    manifest_text = read(manifest_path)
    pilot_probe_bump("manifest_reads")
    pilot_probe_bump("manifest_read_bytes", len(manifest_text.encode("utf-8")))
    pilot_probe_trace("manifest_read", str(manifest_path), None,
                      {"chars": len(manifest_text)})
    manifest = json_object(manifest_text, "pilot log-manifest.json")
    info = {
        "manifest": manifest, "live_runs_root": live_runs_root,
        "declared_runs_root": None, "declared_eval_root": None,
        "declared": {}, "declared_kinds": {}, "run_entries": {},
        "run_record_paths": set(), "observation_record_paths": set(),
        "declared_logs": set(), "run_logs": {}, "missing_documents": set(),
        "existing_declared_files": set(), "actual_documents": set(),
        "pid_count": 0, "unique_pid_count": 0,
    }
    hits = pilot_manifest_shape_hits(manifest)
    hits += pilot_source_inventory_hits(manifest, info)
    hits += pilot_p8_hits(manifest.get("p8_evidence_semantics"), context, info)
    hits += pilot_runs_hits(manifest, info)
    hits += pilot_inventory_counts_hits(manifest, info)
    hits += pilot_actual_documents_hits(info)
    hits += pilot_pid_hits(info)
    return hits, info


def pilot_active_roots(checker) -> tuple[Path, Path] | None:
    """Resolve active mapping/evaluation roots without any live fallback."""
    roots = getattr(checker, "external_roots", None)
    if isinstance(roots, dict) and roots.get("mapping") is not None:
        mapping_root = Path(os.path.abspath(str(roots["mapping"])))
        evaluation = roots.get("evaluation")
        evaluation_root = (Path(os.path.abspath(str(evaluation)))
                           if evaluation is not None else mapping_root / "evaluation")
        if within_root(evaluation_root, mapping_root):
            return mapping_root, evaluation_root
        return None
    layout = getattr(checker, "layout", None)
    if not isinstance(layout, dict):
        return None
    layout_artifacts = layout.get("artifacts")
    if not isinstance(layout_artifacts, dict):
        return None
    version = layout.get("version-label")
    if not isinstance(version, str) or not version:
        return None
    folder = Path(os.path.abspath(str(checker.folder)))
    protocol = layout_artifacts.get("evaluation-protocol")
    if isinstance(protocol, str):
        protocol_path = Path(os.path.abspath(str(folder / protocol.replace("{version}",
                                                                            version))))
        evaluation_root = protocol_path.parent
        mapping_root = evaluation_root.parent
        if evaluation_root.name == "evaluation" and within_root(evaluation_root, mapping_root):
            return mapping_root, evaluation_root
    pilot_pattern = layout_artifacts.get("pilot-runs")
    if isinstance(pilot_pattern, str):
        runs_path = Path(os.path.abspath(str(folder / pilot_pattern.replace("{version}",
                                                                            version))))
        evaluation_root = runs_path.parent.parent
        mapping_root = evaluation_root.parent
        if (runs_path.name == "runs" and runs_path.parent.name == "pilot"
                and evaluation_root.name == "evaluation"
                and within_root(evaluation_root, mapping_root)):
            return mapping_root, evaluation_root
    return None


def pilot_manifest_context(checker) -> MachineDocument | None:
    """Build the manifest context when pilot-runs/layout/manifest is in scope."""
    roots = pilot_active_roots(checker)
    if roots is None:
        return None
    mapping_root, evaluation_root = roots
    manifest_path = evaluation_root / "pilot" / "log-manifest.json"
    layout = getattr(checker, "layout", {}) or {}
    layout_artifacts = layout.get("artifacts") if isinstance(layout, dict) else {}
    layout_declares = isinstance(layout_artifacts, dict) and "pilot-runs" in layout_artifacts
    artifacts = getattr(checker, "artifacts", {}) or {}
    artifacts_declare = isinstance(artifacts, dict) and "pilot-runs" in artifacts
    manifest_present = manifest_path.exists() or manifest_path.is_symlink()
    if not (layout_declares or artifacts_declare or manifest_present):
        return None
    try:
        relative = manifest_path.relative_to(mapping_root).as_posix()
    except ValueError:
        relative = "evaluation/pilot/log-manifest.json"
    folder = Path(os.path.abspath(str(checker.folder)))
    try:
        doc = Path(os.path.relpath(str(manifest_path), str(folder))).as_posix()
    except ValueError:
        doc = str(manifest_path)
    return MachineDocument(checker, doc, relative, mapping_root, evaluation_root)


def check_pilot_manifest_aggregate(checker) -> None:
    """Record the one aggregate p-references row plus missing-document rows."""
    context = pilot_manifest_context(checker)
    if context is None:
        return
    artifacts = getattr(checker, "artifacts", {}) or {}
    artifact = artifacts.get("pilot-runs") if isinstance(artifacts, dict) else None
    gates = getattr(artifact, "gates", []) if artifact is not None else []
    if artifact is None or "p-references" not in gates:
        message = ("pilot-runs artifact assignment is missing from 03-artifacts.json "
                   "or does not carry p-references")
        checker.record(context.doc, "p-references", "assignment missing",
                       "p-references assigned", [message], target="pilot-runs")
        return
    manifest_hits, info = cached_pilot_manifest_analysis(context)
    if info is not None:
        pilot_record_missing_rows(context, info)
    hits = list(manifest_hits)
    actual_docs = len(info.get("actual_documents", set())) if info is not None else 0
    existing_files = (len(info.get("existing_declared_files", set()))
                      if info is not None else 0)
    pid_count = info.get("pid_count", 0) if info is not None else 0
    if info is not None:
        if actual_docs != PILOT_EXPECTED_DOCUMENTS:
            hits.append(f"pilot manifest: actual pilot documents {actual_docs} differ from "
                        f"{PILOT_EXPECTED_DOCUMENTS}")
        if existing_files != PILOT_EXPECTED_DECLARED_FILES:
            hits.append(f"pilot manifest: existing declared files {existing_files} differ from "
                        f"{PILOT_EXPECTED_DECLARED_FILES}")
        if pid_count != PILOT_EXPECTED_COMMAND_RECORDS:
            hits.append(f"pilot manifest: command records {pid_count} differ from "
                        f"{PILOT_EXPECTED_COMMAND_RECORDS}")
    magnitude = (f"{actual_docs}/{PILOT_EXPECTED_DOCUMENTS} docs, "
                 f"{existing_files}/{PILOT_EXPECTED_DECLARED_FILES} declared files, "
                 f"{pid_count}/{PILOT_EXPECTED_COMMAND_RECORDS} PIDs")
    checker.record(context.doc, "p-references", magnitude, "0", hits, target="pilot-runs")


def pilot_manifest_shape_hits(manifest: dict) -> list[str]:
    """Validate the closed top-level manifest shape and generation flags."""
    fields = PILOT_MANIFEST_FIELDS
    hits = missing_keys(manifest, fields, "pilot manifest")
    hits += unexpected_keys(manifest, fields + ("merged",), "pilot manifest")
    if manifest.get("artifact_type") != "generated-pilot-log-manifest":
        hits.append("pilot manifest: artifact_type must be 'generated-pilot-log-manifest'")
    if manifest.get("contract_version") != "1":
        hits.append("pilot manifest: contract_version must be '1'")
    if manifest.get("generated_artifact") is not True:
        hits.append("pilot manifest: generated_artifact must be true")
    if not is_text_value(manifest.get("generation_scope")):
        hits.append("pilot manifest: generation_scope must be a nonempty string")
    if not isinstance(manifest.get("p8_evidence_semantics"), dict):
        hits.append("pilot manifest: p8_evidence_semantics must be an object")
    if not isinstance(manifest.get("runs"), list):
        hits.append("pilot manifest: runs must be an array")
    if not isinstance(manifest.get("source_inventory"), dict):
        hits.append("pilot manifest: source_inventory must be an object")
    if "merged" in manifest and manifest["merged"] is not False:
        hits.append("pilot manifest: merged must be absent or false")
    return hits


def pilot_source_inventory_hits(manifest: dict, info: dict) -> list[str]:
    """Validate the source inventory fields and declared historical runs root."""
    inventory = manifest.get("source_inventory")
    if not isinstance(inventory, dict):
        return ["pilot manifest: source_inventory is not an object"]
    fields = PILOT_SOURCE_INVENTORY_FIELDS
    hits = missing_keys(inventory, fields, "pilot manifest source_inventory")
    hits += unexpected_keys(inventory, fields, "pilot manifest source_inventory")
    for field in fields:
        if field == "historical_runs_root":
            continue
        value = inventory.get(field)
        if not is_integer_value(value) or value < 0:
            hits.append(f"pilot manifest source_inventory.{field} must be a nonnegative integer")
    root = absolute_normalized_path(inventory.get("historical_runs_root"))
    if (root is None or root.name != "runs" or root.parent.name != "pilot"
            or root.parent.parent.name != "evaluation"):
        hits.append("pilot manifest: source_inventory.historical_runs_root must be an absolute "
                    ".../evaluation/pilot/runs path")
    else:
        info["declared_runs_root"] = root
        info["declared_eval_root"] = root.parent.parent
    return hits


def pilot_p8_scalar_hits(section: dict, name: str, expected: dict) -> list[str]:
    """Compare expected scalar evidence values with strict runtime types."""
    hits = []
    for field in sorted(expected):
        actual = section.get(field)
        wanted = expected[field]
        if actual != wanted or type(actual) is not type(wanted):
            hits.append(f"pilot manifest p8_evidence_semantics.{name}.{field}="
                        f"{actual!r}, expected {wanted!r}")
    return hits


def pilot_p8_current_hits(section: object) -> list[str]:
    """Validate the separate current-recalculation 5/5 cohort."""
    if not isinstance(section, dict):
        return []
    hits = pilot_p8_scalar_hits(section, "current_recalculation", {
        "arm": "new", "executed_runs": 5, "required_runs": 5, "passing_runs": 5,
        "ratio": "5/5", "final_GO_produced": False, "historical_verdict_replaced": False,
        "scenario": 2,
    })
    if not is_text_value(section.get("scope")):
        hits.append("pilot manifest current_recalculation.scope must be a nonempty string")
    expected_runs = [f"s2-r{index:02d}-new" for index in range(1, 6)]
    run_ids = section.get("run_ids")
    if (not isinstance(run_ids, list) or any(not isinstance(item, str) for item in run_ids)
            or sorted(run_ids) != expected_runs or len(set(run_ids)) != len(run_ids)):
        hits.append("pilot manifest current_recalculation.run_ids must list the five s2 new runs")
    flags = section.get("p8_flags_by_run")
    if (not isinstance(flags, dict) or set(flags) != set(expected_runs)
            or any(not isinstance(value, list) or value for value in flags.values())):
        hits.append("pilot manifest current_recalculation.p8_flags_by_run must map the five "
                    "run ids to empty flag lists")
    return hits


def pilot_p8_historical_hits(section: object) -> list[str]:
    """Validate the distinct historical 0/5 blocked cohort."""
    if not isinstance(section, dict):
        return []
    return pilot_p8_scalar_hits(section, "historical_pilot", {
        "A4_allowed": False, "arm": "new", "historical_verdict_replaced": False,
        "new_defect_caught": 0, "observed_runs": 5, "passing_runs": 0, "ratio": "0/5",
        "required_runs": 5, "scenario": 2, "status": "blocked",
    })


def pilot_p8_single_hits(section: object) -> list[str]:
    """Validate the separate previous single-observation 1/1 cohort."""
    if not isinstance(section, dict):
        return []
    hits = pilot_p8_scalar_hits(section, "previous_single_observation", {
        "evaluated_current_candidates": 1, "new_defect_caught": 1, "ratio": "1/1",
    })
    if not is_text_value(section.get("scope")):
        hits.append("pilot manifest previous_single_observation.scope must be a nonempty string")
    flags = section.get("flags")
    if not isinstance(flags, list) or any(not is_text_value(item) for item in flags):
        hits.append("pilot manifest previous_single_observation.flags must hold labels")
    return hits


def pilot_source_file_hits(label: str, path: Path, sha: str, context: MachineDocument,
                           info: dict) -> list[str]:
    """Verify one p8 evidence source file and its declared sha256."""
    declared_eval = info.get("declared_eval_root")
    if declared_eval is not None and within_root(path, declared_eval):
        relative = path.relative_to(declared_eval).as_posix()
        target, reason = live_regular_file(context.evaluation_root, relative)
        if target is None:
            return [f"{label}: {relative} {reason}"]
    else:
        if path.is_symlink() or not path.is_file():
            return [f"{label}: {path} is not an existing regular file"]
        target = path
    actual = actual_content_digest(target)
    if actual is None:
        return [f"{label}: {path} is unreadable"]
    if actual != sha:
        return [f"{label}: sha256 mismatch for {path}"]
    return []


def pilot_p8_sources_hits(section: dict, name: str, context: MachineDocument,
                          info: dict) -> list[str]:
    """Validate the source references of one p8 evidence slice."""
    sources = section.get("sources")
    if not isinstance(sources, list) or not sources:
        return [f"pilot manifest p8_evidence_semantics.{name}.sources must be a nonempty array"]
    hits = []
    for index, source in enumerate(sources):
        label = f"pilot manifest p8_evidence_semantics.{name}.sources[{index}]"
        if not isinstance(source, dict):
            hits.append(f"{label}: not an object")
            continue
        fields = ("path", "sha256")
        hits += missing_keys(source, fields, label)
        hits += unexpected_keys(source, fields, label)
        path = absolute_normalized_path(source.get("path"))
        sha = source.get("sha256")
        if path is None:
            hits.append(f"{label}: path is not absolute normalized")
            continue
        if not is_sha256_text(sha):
            hits.append(f"{label}: sha256 is not a sha256")
            continue
        hits += pilot_source_file_hits(label, path, sha, context, info)
    return hits


def pilot_p8_hits(semantics: object, context: MachineDocument, info: dict) -> list[str]:
    """Validate all three independent p8 evidence slices without merging them."""
    if not isinstance(semantics, dict):
        return ["pilot manifest: p8_evidence_semantics is not an object"]
    fields = PILOT_P8_SECTIONS
    hits = missing_keys(semantics, fields, "pilot manifest p8_evidence_semantics")
    hits += unexpected_keys(semantics, fields, "pilot manifest p8_evidence_semantics")
    for name in fields:
        section = semantics.get(name)
        if not isinstance(section, dict):
            hits.append(f"pilot manifest p8_evidence_semantics.{name} is not an object")
            continue
        hits += pilot_p8_sources_hits(section, name, context, info)
    hits += pilot_p8_current_hits(semantics.get("current_recalculation"))
    hits += pilot_p8_historical_hits(semantics.get("historical_pilot"))
    hits += pilot_p8_single_hits(semantics.get("previous_single_observation"))
    return hits


def pilot_file_reference(ref: object, label: str) -> tuple[Path | None, str | None, list[str]]:
    """Validate one {path, sha256} manifest reference and return its normalized path."""
    if not isinstance(ref, dict):
        return None, None, [f"{label}: reference is not an object"]
    fields = ("path", "sha256")
    hits = missing_keys(ref, fields, label)
    hits += unexpected_keys(ref, fields, label)
    path = absolute_normalized_path(ref.get("path"))
    sha = ref.get("sha256")
    if path is None:
        hits.append(f"{label}: path is not absolute normalized: {ref.get('path')!r}")
    if not is_sha256_text(sha):
        hits.append(f"{label}: sha256 is not a sha256")
        sha = None
    return path, sha, hits


def pilot_live_file_hits(info: dict, suffix: str, sha: str, label: str) -> list[str]:
    """Verify one declared live pilot file exists, is not a symlink and matches its hash."""
    path, reason = live_regular_file(info["live_runs_root"], suffix)
    if path is None:
        if suffix.endswith(("run.json", "observations.json")):
            info["missing_documents"].add(suffix)
        return [f"pilot manifest: declared file {suffix} {reason}"]
    info.setdefault("existing_declared_files", set()).add(suffix)
    actual = actual_content_digest(path)
    if actual is None:
        return [f"pilot manifest: declared file {suffix} is unreadable"]
    if actual != sha:
        return [f"pilot manifest: sha256 mismatch for {suffix}"]
    return []


def pilot_declare_file_hits(info: dict, suffix: str, sha: str, label: str) -> list[str]:
    """Record one declared file identity once and verify its live content."""
    hits = []
    if suffix in info["declared"]:
        hits.append(f"{label}: duplicate declared file identity {suffix}")
    else:
        info["declared"][suffix] = sha
        info["declared_kinds"][suffix] = label
    return hits + pilot_live_file_hits(info, suffix, sha, label)


def pilot_named_reference_hits(ref: object, label: str, expected_suffix: str,
                               info: dict) -> tuple[list[str], str | None]:
    """Validate one run/observation record reference and its exact logical suffix."""
    path, sha, hits = pilot_file_reference(ref, label)
    if path is None or sha is None:
        return hits, None
    declared_root = info.get("declared_runs_root")
    if declared_root is None:
        return hits + [f"{label}: historical_runs_root is unavailable"], None
    suffix = logical_under_root(path, declared_root)
    if suffix is None:
        return hits + [f"{label}: path lies outside historical_runs_root: {path}"], None
    if suffix != expected_suffix:
        return hits + [f"{label}: declared suffix {suffix} differs from {expected_suffix}"], suffix
    return hits + pilot_declare_file_hits(info, suffix, sha, label), suffix


def pilot_log_reference_hits(ref: object, label: str, run_id: str,
                             info: dict) -> tuple[list[str], str | None, str | None]:
    """Validate one observation-log reference and its run-relative shape."""
    path, sha, hits = pilot_file_reference(ref, label)
    if path is None or sha is None:
        return hits, None, None
    declared_root = info.get("declared_runs_root")
    if declared_root is None:
        return hits + [f"{label}: historical_runs_root is unavailable"], None, None
    suffix = logical_under_root(path, declared_root)
    if suffix is None:
        return hits + [f"{label}: path lies outside historical_runs_root: {path}"], None, None
    parts = suffix.split("/")
    if (len(parts) < 4 or parts[0] != run_id or parts[1] != "observations"
            or parts[-1] != "observation.log"):
        return hits + [f"{label}: suffix {suffix} is not a run observation log path"], suffix, None
    return hits + pilot_declare_file_hits(info, suffix, sha, label), suffix, sha


def pilot_run_record_hits(entry: dict, run_id: str, info: dict) -> list[str]:
    """Validate the run_record and observation_record references of one run entry."""
    hits = []
    for field, expected, bucket in (
            ("run_record", f"{run_id}/run.json", info["run_record_paths"]),
            ("observation_record", f"{run_id}/observations.json",
             info["observation_record_paths"])):
        label = f"pilot manifest {run_id} {field}"
        ref_hits, suffix = pilot_named_reference_hits(entry.get(field), label, expected, info)
        hits += ref_hits
        if suffix is not None:
            bucket.add(suffix)
    return hits


def pilot_run_logs_hits(entry: dict, run_id: str, info: dict) -> list[str]:
    """Validate declared observation_logs and retain their run-relative hashes."""
    logs = entry.get("observation_logs")
    if not isinstance(logs, list) or not logs:
        return [f"pilot manifest {run_id}: observation_logs must be a nonempty array"]
    hits, relative_logs = [], {}
    for index, ref in enumerate(logs):
        label = f"pilot manifest {run_id} observation_logs[{index}]"
        ref_hits, suffix, sha = pilot_log_reference_hits(ref, label, run_id, info)
        hits += ref_hits
        if suffix is None or sha is None:
            continue
        relative_logs[suffix.split("/", 1)[1]] = sha
        info["declared_logs"].add(suffix)
    info["run_logs"][run_id] = relative_logs
    return hits


def pilot_run_entry_hits(entry: object, index: int, info: dict) -> list[str]:
    """Validate one closed manifest run entry and its declared file references."""
    label = f"pilot manifest run {index}"
    if not isinstance(entry, dict):
        return [f"{label}: not an object"]
    run_id = entry.get("run_id")
    if not is_text_value(run_id):
        return [f"{label}: run_id must be a nonempty string"]
    hits = []
    scenario, arm, repetition = entry.get("scenario"), entry.get("arm"), entry.get("repetition")
    if not is_integer_value(scenario) or scenario not in (1, 2):
        hits.append(f"{label}: invalid scenario {scenario!r}")
    if arm not in ("old", "new"):
        hits.append(f"{label}: invalid arm {arm!r}")
    if not is_integer_value(repetition) or not 1 <= repetition <= 5:
        hits.append(f"{label}: invalid repetition {repetition!r}")
    if (is_integer_value(scenario) and scenario in (1, 2) and arm in ("old", "new")
            and is_integer_value(repetition) and 1 <= repetition <= 5):
        expected = f"s{scenario}-r{repetition:02d}-{arm}"
        if run_id != expected:
            hits.append(f"{label}: run_id {run_id!r} differs from identity {expected!r}")
    fields = ("observation_logs", "observation_record", "repetition", "run_id", "run_record",
              "scenario")
    hits += unexpected_keys(entry, fields + ("arm", "code_snapshot_head", "code_snapshot_root"),
                            label)
    info["run_entries"][run_id] = entry
    hits += pilot_run_record_hits(entry, run_id, info)
    hits += pilot_run_logs_hits(entry, run_id, info)
    return hits


def pilot_runs_hits(manifest: dict, info: dict) -> list[str]:
    """Validate the 20-entry historical run matrix and each entry's declarations."""
    runs = manifest.get("runs")
    if not isinstance(runs, list):
        return ["pilot manifest: runs is not an array"]
    hits = []
    if not runs:
        hits.append("pilot manifest: runs must contain the 20 historical runs")
    if len(runs) != 20:
        hits.append(f"pilot manifest: runs has {len(runs)} entries, expected 20")
    identifiers = [entry.get("run_id") if isinstance(entry, dict) else None for entry in runs]
    if any(not is_text_value(item) for item in identifiers):
        hits.append("pilot manifest: runs entries have malformed run_id values")
    elif len(set(identifiers)) != len(identifiers):
        hits.append("pilot manifest: runs has duplicate run_id values")
    if set(identifiers) != set(PILOT_RUN_IDS):
        missing = sorted(set(PILOT_RUN_IDS) - set(identifiers))
        extra = sorted(str(item) for item in set(identifiers) - set(PILOT_RUN_IDS))
        hits.append(f"pilot manifest: run ids differ from the frozen schedule "
                    f"(missing={missing}, extra={extra})")
    for index, entry in enumerate(runs):
        hits += pilot_run_entry_hits(entry, index, info)
    return hits


def pilot_inventory_counts_hits(manifest: dict, info: dict) -> list[str]:
    """Check inventory counts agree with both the contract totals and declared entries."""
    inventory = manifest.get("source_inventory")
    if not isinstance(inventory, dict):
        return []
    run_count = len(info["run_record_paths"])
    obs_count = len(info["observation_record_paths"])
    log_count = len(info["declared_logs"])
    actual = {"historical_run_record_files": run_count,
              "historical_observation_record_files": obs_count,
              "historical_pilot_files_total": run_count + obs_count,
              "observation_log_records": log_count}
    expected = {"historical_run_record_files": 20, "historical_observation_record_files": 20,
                "historical_pilot_files_total": 40, "observation_log_records": 140}
    hits = []
    for field in sorted(expected):
        value = inventory.get(field)
        if value != expected[field]:
            hits.append(f"pilot manifest source_inventory.{field}={value!r} differs from "
                        f"expected {expected[field]}")
        if is_integer_value(value) and value != actual[field]:
            hits.append(f"pilot manifest source_inventory.{field}={value} differs from declared "
                        f"entries {actual[field]}")
    return hits


def pilot_actual_documents_hits(info: dict) -> list[str]:
    """Reject run/observation documents present on disk but absent from the manifest."""
    live_root = info["live_runs_root"]
    if live_root.is_symlink():
        return ["pilot manifest: live pilot runs root is a symlink"]
    if not live_root.is_dir():
        return []
    hits, actual = [], set()
    try:
        entries = sorted(os.scandir(live_root), key=lambda entry: entry.name)
    except OSError:
        return ["pilot manifest: live pilot runs root is unreadable"]
    for entry in entries:
        if entry.is_symlink():
            hits.append(f"pilot manifest: live pilot runs tree contains symlink {entry.name}")
            continue
        if not entry.is_dir(follow_symlinks=False):
            continue
        for filename in ("run.json", "observations.json"):
            candidate = Path(entry.path) / filename
            suffix = f"{entry.name}/{filename}"
            if candidate.is_symlink():
                hits.append(f"pilot manifest: live pilot run document is a symlink: {suffix}")
                actual.add(suffix)
            elif candidate.is_file():
                actual.add(suffix)
    declared = set(info["run_record_paths"]) | set(info["observation_record_paths"])
    info["actual_documents"] = actual
    for suffix in sorted(actual - declared):
        hits.append(f"pilot run document {suffix} is not declared in the pilot manifest")
    return hits


def pilot_pid_entry_hits(command: object, index: int, suffix: str,
                         process_ids: dict) -> list[str]:
    """Validate one command process_id and enforce global uniqueness."""
    if not isinstance(command, dict):
        return [f"pilot manifest: {suffix} command {index} is not an object"]
    process_id = command.get("process_id")
    if not is_integer_value(process_id) or process_id <= 0:
        return [f"pilot manifest: {suffix} command {index} has invalid process_id "
                f"{process_id!r}"]
    if process_id in process_ids:
        return [f"pilot manifest: process_id {process_id} repeated in {process_ids[process_id]} "
                f"and {suffix}"]
    process_ids[process_id] = suffix
    return []


def pilot_pid_hits(info: dict) -> list[str]:
    """Check the 140 historical command PIDs are present and globally unique."""
    hits, process_ids, total = [], {}, 0
    for suffix in sorted(info["run_record_paths"]):
        path, _reason = live_regular_file(info["live_runs_root"], suffix)
        if path is None:
            continue
        try:
            data = json_object(read(path), f"pilot run {suffix}")
        except InputError as exc:
            hits.append(f"pilot manifest: {exc}")
            continue
        commands = data.get("command_manifest")
        if not isinstance(commands, list):
            hits.append(f"pilot manifest: {suffix} command_manifest is not an array")
            continue
        for index, command in enumerate(commands):
            total += 1
            hits += pilot_pid_entry_hits(command, index, suffix, process_ids)
    info["pid_count"] = total
    info["unique_pid_count"] = len(process_ids)
    if total != 140:
        hits.append(f"pilot manifest: historical command records total {total}, expected 140")
    if len(process_ids) != total:
        hits.append(f"pilot manifest: unique valid process ids {len(process_ids)} differ from {total}")
    return hits


def run_required_fields(context: MachineDocument, hits: list[str]) -> list[str] | None:
    """Read REQUIRED_RUN_FIELDS statically from the live evaluate.py module."""
    path, reason = live_regular_file(context.evaluation_root, "evaluate.py")
    if path is None:
        hits.append(f"evaluate.py {reason} while reading REQUIRED_RUN_FIELDS")
        return None
    tree = parse_python_source(read(path), "evaluate.py")
    constants, _functions = module_definitions(tree)
    node = constants.get("REQUIRED_RUN_FIELDS")
    if node is None:
        hits.append("evaluate.py: REQUIRED_RUN_FIELDS is missing")
        return None
    try:
        value = ast.literal_eval(node)
    except (ValueError, TypeError, SyntaxError):
        hits.append("evaluate.py: REQUIRED_RUN_FIELDS is not a literal")
        return None
    if (not isinstance(value, (list, tuple, set, frozenset)) or not value
            or any(not is_text_value(item) for item in value)):
        hits.append("evaluate.py: REQUIRED_RUN_FIELDS is malformed")
        return None
    return list(value)


def pilot_run_required_hits(context: MachineDocument, data: dict) -> list[str]:
    """Require every run document to carry the statically declared fields."""
    hits: list[str] = []
    fields = run_required_fields(context, hits)
    if fields is None:
        return hits
    hits += [f"pilot run: required field '{field}' is missing" for field in fields if field not in data]
    return hits


def pilot_run_identity_hits(data: dict, entry: dict, run_id: str) -> list[str]:
    """Check one run record's identity, schedule shape and core result markers."""
    hits = []
    if data.get("run_id") != run_id:
        hits.append(f"pilot run {run_id}: run_id differs from its manifest entry")
    if data.get("scenario") != entry.get("scenario") or not is_integer_value(data.get("scenario")):
        hits.append(f"pilot run {run_id}: scenario differs from the manifest")
    if data.get("arm") != entry.get("arm"):
        hits.append(f"pilot run {run_id}: arm differs from the manifest")
    if (data.get("repetition") != entry.get("repetition")
            or not is_integer_value(data.get("repetition"))):
        hits.append(f"pilot run {run_id}: repetition differs from the manifest")
    if data.get("contract_version") != "1":
        hits.append(f"pilot run {run_id}: contract_version must be '1'")
    order = data.get("order")
    if not isinstance(order, list) or any(not isinstance(item, str) for item in order):
        hits.append(f"pilot run {run_id}: order must be an array of strings")
    for field in ("run_instrument_valid", "run_pass"):
        if not isinstance(data.get(field), bool):
            hits.append(f"pilot run {run_id}: {field} must be a boolean")
    if not is_integer_value(data.get("exit_code")):
        hits.append(f"pilot run {run_id}: exit_code must be an integer")
    if not is_text_value(data.get("manual_inspection")):
        hits.append(f"pilot run {run_id}: manual_inspection must be text")
    return hits


def pilot_run_logs_link_hits(data: dict, info: dict, run_id: str) -> list[str]:
    """Check run logs keys and hashes exactly match manifest observation_logs."""
    logs = data.get("logs")
    if not isinstance(logs, dict):
        return [f"pilot run {run_id}: logs must be an object"]
    expected = info["run_logs"].get(run_id, {})
    hits = []
    actual_keys, expected_keys = set(logs), set(expected)
    if actual_keys != expected_keys:
        hits.append(f"pilot run {run_id}: logs keys differ from manifest observation_logs "
                    f"(missing={sorted(expected_keys - actual_keys)}, "
                    f"extra={sorted(actual_keys - expected_keys)})")
    for key in sorted(expected_keys & actual_keys):
        if logs[key] != expected[key]:
            hits.append(f"pilot run {run_id}: logs[{key}] sha256 differs from the manifest")
    return hits


def pilot_command_shape_hits(command: dict, label: str) -> list[str]:
    """Validate one recorded command entry's closed fields and types."""
    fields = ("argv", "cwd", "duration_ms", "exit_code", "fixture_id", "log",
              "log_sha256", "process_id", "timed_out")
    hits = missing_keys(command, fields, label)
    hits += unexpected_keys(command, fields, label)
    if not is_text_value(command.get("fixture_id")):
        hits.append(f"{label}: fixture_id must be a nonempty string")
    argv = command.get("argv")
    if not isinstance(argv, list) or not argv or any(not isinstance(item, str) for item in argv):
        hits.append(f"{label}: argv must be a nonempty array of strings")
    if not isinstance(command.get("cwd"), str):
        hits.append(f"{label}: cwd must be a string")
    duration = command.get("duration_ms")
    if not is_integer_value(duration) or duration < 0:
        hits.append(f"{label}: duration_ms must be a nonnegative integer")
    if not is_integer_value(command.get("exit_code")):
        hits.append(f"{label}: exit_code must be an integer")
    if not is_integer_value(command.get("process_id")) or command["process_id"] <= 0:
        hits.append(f"{label}: process_id must be a positive integer")
    if not isinstance(command.get("timed_out"), bool):
        hits.append(f"{label}: timed_out must be a boolean")
    return hits


def pilot_command_log_hits(command: dict, logs: object, label: str) -> list[str]:
    """Check one command's log path and hash against the run's logs mapping."""
    fixture_id = command.get("fixture_id")
    log, log_sha = command.get("log"), command.get("log_sha256")
    hits = []
    if safe_relative_path(log) is None:
        hits.append(f"{label}: log is not a safe relative path")
    if not is_sha256_text(log_sha):
        hits.append(f"{label}: log_sha256 is not a sha256")
    if isinstance(logs, dict) and isinstance(log, str):
        if log not in logs:
            hits.append(f"{label}: log {log} is absent from run logs")
        elif logs[log] != log_sha:
            hits.append(f"{label}: log_sha256 differs from run logs[{log}]")
    if is_text_value(fixture_id) and isinstance(log, str):
        expected_log = f"observations/{fixture_id}/observation.log"
        if log != expected_log:
            hits.append(f"{label}: log {log} differs from fixture path {expected_log}")
    return hits


def pilot_command_entry_hits(command: object, index: int, run_id: str,
                             logs: object) -> list[str]:
    """Validate one recorded command entry and its log linkage."""
    label = f"pilot run {run_id} command {index}"
    if not isinstance(command, dict):
        return [f"{label}: not an object"]
    return (pilot_command_shape_hits(command, label)
            + pilot_command_log_hits(command, logs, label))


def pilot_run_commands_hits(data: dict, run_id: str, info: dict) -> list[str]:
    """Validate the command manifest list, fixture coverage and log files."""
    commands, logs = data.get("command_manifest"), data.get("logs")
    if not isinstance(commands, list) or not commands:
        return [f"pilot run {run_id}: command_manifest must be a nonempty array"]
    hits, fixture_ids, command_logs = [], [], set()
    for index, command in enumerate(commands):
        hits += pilot_command_entry_hits(command, index, run_id, logs)
        if isinstance(command, dict):
            if is_text_value(command.get("fixture_id")):
                fixture_ids.append(command["fixture_id"])
            if isinstance(command.get("log"), str):
                command_logs.add(command["log"])
    if len(set(fixture_ids)) != len(fixture_ids):
        hits.append(f"pilot run {run_id}: command_manifest repeats fixture_id values")
    expected_logs = set(info["run_logs"].get(run_id, {}))
    if expected_logs and command_logs != expected_logs:
        hits.append(f"pilot run {run_id}: command_manifest logs differ from manifest "
                    "observation_logs")
    return hits


def pilot_scenario_manifest(context: MachineDocument, scenario: object,
                            label: str) -> tuple[list[str], dict | None]:
    """Load one scenario fixture manifest from the live evaluation root."""
    if not is_integer_value(scenario) or scenario not in (1, 2):
        return [f"{label}: scenario {scenario!r} is not 1 or 2"], None
    relative = f"scenario-{scenario}.fixtures.json"
    path, reason = live_regular_file(context.evaluation_root, relative)
    if path is None:
        return [f"{label}: scenario manifest {relative} {reason}"], None
    return [], json_object(read(path), f"{label} scenario manifest")


def fixture_value_type_hits(fixture: dict, where: str) -> list[str]:
    """Validate the shared typed fixture observation fields."""
    hits = []
    for field in ("pass", "false_negative", "false_positive"):
        if not isinstance(fixture.get(field), bool):
            hits.append(f"{where}: {field} must be a boolean")
    if not isinstance(fixture.get("observed"), dict):
        hits.append(f"{where}: observed must be an object")
    expected = fixture.get("expected")
    valid_expected = (is_text_value(expected)
                      or (isinstance(expected, list)
                          and all(isinstance(item, str) for item in expected)))
    if not valid_expected:
        hits.append(f"{where}: expected must be text or an array of strings")
    flags = fixture.get("flags")
    if not isinstance(flags, list) or any(not isinstance(item, str) for item in flags):
        hits.append(f"{where}: flags must be an array of strings")
    if not is_integer_value(fixture.get("process_exit")):
        hits.append(f"{where}: process_exit must be an integer")
    if not is_text_value(fixture.get("prediction")):
        hits.append(f"{where}: prediction must be a nonempty string")
    error = fixture.get("error")
    if error is not None and not isinstance(error, (str, dict)):
        hits.append(f"{where}: error must be null, text or an object")
    return hits


def run_observation_link_hits(info: dict, run_id: str, fixtures: dict) -> list[str]:
    """Compare run fixture objects with the sibling observations.json records."""
    path, reason = live_regular_file(info["live_runs_root"], f"{run_id}/observations.json")
    if path is None:
        if reason == "is missing":
            return []
        return [f"pilot run {run_id}: sibling observations.json {reason}"]
    try:
        observations = json_object(read(path), f"pilot observations {run_id}")
    except InputError as exc:
        return [f"pilot run {run_id}: {exc}"]
    obs_fixtures = observations.get("fixtures")
    if not isinstance(obs_fixtures, list):
        return [f"pilot run {run_id}: sibling observations fixtures is not an array"]
    mapped = {}
    for item in obs_fixtures:
        if isinstance(item, dict) and is_text_value(item.get("fixture_id")):
            mapped[item["fixture_id"]] = {key: value for key, value in item.items()
                                          if key != "fixture_id"}
    hits = []
    for fixture_id in sorted(set(fixtures) | set(mapped)):
        if fixture_id not in fixtures or fixture_id not in mapped:
            hits.append(f"pilot run {run_id}: fixture {fixture_id} is not paired with "
                        "observations.json")
        elif fixtures[fixture_id] != mapped[fixture_id]:
            hits.append(f"pilot run {run_id}: fixture {fixture_id} differs from observations.json")
    return hits


def run_fixture_values_hits(fixtures: dict, predictions: dict, label: str) -> list[str]:
    """Validate each run fixture object's closed shape, types and prediction binding."""
    hits = []
    for fixture_id in sorted(fixtures):
        where = f"{label} fixture {fixture_id}"
        value = fixtures[fixture_id]
        if not isinstance(value, dict):
            hits.append(f"{where}: not an object")
            continue
        hits += missing_keys(value, RUN_FIXTURE_FIELDS, where)
        hits += unexpected_keys(value, RUN_FIXTURE_FIELDS, where)
        hits += fixture_value_type_hits(value, where)
        if predictions.get(fixture_id) is not None and value.get("prediction") != predictions[fixture_id]:
            hits.append(f"{where}: prediction differs from the scenario manifest")
    return hits


def pilot_run_fixtures_hits(context: MachineDocument, data: dict, run_id: str,
                            info: dict) -> list[str]:
    """Bind run fixtures to the scenario manifest and the sibling observations."""
    scenario = data.get("scenario")
    hits, scenario_manifest = pilot_scenario_manifest(context, scenario, f"pilot run {run_id}")
    fixtures = data.get("fixtures")
    if not isinstance(fixtures, dict) or not fixtures:
        return hits + [f"pilot run {run_id}: fixtures must be a nonempty object"]
    if not isinstance(scenario_manifest, dict):
        return hits
    pair_hits, pairs = scenario_manifest_shape_hits(
        scenario_manifest, f"pilot run {run_id} scenario manifest",
        scenario if is_integer_value(scenario) else None)
    hits += pair_hits
    expected_ids = [fixture_id for fixture_id, _prediction in pairs]
    if set(fixtures) != set(expected_ids):
        hits.append(f"pilot run {run_id}: fixture ids differ from the scenario manifest "
                    f"(missing={sorted(set(expected_ids) - set(fixtures))}, "
                    f"extra={sorted(set(fixtures) - set(expected_ids))})")
    hits += run_fixture_values_hits(fixtures, dict(pairs), f"pilot run {run_id}")
    hits += run_observation_link_hits(info, run_id, fixtures)
    return hits


def run_hash_link_hits(context: MachineDocument, data: dict, run_id: str,
                       scenario: object) -> list[str]:
    """Verify run answer-key and input-manifest hashes against live files."""
    hits = []
    links = (("answer_key_sha256", "answer-key.json"),
             ("input_manifest_sha256", f"scenario-{scenario}.fixtures.json"))
    for field, relative in links:
        declared = data.get(field)
        if not is_sha256_text(declared):
            hits.append(f"pilot run {run_id}: {field} is not a sha256")
            continue
        path, reason = live_regular_file(context.evaluation_root, relative)
        if path is None:
            hits.append(f"pilot run {run_id}: {relative} {reason}")
            continue
        actual = actual_content_digest(path)
        if actual != declared:
            hits.append(f"pilot run {run_id}: {field} differs from {relative} content")
    if not is_sha256_text(data.get("skill_content_sha256")):
        hits.append(f"pilot run {run_id}: skill_content_sha256 is not a sha256")
    return hits


def run_declared_file_hash_hits(context: MachineDocument, path: Path, sha: str,
                                declared_eval: Path | None, run_id: str) -> list[str]:
    """Verify one declared full-domain-regression file and its hash."""
    if declared_eval is not None and within_root(path, declared_eval):
        relative = path.relative_to(declared_eval).as_posix()
        target, reason = live_regular_file(context.evaluation_root, relative)
        if target is None:
            return [f"pilot run {run_id}: full_domain_regression {relative} {reason}"]
    else:
        if path.is_symlink() or not path.is_file():
            return [f"pilot run {run_id}: full_domain_regression path is not an existing "
                    f"regular file: {path}"]
        target = path
    actual = actual_content_digest(target)
    if actual is None:
        return [f"pilot run {run_id}: full_domain_regression file is unreadable: {target}"]
    if actual != sha:
        return [f"pilot run {run_id}: full_domain_regression sha256 differs from {target}"]
    return []


def run_full_domain_hits(context: MachineDocument, data: dict, run_id: str,
                         info: dict) -> list[str]:
    """Validate the full-domain-regression block and its declared file hash."""
    regression = data.get("full_domain_regression")
    if not isinstance(regression, dict):
        return [f"pilot run {run_id}: full_domain_regression is not an object"]
    label = f"pilot run {run_id} full_domain_regression"
    hits = missing_keys(regression, ("path", "sha256"), label)
    if "status" in regression and not is_text_value(regression.get("status")):
        hits.append(f"{label}: status must be a nonempty string")
    if "domain_sensitivity_sha256" in regression and not is_sha256_text(
            regression.get("domain_sensitivity_sha256")):
        hits.append(f"{label}: domain_sensitivity_sha256 is not a sha256")
    path = absolute_normalized_path(regression.get("path"))
    sha = regression.get("sha256")
    if path is None:
        return hits + [f"{label}: path is not absolute normalized"]
    if not is_sha256_text(sha):
        return hits + [f"{label}: sha256 is not a sha256"]
    return hits + run_declared_file_hash_hits(context, path, sha,
                                             info.get("declared_eval_root"), run_id)


def token_telemetry_hits(tokens: object, run_id: str) -> list[str]:
    """Accept finite numeric token measurements or the recorded 'unknown'."""
    if not isinstance(tokens, dict):
        return []
    hits = []
    if set(tokens) != {"input", "output", "reasoning"}:
        hits.append(f"pilot run {run_id}: tokens keys must be input, output and reasoning")
    for name in sorted(tokens):
        value = tokens[name]
        if value == "unknown":
            continue
        if not (isinstance(value, (int, float)) and not isinstance(value, bool)
                and math.isfinite(value)):
            hits.append(f"pilot run {run_id}: tokens.{name} must be finite numeric or 'unknown'")
    return hits


def run_typed_fields_hits(data: dict, run_id: str) -> list[str]:
    """Validate recorded result containers and preserve 'unknown' telemetry values."""
    hits = []
    for field in ("tokens", "digests", "environment", "parent_snapshot", "code_snapshot",
                  "coverage", "domain_mutants", "finalization", "replay", "legacy_regression"):
        if not isinstance(data.get(field), dict):
            hits.append(f"pilot run {run_id}: {field} must be an object")
    for field in ("external_nodes", "external_edges", "instrument_errors"):
        if not isinstance(data.get(field), list):
            hits.append(f"pilot run {run_id}: {field} must be an array")
    if not isinstance(data.get("inputs_unchanged"), bool):
        hits.append(f"pilot run {run_id}: inputs_unchanged must be a boolean")
    if not is_text_value(data.get("locale")):
        hits.append(f"pilot run {run_id}: locale must be a nonempty string")
    hits += token_telemetry_hits(data.get("tokens"), run_id)
    cost = data.get("cost_usd")
    if cost != "unknown" and not (isinstance(cost, (int, float))
                                  and not isinstance(cost, bool) and math.isfinite(cost)):
        hits.append(f"pilot run {run_id}: cost_usd must be finite numeric or 'unknown'")
    duration = data.get("duration_ms")
    if duration != "unknown" and not (is_integer_value(duration) and duration >= 0):
        hits.append(f"pilot run {run_id}: duration_ms must be a nonnegative integer or 'unknown'")
    return hits


def pilot_run_content_hits(context: MachineDocument, text: str, run_id: str,
                           info: dict) -> list[str]:
    """Validate one run document's required fields, identity and linked evidence."""
    data = json_object(text, context.doc)
    entry = info["run_entries"].get(run_id)
    if not isinstance(entry, dict):
        return [f"pilot run {run_id}: not declared in the pilot manifest"]
    hits = pilot_run_required_hits(context, data)
    hits += pilot_run_identity_hits(data, entry, run_id)
    hits += pilot_run_logs_link_hits(data, info, run_id)
    hits += pilot_run_commands_hits(data, run_id, info)
    hits += pilot_run_fixtures_hits(context, data, run_id, info)
    hits += run_hash_link_hits(context, data, run_id, data.get("scenario"))
    hits += run_full_domain_hits(context, data, run_id, info)
    hits += run_typed_fields_hits(data, run_id)
    return hits


def pilot_observations_header_hits(data: dict, entry: dict, run_id: str) -> list[str]:
    """Validate the closed observation record header against the manifest entry."""
    fields = ("arm", "contract_version", "fixtures", "scenario")
    hits = missing_keys(data, fields, f"pilot observations {run_id}")
    hits += unexpected_keys(data, fields, f"pilot observations {run_id}")
    if data.get("contract_version") != "1":
        hits.append(f"pilot observations {run_id}: contract_version must be '1'")
    if (data.get("scenario") != entry.get("scenario")
            or not is_integer_value(data.get("scenario"))):
        hits.append(f"pilot observations {run_id}: scenario differs from the manifest")
    if data.get("arm") != entry.get("arm"):
        hits.append(f"pilot observations {run_id}: arm differs from the manifest")
    return hits


def observation_fixture_hits(fixture: object, index: int, run_id: str) -> list[str]:
    """Validate one closed observation fixture record and its typed fields."""
    where = f"pilot observations {run_id} fixture {index}"
    if not isinstance(fixture, dict):
        return [f"{where}: not an object"]
    hits = missing_keys(fixture, OBSERVATION_FIXTURE_FIELDS, where)
    hits += unexpected_keys(fixture, OBSERVATION_FIXTURE_FIELDS, where)
    if not is_text_value(fixture.get("fixture_id")):
        hits.append(f"{where}: fixture_id must be a nonempty string")
    hits += fixture_value_type_hits(fixture, where)
    return hits


def pilot_observations_fixtures_hits(context: MachineDocument, fixtures: list,
                                     scenario: object, run_id: str) -> list[str]:
    """Bind observations fixtures to the scenario manifest and reject omissions."""
    hits, scenario_manifest = pilot_scenario_manifest(context, scenario,
                                                     f"pilot observations {run_id}")
    predictions, expected_ids = {}, None
    if isinstance(scenario_manifest, dict):
        pair_hits, pairs = scenario_manifest_shape_hits(
            scenario_manifest, f"pilot observations {run_id} scenario manifest",
            scenario if is_integer_value(scenario) else None)
        hits += pair_hits
        predictions = dict(pairs)
        expected_ids = [fixture_id for fixture_id, _prediction in pairs]
    identifiers = []
    for index, fixture in enumerate(fixtures):
        hits += observation_fixture_hits(fixture, index, run_id)
        if isinstance(fixture, dict) and is_text_value(fixture.get("fixture_id")):
            fixture_id = fixture["fixture_id"]
            identifiers.append(fixture_id)
            if predictions.get(fixture_id) is not None and fixture.get("prediction") != predictions[fixture_id]:
                hits.append(f"pilot observations {run_id}: fixture {fixture_id} prediction "
                            "differs from the scenario manifest")
    if len(set(identifiers)) != len(identifiers):
        hits.append(f"pilot observations {run_id}: duplicate fixture_id values")
    if expected_ids is not None and set(identifiers) != set(expected_ids):
        hits.append(f"pilot observations {run_id}: fixture ids differ from the scenario manifest "
                    f"(missing={sorted(set(expected_ids) - set(identifiers))}, "
                    f"extra={sorted(set(identifiers) - set(expected_ids))})")
    return hits


def observations_run_link_hits(info: dict, run_id: str, fixtures: list) -> list[str]:
    """Compare observations fixture records with the sibling run.json fixtures."""
    path, reason = live_regular_file(info["live_runs_root"], f"{run_id}/run.json")
    if path is None:
        if reason == "is missing":
            return []
        return [f"pilot observations {run_id}: sibling run.json {reason}"]
    try:
        run_data = json_object(read(path), f"pilot run {run_id}")
    except InputError as exc:
        return [f"pilot observations {run_id}: {exc}"]
    run_fixtures = run_data.get("fixtures")
    if not isinstance(run_fixtures, dict):
        return [f"pilot observations {run_id}: sibling run.json fixtures is not an object"]
    hits = []
    for fixture in fixtures:
        if not isinstance(fixture, dict) or not is_text_value(fixture.get("fixture_id")):
            continue
        fixture_id = fixture["fixture_id"]
        stripped = {key: value for key, value in fixture.items() if key != "fixture_id"}
        if fixture_id not in run_fixtures:
            hits.append(f"pilot observations {run_id}: fixture {fixture_id} is absent from run.json")
        elif run_fixtures[fixture_id] != stripped:
            hits.append(f"pilot observations {run_id}: fixture {fixture_id} differs from "
                        "run.json fixtures")
    return hits


def pilot_observations_content_hits(context: MachineDocument, text: str, run_id: str,
                                    info: dict) -> list[str]:
    """Validate one observations document's header, fixtures and run linkage."""
    data = json_object(text, context.doc)
    entry = info["run_entries"].get(run_id)
    if not isinstance(entry, dict):
        return [f"pilot observations {run_id}: not declared in the pilot manifest"]
    hits = pilot_observations_header_hits(data, entry, run_id)
    fixtures = data.get("fixtures")
    if not isinstance(fixtures, list) or not fixtures:
        return hits + [f"pilot observations {run_id}: fixtures must be a nonempty array"]
    hits += pilot_observations_fixtures_hits(context, fixtures, entry.get("scenario"), run_id)
    hits += observations_run_link_hits(info, run_id, fixtures)
    return hits


def rubric_digest(folder: Path, layout: dict) -> str:
    """The sha256 of the rubric as the layout resolves it (v0.3.0): the
    dedicated rubric file when the layout names one (a cell's
    artifacts.rubric), else the '## Rubric' section of the gates file (the
    corpus convention, unchanged behavior)."""
    rubric = layout["artifacts"].get("rubric")
    if rubric is not None:
        return hashlib.sha256(read(folder / rubric).encode("utf-8")).hexdigest()
    gates_file = layout["artifacts"]["gates-and-rubric"]
    return rubric_hash(read(folder / gates_file), gates_file)


def note_contract_hits(notes_path: Path, artifact_names: set[str]) -> tuple[int, list[str]]:
    try:
        data = json.loads(read(notes_path))
    except json.JSONDecodeError as exc:
        raise InputError(f"notes: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
    if not isinstance(data, list):
        raise InputError("notes: the file has to be a JSON list")
    hits = []
    for i, note in enumerate(data):
        if not isinstance(note, dict):
            hits.append(f"note {i}: not a JSON object")
            continue
        missing = [f for f in NOTE_FIELDS if f not in note]
        if missing:
            hits.append(f"note {i}: missing fields {missing}")
            continue
        if note["severity"] not in VALID_SEVERITIES:
            hits.append(f"note {i}: invalid severity '{note['severity']}'")
        if alias_target(note["target_artifact"]) not in artifact_names:
            hits.append(f"note {i}: target '{note['target_artifact']}' outside the graph")
        hits += note_round_and_status_hits(i, note)
    return len(data), hits


def note_round_and_status_hits(i: int, note: dict) -> list[str]:
    """The round is a string, as in the round record (since v0.5.0); a
    positive integer is the legacy form the frozen ledger of round 1 keeps.
    The optional status and closed_in fields carry the state of a note."""
    rnd = note["round"]
    legacy = isinstance(rnd, int) and not isinstance(rnd, bool) and rnd >= 1
    hits = [] if legacy or (isinstance(rnd, str) and rnd) else \
        [f"note {i}: round is neither a non-empty string nor a legacy positive integer"]
    if "status" in note and note["status"] not in NOTE_STATUSES:
        hits.append(f"note {i}: status '{note['status']}' is not one of {', '.join(NOTE_STATUSES)}")
    if "closed_in" in note and not (isinstance(note["closed_in"], str) and note["closed_in"]):
        hits.append(f"note {i}: closed_in is not a version string")
    return hits


CLOSING_STATUSES = ("fixed", "out of scope")


# The rules of the state of a note (v0.6.0).
# [hypothesis] three rounds is the age past which an open note is debt that
# needs a decision: the panel that reviewed v0.5.0 counted 16 of the 22
# notes of round 1 still open nine rounds later. A note with a 'due'
# version is scheduled and counts again only once that version is reached.
NOTE_AGE_LIMIT_ROUNDS = 3
FROZEN_LEDGER_OPENED_IN = "0.1.0"
UNPROTECTED = "unprotected non-negotiable"
# [hypothesis] eight words is the shortest reason not to make a gate that
# says what moved where ("the rule moved into the contract of the notes");
# a shorter one, or one naming no decided owner decision, is no reason
# (rework of v0.6.0: 'no_gate': "x" closed golden rule 4).
NO_GATE_MIN_WORDS = 8
SEVERITY_RANK = {"low": 0, "medium": 1, "high": 2, "blocking": 3}
# A high or blocking note opened since this version names the
# non-negotiables it affects, an empty list when none (rework of v0.6.0).
AFFECTS_REQUIRED_SINCE = (0, 6, 0)
NON_NEGOTIABLE_ID = re.compile(r"nn-[a-z0-9][a-z0-9-]*")
EVIDENCE_PATH = re.compile(r"(?<![\w/.-])(?:\.\./)*[\w.-]+(?:/[\w.-]+)*\.(?:md|jsonl?|py)\b")


@dataclass
class StateContext:
    """What the rules of the state ledger read from the rest of the cell."""
    gates: set[str]
    non_negotiables: set[str]
    covered: set[str]
    round_versions: list[tuple[int, ...]]
    severities: dict[str, str]
    decided: set[str] = dataclass_field(default_factory=set)
    # Over every line of a ref, not only its last (rework of v0.6.0): the
    # highest severity a line gave it and the non-negotiables any line named.
    line_severities: dict[str, str] = dataclass_field(default_factory=dict)
    affected: dict[str, set[str]] = dataclass_field(default_factory=dict)


def status_history(entries: list[dict]) -> tuple[dict[str, str], dict[str, set[str]]]:
    """The highest severity and the union of 'affects' of each ref over all
    its lines of the state ledger: a later line can close a note or have the
    owner decide it, it cannot lower its severity or drop what it affects."""
    severities: dict[str, str] = {}
    affected: dict[str, set[str]] = {}
    for e in entries:
        ref = e.get("ref")
        if not isinstance(ref, str):
            continue
        sev = e.get("severity")
        if sev in SEVERITY_RANK and SEVERITY_RANK[sev] >= SEVERITY_RANK.get(severities.get(ref, ""), -1):
            severities[ref] = sev
        if isinstance(e.get("affects"), list):
            affected.setdefault(ref, set()).update(x for x in e["affects"] if isinstance(x, str))
    return severities, affected


def version_key(version: object) -> tuple[int, ...] | None:
    """A semantic version as a tuple, or None when it is not one."""
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", str(version))
    return tuple(int(g) for g in m.groups()) if m else None


def latest_status_lines(text: str) -> dict[str, dict]:
    """The last line of each ref of the state ledger: its state."""
    latest: dict[str, dict] = {}
    for line in text.splitlines():
        entry = parse_ledger_line(line) if line.strip() else None
        if isinstance(entry, dict) and isinstance(entry.get("ref"), str):
            latest[entry["ref"]] = entry
    return latest


def escape_hits(ref: str, entry: dict, context: StateContext) -> list[str]:
    """Golden rule 4, mechanical (v0.6.0): a regression that escaped every
    gate ('escaped': true) closes with the gate it became, or with the
    recorded reason not to make one ('no_gate'). Since the rework of v0.6.0
    the gate is a row of the gate table, not any name of a domain gate, and
    the reason has NO_GATE_MIN_WORDS distinct words (a measure of form, not
    of content: eight words that say nothing pass) or, since the closing pass, the line's 'decision' (or the whole
    reason) is exactly the name of a decided owner decision."""
    if entry.get("escaped") is not True or entry.get("status") not in CLOSING_STATUSES:
        return []
    gate = entry.get("gate")
    if isinstance(gate, str) and gate in context.gates:
        return []
    reason = entry.get("no_gate")
    named = {entry.get("decision"), reason.strip() if isinstance(reason, str) else None}
    if isinstance(reason, str) and (len({w.lower() for w in reason.split()}) >= NO_GATE_MIN_WORDS
                                    or bool(named & context.decided)):
        return []
    return [f"{ref}: an escaped regression closed with neither a gate of the gate table "
            f"('gate') nor a reason not to make one ('no_gate': {NO_GATE_MIN_WORDS} distinct words or "
            "the name of a decided owner decision)"]


def effective_severity(ref: str, entry: dict, context: StateContext) -> str | None:
    """The higher of the ledger's severity and the line's (rework of v0.6.0):
    a later line lowering it was enough to unprotect a non-negotiable;
    lowering it is an owner decision, which covers the note instead."""
    known = [s for s in (context.severities.get(ref), context.line_severities.get(ref),
                         entry.get("severity")) if s in SEVERITY_RANK]
    return max(known, key=SEVERITY_RANK.__getitem__, default=None)


def affects_hits(ref: str, entry: dict, context: StateContext) -> list[str]:
    """A note names the non-negotiables it affects by their ids in the
    brief; an open high or blocking one is blocking at the stop unless an
    owner decision that is decided covers it (v0.6.0)."""
    affects = sorted(set(entry.get("affects", [])) | context.affected.get(ref, set()))
    hits = [f"{ref}: affects '{nn}', which is no non-negotiable of the brief"
            for nn in affects if nn not in context.non_negotiables]
    severity = effective_severity(ref, entry, context)
    opened = opened_version(ref, entry)
    if ("affects" not in entry and ref not in context.affected and severity in BLOCKING
            and opened is not None
            and opened >= AFFECTS_REQUIRED_SINCE):
        hits.append(f"{ref}: a {severity} note opened in {'.'.join(map(str, opened))} names "
                    "the non-negotiables it affects ('affects', an empty list when none)")
    if (affects and entry.get("status") == "open" and severity in BLOCKING
            and ref not in context.covered):
        hits.append(f"{UNPROTECTED}: {ref} is open, {severity}, and affects "
                    f"{', '.join(affects)}; fix it or record the owner's decision on it")
    return hits


def opened_version(ref: str, entry: dict) -> tuple[int, ...] | None:
    """When a tracked note was opened: its 'opened_in', the version in a
    panel ref, or the first round for a note of the frozen ledger."""
    if "opened_in" in entry:
        return version_key(entry["opened_in"])
    m = re.match(r"panel:(\d+\.\d+\.\d+):", ref)
    return version_key(m.group(1) if m else FROZEN_LEDGER_OPENED_IN)


def age_advisories(ref: str, entry: dict, context: StateContext) -> list[str]:
    """An open note older than NOTE_AGE_LIMIT_ROUNDS rounds of the round
    record, and not scheduled for a version still ahead, is a low note."""
    opened = opened_version(ref, entry)
    if entry.get("status") != "open" or opened is None:
        return []
    due = version_key(entry.get("due"))
    current = max(context.round_versions, default=opened)
    if due is not None and due > current:
        return []
    age = sum(1 for v in context.round_versions if v > opened)
    if age <= NOTE_AGE_LIMIT_ROUNDS:
        return []
    return [f"{ref} has been open for {age} rounds: schedule it ('due'), dispute it or close "
            "it with the reason"]


def evidence_hits(notes_path: Path, folder: Path) -> list[str]:
    """The files the evidence of each note names have to exist, relative
    to the folder or to the material above it (v0.6.0)."""
    try:
        data = json.loads(read(notes_path))
    except json.JSONDecodeError:
        return []  # reported by the contract check of the same file
    hits = []
    for i, note in enumerate(data if isinstance(data, list) else []):
        evidence = note.get("evidence", "") if isinstance(note, dict) else ""
        for path in EVIDENCE_PATH.findall(str(evidence)):
            if not ((folder / path).exists() or (folder.parent / path).exists()):
                hits.append(f"note {i}: evidence names '{path}', which does not exist")
    return hits


def parse_ledger_line(line: str) -> object:
    """One line of a JSONL ledger, or None when it is not JSON (the schema
    validation of the same line reports that)."""
    try:
        return json.loads(line)
    except json.JSONDecodeError:
        return None


def chain_prev(lines: list[str], k: int) -> str:
    """The 'prev' the k-th line (0-based) has to carry: the sha256 of every
    line above it, each followed by LF. For a ledger with no blank line this
    is the sha256 of the file as it stood before the line was appended."""
    return sha256_text("".join(line + "\n" for line in lines[:k]))


def chain_hits(lines: list[str], entries: list[object], legacy: int) -> list[str]:
    """The hash chain of an append-only ledger (v0.6.0). A line that carries
    'prev' has to carry the sha256 of everything above it, so an earlier
    line edited, removed or reordered breaks the first chained line after
    it; every line after the first 'legacy' ones (the lines written before
    the chain, a number the canon declares) and every line after a chained
    one has to carry it. It detects an edit nobody announced; it does not
    stop whoever controls the whole tree."""
    hits, chained = [], False
    for k, entry in enumerate(entries):
        prev = entry.get("prev") if isinstance(entry, dict) else None
        if prev is None:
            if chained or k >= legacy:
                hits.append(f"line {k + 1} carries no 'prev': every line after the first "
                            f"{legacy} of the ledger, and after a chained line, carries the chain")
            continue
        chained = True
        if prev != chain_prev(lines, k):
            hits.append(f"line {k + 1}: 'prev' is not the sha256 of the ledger above it; an "
                        "earlier line was edited, removed or reordered")
    return hits


# The salted commitment to the map of letters to families (rework of
# v0.6.0, CR5): sha256 over UTF-8 of json.dumps(map, sort_keys=True,
# separators=(',', ':'), ensure_ascii=False) + '\n' + salt. The validator
# reads its form only; the owner holds map and salt and verifies it.
FAMILY_COMMITMENT_SINCE = (0, 6, 0)
SHA256_HEX = re.compile(r"[0-9a-f]{64}")


def round_line_hits(entry: dict, rubric_digest: Callable[[], str]) -> list[str]:
    """The rules of a chained line of the round record (v0.6.0): its kind; a
    reviewer's relation to the producer; the verdict vocabulary of the canon
    only on a production; a rubric declared applied has the frozen hash."""
    hits = []
    kind = entry.get("kind")
    if kind not in ROUND_KINDS:
        hits.append(f"'kind' is {kind!r}, not one of {', '.join(ROUND_KINDS)}")
    roles = [m.get("role", "") for m in entry.get("models", []) if isinstance(m, dict)]
    if any(str(role).startswith("reviewer") for role in roles) \
            and entry.get("reviewer_relation") not in REVIEWER_RELATIONS:
        hits.append("a line with a reviewer names its 'reviewer_relation' "
                    f"({', '.join(REVIEWER_RELATIONS)})")
    if "verdict" in entry and kind != "production":
        hits.append("a verdict of the canon belongs to a production round; a maintenance "
                    "round emits none")
    if entry.get("rubric_applied") is True and entry.get("rubric_hash") != rubric_digest():
        hits.append("'rubric_applied' is true and 'rubric_hash' is not the sha256 of the "
                    "frozen rubric")
    version = version_key(entry.get("method_version"))
    if (version is not None and version >= FAMILY_COMMITMENT_SINCE
            and not SHA256_HEX.fullmatch(str(entry.get("family_map_commitment", "")))):
        hits.append("a line since 0.6.0 carries 'family_map_commitment', the sha256 of the "
                    "owner's salted map of letters to families (64 hex characters)")
    return hits


def round_line_advisories(entry: dict) -> list[str]:
    """The low notes of a chained line (rework of v0.6.0): a rubric applied
    that the producer wrote is a verdict under the producer's own criteria."""
    if entry.get("rubric_applied") is True and entry.get("rubric_author") == "producer":
        return [f"round {entry.get('round', '?')}: rubric written by the producer"]
    return []


def notes_status_hits(text: str, note_count: int) -> tuple[dict[str, int], list[str]]:
    """The state ledger of the notes (v0.5.0), one JSON line per note
    of the frozen ledger ('notes:<n>') or panel finding ('panel:<v>:<id>'):
    every note has exactly one line, every status is one of the four, and a
    closing status names the version that closed it. Returns the count per
    status and the hits; the shape of each line is p-contract-shape's."""
    hits, seen, latest = [], set(), {}
    for n, line in enumerate((ln for ln in text.splitlines() if ln.strip()), 1):
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as exc:
            raise InputError(f"notes status: line {n} is not valid JSON ({exc.msg})") from exc
        ref, status = (entry.get(key) if isinstance(entry, dict) else None for key in ("ref", "status"))
        hits += status_line_hits(n, ref, status, entry, note_count, seen)
        if isinstance(ref, str):
            latest[ref] = status
    hits += [f"note {k} of the ledger has no status line" for k in range(1, note_count + 1)
             if f"notes:{k}" not in seen]
    # The ledger is append-only since v0.6.0: a change of status is a new,
    # chained line, and the last line of a ref is its state.
    counts = {status: sum(1 for s in latest.values() if s == status) for status in NOTE_STATUSES}
    return counts, hits


def status_line_hits(n: int, ref: object, status: object, entry: object, note_count: int,
                     seen: set[str]) -> list[str]:
    """The hits of one line of the state ledger (see notes_status_hits)."""
    m = STATUS_REF.match(ref) if isinstance(ref, str) else None
    if m is None:
        return [f"line {n}: ref {ref!r} is neither 'notes:<n>' nor 'panel:<version>:<id>'"]
    restated = isinstance(entry, dict) and "prev" in entry
    hits = [f"line {n}: ref '{ref}' appears twice"] if ref in seen and not restated else []
    seen.add(ref)
    if m.group(1) and int(m.group(1)) > note_count:
        hits.append(f"line {n}: '{ref}' names no note of the ledger ({note_count} notes)")
    if status not in NOTE_STATUSES:
        hits.append(f"line {n}: status {status!r} is not one of {', '.join(NOTE_STATUSES)}")
    elif status in CLOSING_STATUSES and not (isinstance(entry, dict) and entry.get("closed_in")):
        hits.append(f"line {n}: status '{status}' names no version in closed_in")
    return hits


def sensitivity_row_hits(content: str, count: int) -> list[str]:
    """The table of a sensitivity report has to add up (v0.5.0): one
    row per perturbation, all measured, and as many 'caught' rows as its
    'Caught' line says. A report of a header and one line used to pass."""
    caught = re.search(r"Caught (\d+) of (\d+)\.", content)
    if caught is None:
        return []  # the caller reports the missing line as a tool failure
    results = SENSITIVITY_ROW_RESULT.findall(content)
    if int(caught.group(2)) != count or len(results) != count:
        return [f"the report measures {caught.group(2)} of {count} perturbations in "
                f"{len(results)} rows — re-run sensitivity.py with all inputs"]
    if results.count("caught") != int(caught.group(1)):
        return [f"the report says 'Caught {caught.group(1)}' and its table has "
                f"{results.count('caught')} rows caught — re-run sensitivity.py"]
    return []


# The dual-version contract of a domain result, kept equal to its shipped JSON.
DOMAIN_RESULT_INPUT_SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["path", "sha256"],
    "properties": {"path": {"type": "string"},
                   "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}}
DOMAIN_RESULT_V1_BRANCH = {
    "type": "object", "additionalProperties": False, "required": list(DOMAIN_RESULT_KEYS),
    "properties": {
        "contract_version": {"type": "string", "enum": [CONTRACT_VERSION]},
        "gate": {"type": "string", "pattern": "^d-[a-z0-9][a-z0-9-]*$"},
        "magnitude": {"type": "string"}, "limit": {"type": "string"},
        "result": {"type": "string", "enum": list(DOMAIN_RESULTS)},
        "inputs": {"type": "array", "items": DOMAIN_RESULT_INPUT_SCHEMA}}}
DOMAIN_RESULT_V2_MEASUREMENT_SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["name", "value", "unit", "scope"],
    "properties": {
        "name": {"type": "string"}, "value": {"type": "number"},
        "unit": {"type": "string"}, "scope": {"type": "string"},
        "comparison": {
            "type": "object", "additionalProperties": False, "required": ["operator", "value"],
            "properties": {
                "operator": {"type": "string", "enum": ["eq", "ne", "lt", "lte", "gt", "gte"]},
                "value": {"type": "number"}}}}}
DOMAIN_RESULT_V2_BRANCH = {
    "type": "object", "additionalProperties": False,
    "required": ["format_version", "gate", "magnitude", "limit", "measurements", "result", "inputs"],
    "properties": {
        "format_version": {"type": "string", "enum": ["2"]},
        "gate": {"type": "string", "pattern": "^d-[a-z0-9][a-z0-9-]*$"},
        "magnitude": {"type": "string"}, "limit": {"type": "string"},
        "measurements": {"type": "array", "items": DOMAIN_RESULT_V2_MEASUREMENT_SCHEMA},
        "result": {"type": "string", "enum": list(DOMAIN_RESULTS)},
        "inputs": {"type": "array", "items": DOMAIN_RESULT_INPUT_SCHEMA}}}
DOMAIN_RESULT_SCHEMA: dict = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": "domain-result.schema.json", "contract_version": CONTRACT_VERSION,
    "title": "Domain result contract",
    "description": ("A domain gate result in legacy textual contract v1 or structured format v2. "
                    "Legacy v1 keeps its original textual comparison semantics. Format v2 evaluates "
                    "required (name, scope) measurements against external numeric assertions; human "
                    "magnitude and limit text is derived output. Every measured input carries its "
                    "canonical sha256; stale inputs are blocking and tool-failure exits 2."),
    "oneOf": [DOMAIN_RESULT_V1_BRANCH, DOMAIN_RESULT_V2_BRANCH]}


def content_digest(path: Path) -> str:
    """The sha256 of a file under the material's canonical hash policy."""
    from content_identity import content_digest as canonical_content_digest
    try:
        digest = canonical_content_digest(path)
    except OSError as exc:
        raise InputError(f"could not read {path.name}: {exc.strerror}") from exc
    if pilot_probe_active():
        try:
            size = path.stat().st_size
        except OSError:
            size = 0
        pilot_probe_bump("file_hash_calls")
        pilot_probe_bump("file_hash_bytes", size)
        pilot_probe_trace("hash", str(path), digest, {"bytes": size})
    return digest


def load_domain_result(path: Path, rel: str) -> dict:
    """One result file, checked against its contract; anything else is a
    tool failure of the cell's instrument (exit 2), never a finding."""
    repeated: list[str] = []
    try:
        data = json.loads(read(path), object_pairs_hook=lambda pairs: no_repeated_keys(pairs, repeated))
    except json.JSONDecodeError as exc:
        raise InputError(f"domain result {rel}: invalid JSON ({exc.msg})") from exc
    violations = check_against_schema(data, DOMAIN_RESULT_SCHEMA, "$")
    if violations:
        raise InputError(f"domain result {rel} breaks domain-result.schema.json: "
                         + "; ".join(violations))
    if data.get("format_version") == "2" and repeated:
        raise InputError(f"domain result {rel}: duplicate JSON object key(s) "
                         + ", ".join(sorted(repeated)))
    if data["result"] == "tool-failure":
        raise InputError(f"domain result {rel}: the cell's instrument of {data['gate']} "
                         f"reports a tool failure ({data['magnitude']})")
    return data


# The comparison a domain limit states, and the first number of a magnitude.
LIMIT_COMPARISON = re.compile(r"^\s*(\u2264|<=|<|\u2265|>=|>|=|at most|at least)?\s*(-?\d+(?:\.\d+)?)\b")
FIRST_NUMBER = re.compile(r"-?\d+(?:\.\d+)?")
COMPARISONS: dict[str, Callable[[float, float], bool]] = {
    "\u2264": lambda v, b: v <= b, "<=": lambda v, b: v <= b, "at most": lambda v, b: v <= b,
    "<": lambda v, b: v < b, "\u2265": lambda v, b: v >= b, ">=": lambda v, b: v >= b,
    "at least": lambda v, b: v >= b, ">": lambda v, b: v > b, "=": lambda v, b: v == b}


def contradiction_hits(result: dict) -> list[str]:
    """A result its own numbers contradict (rework of v0.6.0): compared only
    when the limit starts with a comparison and a number, or is a bare zero
    (a zero-tolerance count), and the magnitude has a number; the first
    number of the magnitude is the value. Any other limit is not read."""
    limit, value = LIMIT_COMPARISON.match(result["limit"]), FIRST_NUMBER.search(result["magnitude"])
    if limit is None or value is None or result["result"] not in ("pass", "fail"):
        return []
    op, bound = limit.group(1), float(limit.group(2))
    if op is None:
        if bound != 0:
            return []
        op = "\u2264"
    holds = COMPARISONS[op](float(value.group(0)), bound)
    if holds == (result["result"] == "pass"):
        return []
    return [f"the result says {result['result']}, but its magnitude {result['magnitude']} "
            f"against the limit {result['limit']} says {'pass' if holds else 'fail'}"]


def stale_input_hits(folder: Path, result: dict) -> list[str]:
    """The inputs of a result whose file is gone or whose sha256 changed."""
    hits = []
    for item in result["inputs"]:
        path = folder / item["path"]
        if not path.is_file():
            hits.append(f"stale domain result: input `{item['path']}` does not exist")
        elif content_digest(path) != item["sha256"]:
            hits.append(f"stale domain result: input `{item['path']}` changed since the "
                        "result was written (sha256 mismatch) — re-run the gate")
    return hits


def sensitivity_specificity(content: str) -> tuple[int, int, int]:
    """The noisy perturbations and the (document, gate) pairs covered of a
    report (v0.6.0); the caller has checked that both lines exist."""
    noisy, pairs = SENSITIVITY_NOISY_LINE.search(content), SENSITIVITY_PAIRS_LINE.search(content)
    if noisy is None or pairs is None:
        return 0, 0, 0
    return int(noisy.group(1)), int(pairs.group(1)), int(pairs.group(2))


def unimplemented_gate_message(gate: str) -> str:
    """The tool failure of a gate this validator does not implement
    (since v0.5.0): it names what the distributed
    validator is, so a domain gate is not mistaken for a typo."""
    return (f"gate '{gate}' has no implementation in the validator. This validator measures "
            "documents (terms, sections, links, numbers about priors, contracts); a gate of "
            "the target's domain (a speedup, a mass, a cost) is named 'd-<name>', measured by "
            "the cell's own code, and read by this validator from the result file the "
            "layout lists under 'domain-results' (contract domain-result.schema.json); "
            "what no code can measure stays 'contract + agent' (step 5 of the principle's "
            "recipe)")


# ---------------------------------------------------------------- runner

class FormGates:
    """The document gates of form and vocabulary: terms, the canon link, anonymity, form, size, the instantiation table, sections, cards, limits, references, the recipe, components and the efficacy mark; and the Limit column.

    Every family records through the interface of CheckerCore: record() and
    pending() for a row, the layout, the canon, the artifacts and the gate
    table it loaded. The families share that state and nothing else.
    """

    def check_terms(self, doc: str, text: str) -> None:
        if doc.startswith(FROZEN_LEDGER_PREFIX):
            # Exemption by design: vocabulary rules govern living documents;
            # the review ledger is frozen history and is never edited to
            # satisfy a later vocabulary (regression turned into a rule).
            self.record(doc, "p-terms", "exempt by design (frozen ledger)", "0", [])
            return
        if not self.canon.avoid_terms:
            self.pending_empty(doc, "p-terms", "terms to avoid", "0")
            return
        body = text
        if doc == self.canon_file:
            # Up to the next level-2 heading, or the end (v0.5.0): a canon
            # whose avoid table was its last section counted its own table.
            body = re.sub(r"^## Terms to avoid$.*?(?=^## |\Z)", "", text, flags=re.S | re.M)
        found = count_avoid_terms(body, self.canon.avoid_terms)
        total = sum(n for _, n in found)
        self.record(doc, "p-terms", str(total), "0", [f"'{t}' x{n}" for t, n in found])

    def check_canon_link(self, doc: str, text: str) -> None:
        resolved, unresolved = canon_links(self.folder / doc, text, self.folder / self.canon_file)
        hits = [f"link to the canon does not resolve: `{target}`" for target in unresolved]
        if not resolved and not unresolved:
            hits.append("no link to the canon")
        self.record(doc, "p-canon-link", f"{resolved} resolved, {len(unresolved)} unresolved",
                    "\u2265 1 resolved, 0 unresolved", hits)

    def check_anonymity(self, doc: str, text: str) -> None:
        accepted = tuple(self.canon.accepted_paths.get(doc, []))
        hits = anonymity_hits(anonymity_scope(text), self.forbidden, accepted,
                              canon_anonymity_patterns(self.canon.anonymity))
        if not self.forbidden and not hits:
            # An empty list measures no identifier either (v0.5.0): it used
            # to turn the identifier half from pending into a pass.
            reason = "no list" if self.forbidden is None else "the list is empty"
            self.pending(doc, "p-anonymity",
                         f"0 paths and dates; identifiers not measured ({reason})", "0")
            return
        self.record(doc, "p-anonymity", str(len(hits)), "0", hits)

    def check_form(self, doc: str, text: str) -> None:
        hits = form_hits(text)
        self.record(doc, "p-form", str(len(hits)), "0", hits)

    def check_size(self, doc: str, text: str) -> None:
        # v0.6.0: the pipes and separators of a table are no words.
        words = sum(1 for token in text.split() if not TABLE_TOKEN.fullmatch(token))
        bounds = self.size_ranges.get(doc)
        if bounds is None:
            self.record(doc, "p-size", str(words), "no range", [f"{doc} has no declared range"])
            return
        low, high = bounds
        ok = low <= words <= high
        self.record(doc, "p-size", str(words), f"{low} to {high}",
                    [] if ok else [f"{words} words outside {low} to {high}"])

    def check_table(self, doc: str, text: str) -> None:
        rows = self.canon.instantiation_rows
        if not rows:
            self.pending_empty(doc, "p-table", "instantiation table rows", "all rows, 0 empty")
            return
        found, empty, hits = instantiation_hits(text, rows)
        self.record(doc, "p-table", f"{found}/{len(rows)}, {empty} empty",
                    f"{len(rows)}/{len(rows)}, 0 empty", hits)

    def check_sections(self, doc: str, text: str) -> None:
        n = len(self.canon.instance_sections)
        if not n:
            self.pending_empty(doc, "p-sections", "mandatory sections", "all sections")
            return
        titles = heading_titles(text)
        missing = [s for s in self.canon.instance_sections if s.lower() not in titles]
        self.record(doc, "p-sections", f"{n - len(missing)}/{n}", f"{n}/{n}",
                    [f"section '{s}' missing" for s in missing])

    def check_card(self, doc: str, text: str) -> None:
        if not self.canon.card_fields:
            self.pending_empty(doc, "p-card", "role card fields", "0")
            return
        hits = card_hits(text, self.canon.card_fields,
                         whole_document=doc.startswith(self.roles_dir + "/"))
        missing = sum(1 for hit in hits if hit.endswith("' missing"))
        self.record(doc, "p-card", f"{missing} fields missing, {len(hits) - missing} placeholders",
                    "0", hits)

    def check_limit(self, doc: str, text: str) -> None:
        if not self.canon.limit_tags:
            # Since v0.5.0: with the list empty, every justification was
            # reported "without an origin label" — a false red.
            self.pending_empty(doc, "p-limit", "origin labels", "0")
            return
        min_words = self.row_number("p-limit", "Magnitude", MIN_WORDS_IN_ROW)
        if min_words is None:
            self.pending(doc, "p-limit", "not measured (the gate table's row of p-limit "
                         "declares no minimum of words, 'fewer than N words')", "0")
            return
        hits = limit_hits(text, self.canon.limit_tags, min_words)
        self.record(doc, "p-limit", str(len(hits)), "0", hits)

    def check_references(self, doc: str, text: str) -> None:
        roles = self.roles | {OWNER_HUMAN}
        if doc == self.artifacts_file:
            hits = (reference_hits(self.artifacts, roles, []) + artifact_placeholder_hits(self.artifacts)
                    + command_hits(self.artifacts, self.folder))
        elif doc == self.gates_file:
            hits = (reference_hits(self.artifacts, roles, gate_tables(text))
                    + gate_map_hits(self.artifacts, self.gate_table))
        elif doc.startswith(self.roles_dir + "/"):
            hits = note_target_hits(text, set(self.artifacts), doc)
        elif is_machine_document(doc):
            hits = structured_reference_hits(self, doc, text)
        else:
            hits = instance_reference_hits(text)
        severity = "blocking" if any(h.startswith("cycle") for h in hits) else "high"
        self.record(doc, "p-references", str(len(hits)), "0", hits, severity=severity)

    def check_recipe(self, doc: str, text: str) -> None:
        min_steps = self.row_number("p-recipe", "Limit", MIN_STEPS_IN_ROW)
        if min_steps is None:
            self.pending(doc, "p-recipe", "not measured (the gate table's row of p-recipe "
                         "declares no minimum of steps, '\u2265 N steps')", "0 missing")
            return
        steps, hits = recipe_hits(text)
        if steps < min_steps:
            hits.append(f"{steps} steps, fewer than {min_steps}")
        self.record(doc, "p-recipe", f"{steps} steps, {len(hits)} missing",
                    f"\u2265 {min_steps} steps, 0 missing", hits)

    def check_components(self, doc: str, text: str) -> None:
        components = self.canon.components
        if not components:
            self.pending_empty(doc, "p-components", "method components", "all components")
            return
        missing = missing_components(text, components)
        n = len(components)
        self.record(doc, "p-components", f"{n - len(missing)}/{n}", f"{n}/{n}",
                    [f"component '{c}' not named" for c in missing])

    def check_efficacy_mark(self, doc: str, text: str) -> None:
        """Since v0.4.0: the method's own doctrine of evidence applied to
        the claims about the method; an [experiment:<id>] label has to cite
        an executed experiment of the experiments record (v0.4.1)."""
        if doc == self.canon_file:
            # The canon's table is the definition of the triggers, exempt.
            self.record(doc, "p-efficacy-mark", "exempt by design (the definition page)", "0", [])
            return
        text, hits = self.efficacy_scope(doc, text)
        hits += efficacy_mark_hits(text, self.canon.efficacy_triggers)
        record = self.folder / self.experiments_file
        record_text = read(record) if record.is_file() else ""
        statuses, provenanced = experiment_statuses(record_text), provenanced_experiments(record_text)
        for eid in sorted(set(EXPERIMENT_TAG.findall(strip_code(text)))):
            hits += experiment_label_hits(eid, statuses, self.experiments_file, provenanced)
        lessons = self.folder / self.lessons_file
        hits += lessons_label_hits(text, lessons_titles(read(lessons)) if lessons.is_file() else set(),
                                   self.lessons_file)
        if not self.canon.efficacy_triggers and not hits:
            # With no trigger list nothing was measured.
            self.pending(doc, "p-efficacy-mark",
                         "not measured (the canon lists no efficacy triggers)", "0")
            return
        advisory = hypothesis_advisories(text, self.canon.efficacy_triggers)
        magnitude = str(len(hits)) + (f", {len(advisory)} advisory" if advisory else "")
        self.record(doc, "p-efficacy-mark", magnitude, "0", hits, advisory=advisory)

    def efficacy_scope(self, doc: str, text: str) -> tuple[str, list[str]]:
        """The part of an append-only document the gate reads (v0.5.0):
        from the heading the canon declares for it on; the units above are
        history, exempt like the frozen ledger. A declared heading that is
        not in the document is a finding, never an exemption of the whole."""
        heading = self.canon.efficacy_starts.get(doc)
        if heading is None:
            return text, []
        scoped = from_heading(text, heading)
        if scoped is None:
            return text, [f"the heading '{heading}' the canon declares as the start of the "
                          "measured part is not a line of the document"]
        return scoped, []

    def check_limit_column(self) -> None:
        """The Limit cell of each gate row against the limits the validator
        applied (v0.6.0): when the cell states numbers, they have to be the
        numbers of the applied limit; a divergence is a note of p-references
        on the gates file. A cell without a number names where its limit
        lives (the 'Size ranges' table, 'equal') and is not compared."""
        i_lim = column(self.gate_table, "Limit")
        applied: dict[str, set[str]] = {}
        for m in self.measurements:
            if m.passed is not None:  # a pending row applied no limit
                applied.setdefault(m.gate, set()).update(NUMBER.findall(m.limit))
        hits = []
        for gate, row in sorted(self.gate_rows.items()):
            stated = set(NUMBER.findall(cell_at(row, i_lim, "the gate table")))
            if stated and gate in applied and stated != applied[gate]:
                hits.append(f"the Limit cell of `{gate}` states {', '.join(sorted(stated))}; the "
                            f"validator applies {', '.join(sorted(applied[gate])) or 'no number'}")
        if hits:
            self.amend(self.gates_file, "p-references", hits)


class PriorGates:
    """The gates about registered priors: the labels and numbers (p-prior), the marks (p-prior-mark), the pins (p-prior-pin) and the section commitments.

    Every family records through the interface of CheckerCore: record() and
    pending() for a row, the layout, the canon, the artifacts and the gate
    table it loaded. The families share that state and nothing else.
    """

    def check_prior(self, doc: str, text: str) -> None:
        if self.registry is None:
            self.pending(doc, "p-prior", "not measured (no instance registry)", "0")
            return
        ids = {inst["id"] for inst in self.registry["instances"]}
        tags = prior_ids(text)
        unknown = sorted({i for i in tags if i not in ids})
        hits = [f"'{i}' is not an instance registered in the registry" for i in unknown]
        # v0.6.0: a mark outside code spans whose id breaks the grammar is
        # blocking; it used to vanish from the count and from every check.
        hits += [f"malformed mark {mark}: the id of a prior mark is lowercase letters, digits "
                 "and hyphens" for mark in malformed_prior_marks(strip_code(text))]
        label_mag = f"{len(tags)} labels, {len(unknown)} unregistered"
        if not self.cases_given:
            # Without the prior document the labels are measured, the numbers
            # are not: the gate is pending, never a pass.
            magnitude = f"{label_mag}; numbers not measured (no prior document{self.held_note()})"
            if hits:
                self.record(doc, "p-prior", magnitude, "0", hits, severity="blocking")
            else:
                self.pending(doc, "p-prior", magnitude, "0")
            return
        self.check_prior_numbers(doc, text, hits, label_mag)

    def check_prior_numbers(self, doc: str, text: str, hits: list[str], label_mag: str) -> None:
        """The number check of p-prior with the prior documents passed, and,
        on the canon, its section commitments (v0.6.0)."""
        check = multi_prior_findings(self.prior_scope(doc, text), self.case_docs,
                                     self.canon.recorded_facts, instance_ids_of(self.registry))
        hits += check.hits
        magnitude = (f"{label_mag}, {check.checked} numbers and {check.references} section "
                     f"references checked, {len(check.hits)} unverified")
        if doc == self.canon_file and self.canon.section_commitments:
            commitments, unmeasured = self.commitment_hits()
            hits += commitments
            magnitude += (f"; {len(self.canon.section_commitments) - len(unmeasured)} section "
                          f"commitments checked, {len(commitments)} broken")
            check.unmeasured |= set(unmeasured)
        if check.unmeasured:
            # A cited prior with no --case document is pending by name.
            magnitude += (f"; numbers of {', '.join(sorted(check.unmeasured))} not measured "
                          f"(no --case document identified as that prior{self.held_note()})")
            if not hits:
                self.pending(doc, "p-prior", magnitude, "0")
                return
        self.record(doc, "p-prior", magnitude, "0", hits, severity="blocking")

    def unpassed_held(self, registry: dict) -> frozenset[str]:
        """The executed owner-held priors no --case document stands for."""
        return frozenset(inst["id"] for inst in registry.get("instances", [])
                         if isinstance(inst, dict) and inst.get("status") == EXECUTED
                         and inst.get("locator") == LOCATOR_OWNER_HELD
                         and inst.get("id") not in self.case_docs)

    def held_note(self) -> str:
        """'; <ids>: owner-held evidence, not measured here' for the executed
        priors the owner keeps and no --case document stands for (v0.6.0:
        a clone used to read 'pending accepted' as if the gap were its own)."""
        held = sorted(inst["id"] for inst in (self.registry or {}).get("instances", [])
                      if isinstance(inst, dict) and inst.get("status") == EXECUTED
                      and inst.get("locator") == LOCATOR_OWNER_HELD
                      and inst.get("id") not in self.case_docs)
        return f"; {', '.join(held)}: {OWNER_HELD_NOTICE}" if held else ""

    def prior_scope(self, doc: str, text: str) -> str:
        """The text the number check of p-prior reads: in the canon, the
        'Recorded facts' section is exempt by name (it is the definition of
        the facts, not a statement about a prior); line numbers are kept."""
        if doc != self.canon_file:
            return text
        return re.sub(r"^## Recorded facts$.*?(?=^## |\Z)",
                      lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S | re.M)

    def check_prior_mark(self, doc: str, text: str) -> None:
        if not self.canon.prior_triggers:
            self.pending_empty(doc, "p-prior-mark", "prior-statement triggers", "0")
            return
        hits = prior_mark_hits(text, self.canon.prior_triggers)
        self.record(doc, "p-prior-mark", str(len(hits)), "0", hits)

    def check_prior_pin(self, doc: str, text: str) -> None:
        try:
            registry = json.loads(text)
            validate_registry(registry)
        except json.JSONDecodeError as exc:
            raise InputError(f"registry: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
        held = self.unpassed_held(registry)
        hits, cited = pin_findings(self.cited_prior_ids, registry,
                                   self.case_digests if self.cases_given else None, held)
        unmeasured = sorted(held & self.cited_prior_ids)
        if self.cases_given and unmeasured and not hits:
            # Per prior (rework of v0.6.0): the pins of the documents passed
            # are measured; an owner-held prior without one is pending.
            self.pending(doc, "p-prior-pin",
                         f"{cited - len(unmeasured)} of {cited} executed priors pinned; "
                         f"{', '.join(unmeasured)} not measured (no prior document"
                         f"{self.held_note()})", "equal")
            return
        if not self.cases_given:
            # A pin that passes without the prior document would be the
            # owner-only proof this gate exists to end.
            self.pending(doc, "p-prior-pin",
                         f"{cited} executed priors cited; not measured (no prior document"
                         f"{self.held_note()})", "equal")
            return
        self.record(doc, "p-prior-pin", f"{cited} executed priors pinned", "equal",
                    hits, severity="blocking")

    def commitment_hits(self) -> tuple[list[str], list[str]]:
        """The canon's section commitments against the --case documents
        (v0.6.0): the sha256 of each cited section of a prior, so a rewrite of
        the document after the fact changes the hash of a cited section.
        Returns the mismatches and the priors of the rows not measured."""
        hits, unmeasured = [], []
        for row in self.canon.section_commitments:
            doc = self.case_docs.get(row.prior_id)
            if doc is None:
                unmeasured.append(row.prior_id)
            elif doc.digests.get(row.section) != row.sha256:
                hits.append(f"section {row.section} of the method document of '{row.prior_id}' "
                            "does not match the sha256 the canon commits to")
        return hits, unmeasured


class ContractGates:
    """The contracts and the ledgers: schemas, the chain of the append-only ledgers, the notes and the state of each note.

    Every family records through the interface of CheckerCore: record() and
    pending() for a row, the layout, the canon, the artifacts and the gate
    table it loaded. The families share that state and nothing else.
    """

    def check_contract_shape(self, doc: str, text: str) -> None:
        if doc == self.artifacts_file:
            refs = schema_refs(self.artifacts)
            hits = schema_ref_hits(refs, self.folder)
            self.record(doc, "p-contract-shape",
                        f"{len(refs)} schema cells, {len(hits)} broken", "0 broken", hits)
            return
        if doc.endswith(".schema.json"):
            self.check_schema_census(doc, text)
            return
        art = self.artifacts.get(self.current_artifact)
        schema_ref = art.schema if art is not None else ""
        if not schema_ref:
            self.record(doc, "p-contract-shape", "no schema declared", "no schema", [])
            return
        schema_path = self.folder / schema_ref
        if not schema_path.exists():
            self.record(doc, "p-contract-shape", "1 broken", "0 broken",
                        [f"schema '{schema_ref}' does not exist"])
            return
        try:
            schema = json.loads(read(schema_path))
        except json.JSONDecodeError as exc:
            self.record(doc, "p-contract-shape", "1 broken", "0 broken",
                        [f"schema '{schema_ref}' is not valid JSON ({exc.msg})"])
            return
        if doc.endswith(".jsonl"):
            hits = []
            lines = [ln for ln in text.splitlines() if ln.strip()]
            for i, line in enumerate(lines, 1):
                hits += validate_data_text(line, schema, f"line {i}", schema_path)
            hits += self.ledger_hits(doc, lines)
            self.record(doc, "p-contract-shape",
                        f"{len(lines)} lines, {len(hits)} violations", "0", hits,
                        advisory=self.round_advisories(doc, lines) or None)
            return
        hits = validate_data_text(text, schema, "$", schema_path)
        if doc == self.layout["registry"]:
            hits += registry_status_hits(text)
        self.record(doc, "p-contract-shape", f"{len(hits)} violations", "0", hits)

    def round_advisories(self, doc: str, lines: list[str]) -> list[str]:
        """The low notes of the chained lines of the round record."""
        if doc != self.round_record_file:
            return []
        return [a for line in lines if isinstance(e := parse_ledger_line(line), dict)
                and "prev" in e for a in round_line_advisories(e)]

    def ledger_hits(self, doc: str, lines: list[str]) -> list[str]:
        """The chain of an append-only ledger and, for the round record, the
        rules of its chained lines (v0.6.0). Applies to the round record and
        the state ledger of the notes; other JSONL documents have no chain."""
        ledgers = (self.round_record_file, self.layout["artifacts"]["notes-status"],
                   self.layout["artifacts"].get("owner-decisions", OWNER_DECISIONS_FILE))
        if doc not in ledgers:
            return []
        entries = [parse_ledger_line(line) for line in lines]
        # A ledger the canon does not list starts its chain where its first
        # chained line is (the chain is opt-in there).
        hits = chain_hits(lines, entries, self.canon.chained_ledgers.get(doc, len(lines)))
        if doc == self.round_record_file:
            for n, entry in enumerate(entries, 1):
                if isinstance(entry, dict) and "prev" in entry:
                    hits += [f"line {n}: {hit}"
                             for hit in round_line_hits(entry, self.current_rubric_digest)]
        return hits

    def check_schema_census(self, doc: str, text: str) -> None:
        """Check the complete schema and the contract version it declares."""
        try:
            schema = json.loads(text)
        except json.JSONDecodeError as exc:
            self.record(doc, "p-contract-shape", "1 broken", "0 broken",
                        [f"schema is not valid JSON ({exc.msg})"])
            return
        result = schema_engine.check_metaschema(schema)
        hits = [f"metaschema {error}" for error in result.metaschema_errors]
        declared = schema.get(CONTRACT_VERSION_KEY) if isinstance(schema, dict) else None
        if declared not in SUPPORTED_CONTRACT_VERSIONS:
            hits.append(f"the contract declares {CONTRACT_VERSION_KEY} {declared!r}; this "
                        f"validator reads contract versions {sorted(SUPPORTED_CONTRACT_VERSIONS)}")
        self.record(doc, "p-contract-shape",
                    f"{len(schema_keyword_set(schema))} keywords, "
                    f"{len(result.metaschema_errors)} metaschema violations",
                    "0 metaschema violations", hits)

    def check_notes(self) -> None:
        """p-notes: the note ledger passed with --notes, and the state
        ledger of its notes (v0.5.0) at the layout key notes-status."""
        status_file = self.layout["artifacts"]["notes-status"]
        if self.notes_file is None:
            # Since v0.3.1: the gate stays visible without --notes — a
            # pending with its reason, never a row that quietly disappears.
            self.pending("open-notes", "p-notes",
                         "not measured (notes not supplied; the note ledger "
                         "was not measured)", "0 invalid")
            self.pending(status_file, "p-notes", "not measured (notes not supplied; the "
                         "state of the notes needs the ledger)", "every note tracked")
            return
        rel = Path(os.path.relpath(self.notes_file.resolve(), self.folder)).as_posix()
        count, hits = note_contract_hits(self.notes_file, set(self.artifacts))
        if not rel.startswith(FROZEN_LEDGER_PREFIX):
            # v0.6.0: evidence that names a file has to resolve; the frozen
            # ledger keeps the names of its time (exempt by design).
            hits += evidence_hits(self.notes_file, self.folder)
        self.record(rel, "p-notes", f"{count} notes, {len(hits)} invalid", "0 invalid", hits,
                    target="open-notes")
        self.check_notes_status(status_file, count)

    def check_notes_status(self, status_file: str, note_count: int) -> None:
        path = self.folder / status_file
        if not path.is_file():
            self.pending(status_file, "p-notes", f"not measured (no state ledger at "
                         f"'{status_file}'; the layout key artifacts.notes-status points "
                         "there)", "every note tracked")
            return
        text = read(path)
        counts, hits = notes_status_hits(text, note_count)
        rules, advisory = self.state_rules(latest_status_lines(text))
        hits += rules
        magnitude = ", ".join(f"{n} {status}" for status, n in counts.items()) + \
            f"; {len(hits)} invalid" + (f", {len(advisory)} advisory" if advisory else "")
        severity = "blocking" if any(h.startswith(UNPROTECTED) for h in rules) else "high"
        self.record(status_file, "p-notes", magnitude, "every note tracked, 0 invalid", hits,
                    severity=severity, target="open-notes", advisory=advisory)

    def state_context(self) -> StateContext:
        """The gates, the brief's non-negotiables, the notes the owner's
        decisions cover, the versions of the round record and the severity
        of each note of the ledger passed with --notes."""
        def lines(key: str, default: str) -> list[dict]:
            path = self.folder / self.layout["artifacts"].get(key, default)
            text = read(path) if path.is_file() else ""
            return [e for e in (parse_ledger_line(x) for x in text.splitlines() if x.strip())
                    if isinstance(e, dict)]
        brief = self.folder / self.layout["artifacts"].get("brief", BRIEF_FILE)
        brief_text = section(read(brief), r"^Non-negotiables$", 2) if brief.is_file() else ""
        # The last line of each decision is its state (rework of v0.6.0): a
        # decision reopened later used to keep covering its notes.
        last = {e.get("name"): e for e in lines("owner-decisions", OWNER_DECISIONS_FILE)}
        decided = {name for name, e in last.items() if isinstance(name, str) and name.strip()
                   and e.get("status") == DECIDED}
        covered = {ref for name in decided for ref in last[name].get("covers", [])}
        versions = [v for e in lines("round-record", ROUND_RECORD_FILE)
                    if (v := version_key(e.get("method_version"))) is not None]
        notes = json.loads(read(self.notes_file)) if self.notes_file else []
        severities = {f"notes:{i}": n.get("severity") for i, n in enumerate(notes, 1)
                      if isinstance(n, dict)}
        line_severities, affected = status_history(lines("notes-status", NOTES_STATUS_FILE))
        return StateContext(set(self.gate_rows), set(NON_NEGOTIABLE_ID.findall(brief_text)),
                            covered, versions, severities, decided, line_severities, affected)

    def state_rules(self, latest: dict[str, dict]) -> tuple[list[str], list[str]]:
        """The rules of the state of each note (v0.6.0): an escaped
        regression closes with a gate or a recorded reason not to make one;
        an open note older than NOTE_AGE_LIMIT_ROUNDS rounds is scheduled,
        disputed or closed; an open high or blocking note that affects a
        non-negotiable of the brief is blocking unless the owner decided it."""
        context = self.state_context()
        hits, advisory = [], []
        for ref, entry in sorted(latest.items()):
            hits += escape_hits(ref, entry, context)
            hits += affects_hits(ref, entry, context)
            advisory += age_advisories(ref, entry, context)
        return hits, advisory


class RecordGates:
    """The gates measured once per run: the frozen rubric and records, the declared artifacts and documents, and the sensitivity report.

    Every family records through the interface of CheckerCore: record() and
    pending() for a row, the layout, the canon, the artifacts and the gate
    table it loaded. The families share that state and nothing else.
    """

    def check_global(self) -> None:
        if self.rubric_hash_file is None or not self.rubric_hash_file.exists():
            self.pending(self.rubric_doc(), "p-frozen-rubric", "rubric not frozen yet", "equal")
        else:
            recorded = read(self.rubric_hash_file).split()
            if not recorded:
                raise InputError(f"{self.rubric_hash_file.name} is empty")
            if recorded[0] == RUBRIC_UNFROZEN:
                # The placeholder a scaffolded cell ships: no pin yet.
                self.pending(self.rubric_doc(), "p-frozen-rubric", "rubric not frozen yet", "equal")
            else:
                current = self.current_rubric_digest()
                hits = [] if recorded[0] == current else ["the 'Rubric' section changed after being frozen"]
                self.record(self.rubric_doc(), "p-frozen-rubric", "equal" if not hits else "different", "equal",
                            hits, severity="blocking", target="review")
        self.check_frozen_records()
        self.check_brief_languages()
        self.check_declared_artifacts()
        self.check_declared_documents()
        self.check_sensitivity_report()
        self.check_notes()
        self.check_domain_results()

    def check_brief_languages(self) -> None:
        """The dates of a language the brief declares and p-anonymity cannot
        read (rework of v0.6.0): no built-in month names and no row of the
        canon's 'Month names' table. Pending by name, never a pass."""
        brief = self.layout["artifacts"].get("brief", BRIEF_FILE)
        path = self.folder / brief
        declared = brief_languages(read(path)) if path.is_file() else []
        unread = [code for code in declared if code not in BUILTIN_MONTHS
                  and code not in self.canon.anonymity.month_names]
        if unread:
            # Closing pass of v0.6.0: under a name of its own, which
            # --allow-pending does not accept: accepting p-anonymity covers
            # the forbidden list the material does not distribute, not a
            # language the cell declared and gave no month names.
            self.pending(brief, LANGUAGE_GATE, f"dates in {', '.join(unread)} not measured (no "
                         "month names: add the language to the canon's table 'Month names')", "0")

    def check_frozen_records(self) -> None:
        """The records the canon freezes (v0.6.0): the review's report and
        notes, the replies and the history of the lessons, each pinned by
        sha256 under p-frozen-rubric, so a verdict or a note rewritten
        unannounced is blocking. Like the chain, it detects an edit nobody
        announced, not whoever controls the whole tree."""
        for doc, (digest, upto) in sorted(self.canon.frozen_files.items()):
            path = self.folder / doc
            part = frozen_part(read(path), upto) if path.is_file() else None
            same = part is not None and sha256_text(part) == digest
            self.record(doc, "p-frozen-rubric", "equal" if same else "different", "equal",
                        [] if same else [f"the frozen record `{doc}` changed (or its heading "
                                         "is gone) since the canon pinned it"],
                        severity="blocking", target="review")

    def check_declared_artifacts(self) -> None:
        """Since v0.3.0: an artifact declared in the table whose files
        match nothing is never silently unmeasured — a real artifact (not
        'proposed') is blocking; a proposed one is pending with its reason.
        A JSON artifact declared with no paths at all is also visible
        (since v0.3.1): a pending that says so, never a silent skip."""
        for name in sorted(self.artifacts):
            artifact = self.artifacts[name]
            if not artifact.files:
                self.pending(name, "p-declared",
                             "declared without paths; no files to measure",
                             "at least one path")
                continue
            # v0.6.0: every literal path has to exist (a glob, at least one
            # file); deleting one of two literal files used to pass.
            missing = [p for p in artifact.files if not self.resolve([p])]
            if not missing:
                continue
            joined = ", ".join(missing)
            if artifact.proposed:
                self.pending(joined, "p-declared", "proposed, not yet produced", "exists")
            else:
                self.record(joined, "p-declared", "missing", "exists",
                            [f"declared artifact missing: {joined}"],
                            severity="blocking", target=name)

    def check_declared_documents(self) -> None:
        """The map's completeness (v0.6.0): every Markdown document of the
        folder belongs to an artifact or to the canon's list of documents
        outside the artifact table; no file belongs to two artifacts; every
        document of the 'Size ranges' table is declared by an artifact. The map
        moved to the artifact table in v0.5.0 with none of these checked, so
        a repointed file left a document outside every gate, green."""
        owners: dict[str, list[str]] = {}
        for name in sorted(self.artifacts):
            for path in self.files_of(name):
                owners.setdefault(path, []).append(name)
        hits = [f"document `{doc}` belongs to no artifact and is not declared outside the "
                "artifact table" for doc in self.undeclared_documents(owners)]
        hits += [f"`{path}` belongs to {len(arts)} artifacts ({', '.join(arts)})"
                 for path, arts in sorted(owners.items()) if len(arts) > 1]
        declared = [p for art in self.artifacts.values() for p in art.files]
        hits += [f"the size range of `{doc}` names a document no artifact declares"
                 for doc in sorted(self.size_ranges)
                 if not any(fnmatch.fnmatchcase(doc, p) for p in declared)]
        self.current_artifact = "artifacts"
        self.record(self.artifacts_file, "p-declared",
                    f"{len(owners)} files in {len(self.artifacts)} artifacts, {len(hits)} "
                    "unmapped, shared or unmeasured", "0", hits, target="artifacts")

    def undeclared_documents(self, owners: dict[str, list[str]]) -> list[str]:
        """The Markdown documents of the folder (hidden folders excepted) no
        artifact declares and the canon does not list as outside the table."""
        patterns = list(self.canon.exempt_documents)
        prefixes = tuple(pattern for pattern in patterns if pattern.endswith("/"))
        exempt = set(self.resolve([pattern for pattern in patterns
                                   if not pattern.endswith("/")]))
        found = (p.relative_to(self.folder).as_posix() for p in self.folder.rglob("*.md"))
        return sorted(doc for doc in found if doc not in owners and doc not in exempt
                      and not any(doc.startswith(prefix) for prefix in prefixes)
                      and not any(part.startswith(".") for part in doc.split("/")))

    def rubric_doc(self) -> str:
        """The document the frozen-rubric gate reports against: the cell's
        rubric file when the layout names one, else the gates file."""
        return self.rubric_file if self.rubric_file is not None else self.gates_file

    def current_rubric_digest(self) -> str:
        """The sha256 of the rubric as this run resolves it (same rule as
        rubric_digest, reusing the gates text already read)."""
        if self.rubric_file is not None:
            return hashlib.sha256(read(self.folder / self.rubric_file).encode("utf-8")).hexdigest()
        return rubric_hash(self.gates_text, self.gates_file)

    def check_sensitivity_report(self) -> None:
        # The path comes from the layout (v0.2.3): the hardcoded directory
        # assumption left p-sensitivity pending in every scaffolded cell
        # (medium finding of instance 004, the first real run of v0.2).
        sens = self.folder / self.sensitivity_file
        self.current_artifact = "instrument-validator"
        if not sens.exists():
            # v0.6.0: blocking, never pending: a pending could be accepted by
            # name, and deleting the evidence was cheaper than keeping it.
            self.record(self.sensitivity_file, "p-sensitivity", "no report", SENSITIVITY_LIMIT,
                        [f"no sensitivity report at '{self.sensitivity_file}' (the layout key "
                         "artifacts.sensitivity points there) — run sensitivity.py"],
                        severity="blocking")
            return
        content = read(sens)
        provenance = self.sensitivity_provenance_hits(content, sens)
        if provenance:
            self.record(self.sensitivity_file, "p-sensitivity", "provenance mismatch",
                        SENSITIVITY_LIMIT, provenance, severity="blocking")
            return
        m = re.search(r"Caught (\d+) of (\d+)\.", content)
        if not m:
            raise InputError(f"{self.sensitivity_file} has no line 'Caught X of Y.'")
        self.record_sensitivity(content, int(m.group(2)) - int(m.group(1)), m.group(2))

    def record_sensitivity(self, content: str, missed: int, total: str) -> None:
        """The row of p-sensitivity for a report whose provenance holds:
        coverage by gate and by (document, gate) pair, misses and noise."""
        covered, assigned, uncovered = self.sensitivity_coverage(content)
        noisy, pairs, pair_total = sensitivity_specificity(content)
        percent = 100 * pairs // pair_total if pair_total else 0
        magnitude = (f"{covered} of {assigned} gates covered, {pairs} of {pair_total} pairs "
                     f"({percent} %), {missed} missed of {total}, {noisy} noisy")
        hits = ([f"{missed} perturbations missed"] if missed else []) + \
            ([f"{noisy} perturbations noisy (another row changed its result)"] if noisy else [])
        reasons = ([f"gates without a perturbation: {', '.join(f'`{g}`' for g in uncovered)}"]
                   if uncovered else [])
        if percent < PAIR_COVERAGE_MINIMUM_PERCENT:
            reasons.append(f"fewer than {PAIR_COVERAGE_MINIMUM_PERCENT} % of the (document, "
                           "gate) pairs perturbed")
        # Closing pass of v0.6.0: the synthetic name applies only to a report
        # that would otherwise pass; it used to skip the floor of the pairs.
        synthetic = self.synthetic_priors(content)
        if synthetic and not hits and not reasons:
            self.record_synthetic(magnitude, synthetic)
            return
        if not hits and reasons:
            # Not measured by the report: pending with the reason, never a pass.
            self.pending(self.sensitivity_file, "p-sensitivity",
                         f"not measured ({magnitude}; {'; '.join(reasons)})", SENSITIVITY_LIMIT)
            return
        self.record(self.sensitivity_file, "p-sensitivity", magnitude, SENSITIVITY_LIMIT, hits)

    def synthetic_priors(self, content: str) -> list[str]:
        """The priors a report was made with whose document is not the one
        the registry pins: synthetic (v0.6.0, rework)."""
        pins = {inst.get("id"): inst.get("sha256") for inst in (self.registry or {}).get("instances", [])
                if isinstance(inst, dict)}
        return sorted(m.group(1) for m in SENSITIVITY_CASE_LINE.finditer(content)
                      if m.group(1) and pins.get(m.group(1)) != m.group(2))

    def record_synthetic(self, magnitude: str, synthetic: list[str]) -> None:
        """A report made with a synthetic prior: refused when the run has the
        owner's document of that prior (the published report is made with
        it); otherwise pending under its own name, accepted only explicitly
        (--allow-pending p-sensitivity-synthetic), never a pass. It shows the
        gates react; it does not show the owner's document holds the facts,
        nor that the instrument reads that document's format."""
        owned = [pid for pid in synthetic if pid in self.case_docs]
        if owned:
            self.record(self.sensitivity_file, SENSITIVITY_GATE, magnitude, SENSITIVITY_LIMIT,
                        [f"the report was made with a synthetic {', '.join(owned)} while its "
                         "document was passed: regenerate it with the document"],
                        severity="blocking")
            return
        self.pending(self.sensitivity_file, SYNTHETIC_GATE,
                     f"not measured against the owner's document ({magnitude}; synthetic prior: "
                     f"{', '.join(synthetic)})", SENSITIVITY_LIMIT)

    def sensitivity_coverage(self, content: str) -> tuple[int, int, list[str]]:
        """Since v0.5.0: one perturbation and four assigned
        gates gave '0 missed of 1' and passed. The gates the artifact table
        assigns (but this gate and the measurements m-*) are compared with
        the expected gates of the report's rows. Returns the number covered,
        the number assigned and the assigned gates without a perturbation."""
        # A domain gate's sensitivity is the cell's own (its mutants): the
        # sensitivity test perturbs documents (v0.6.0).
        assigned = sorted(gate for gate in self.gate_map
                          if gate != SENSITIVITY_GATE and not gate.startswith(MEASUREMENT_PREFIX)
                          and not DOMAIN_GATE.fullmatch(gate))
        perturbed = set(SENSITIVITY_ROW_GATE.findall(content))
        uncovered = [gate for gate in assigned if gate not in perturbed]
        return len(assigned) - len(uncovered), len(assigned), uncovered

    def sensitivity_provenance_hits(self, content: str, sens: Path) -> list[str]:
        """Since v0.3.0: a report that says 'Caught 14 of 14.' proves
        nothing unless this instrument and this perturbation set produced it.
        The header records the sha256 of the validator that ran, the sha256
        of the gate section and of the canon (since v0.5.0) and the ids and
        count of the perturbations; any divergence is blocking, and so is a
        table whose rows do not add up to its 'Caught' line."""
        sha_m = SENSITIVITY_SHA_LINE.search(content)
        set_m = SENSITIVITY_SET_LINE.search(content)
        if sha_m is None or set_m is None:
            return ["the sensitivity report carries no provenance header; it was "
                    "not produced by this instrument — re-run sensitivity.py"]
        # v0.6.0: the running validator and the one next to the report both
        # have to be the one that made it; the neighbor alone let an edited
        # copy run against an old report.
        running = Path(__file__).resolve()
        neighbor = sens.parent / "validator.py"
        for path in (running, neighbor) if neighbor.exists() else (running,):
            if sha_m.group(1) != sha256_text(read(path)):
                return ["the sensitivity report was produced by a different "
                        f"validator (sha256 mismatch with {path.name} "
                        f"{'running' if path == running else 'next to the report'}) "
                        "— re-run sensitivity.py"]
        if not SENSITIVITY_CASE_LINE.search(content):
            return ["the sensitivity report records no case document ('case sha256:'; a report "
                    "from before the rework of v0.6.0) — re-run sensitivity.py"]
        if not SENSITIVITY_NOISY_LINE.search(content) or not SENSITIVITY_PAIRS_LINE.search(content):
            return ["the sensitivity report records no specificity or pair coverage (a "
                    "report from before v0.6.0) — re-run sensitivity.py"]
        return (self.input_digest_hits(content) or self.attestation_hits(content, sha_m.group(1))
                or self.perturbation_set_hits(set_m)
                or sensitivity_row_hits(content, int(set_m.group(1))))

    def attestation_hits(self, content: str, validator_sha: str) -> list[str]:
        """Each prior document this run has and the report says it was made
        with (its case line holds the pin) needs the report's attestation of
        it to match the one recomputed from the document (closing pass of
        v0.6.0): a case line copied from the registry by hand has none that
        matches. Without the document, nothing is compared here."""
        pins = {inst.get("id"): inst.get("sha256") for inst in (self.registry or {}).get("instances", [])
                if isinstance(inst, dict)}
        cases = {m.group(1): m.group(2) for m in SENSITIVITY_CASE_LINE.finditer(content) if m.group(1)}
        attested = {m.group(1): m.group(2) for m in SENSITIVITY_ATTESTATION_LINE.finditer(content)}
        digests = provenance_inputs(self.folder, self.layout)
        return [f"the report's attestation of {pid} does not match the document passed: it was "
                "not made with that document over these inputs (a case line written by hand?) "
                "— re-run sensitivity.py with the document"
                for pid, text in sorted(self.case_texts_by_id.items())
                if cases.get(pid) == pins.get(pid)
                and attested.get(pid) != case_attestation(text, digests, validator_sha)]

    def input_digest_hits(self, content: str) -> list[str]:
        """The gate section and the canon the report was made against."""
        current = provenance_inputs(self.folder, self.layout)
        hits = []
        for name, pattern in SENSITIVITY_INPUT_LINES.items():
            m = pattern.search(content)
            if m is None:
                hits.append(f"the sensitivity report records no sha256 of the {name} (a "
                            "report from before v0.5.0) — re-run sensitivity.py")
            elif m.group(1) != current[name]:
                hits.append(f"the {name} changed since the sensitivity report was made "
                            "(sha256 mismatch): what the gates measure is not what was "
                            "perturbed — re-run sensitivity.py")
        return hits

    def perturbation_set_hits(self, set_m: re.Match[str]) -> list[str]:
        count = int(set_m.group(1))
        ids = {part.strip() for part in set_m.group(2).split(",")}
        expected = {pert.name for pert in self.perturbation_set()}
        if count != len(expected):
            return [f"the report names {count} perturbations, the instrument "
                    f"runs {len(expected)} — re-run sensitivity.py"]
        if ids != expected:
            missing = ", ".join(sorted(expected - ids))
            extra = ", ".join(sorted(ids - expected))
            return [f"the report names a different perturbation set "
                    f"(missing: {missing or '—'}; unknown: {extra or '—'}) "
                    "— re-run sensitivity.py"]
        return []

    def perturbation_set(self) -> list:
        """The perturbations of this production, from the one module that
        holds them (perturbation_set.py, since v0.6.0; the validator used to
        import the sensitivity script, which imports the validator): the
        cell's data file the layout key artifacts.perturbations names, or
        the corpus set. A missing module is a tool failure, never a traceback."""
        try:
            import perturbation_set
        except ImportError as exc:
            raise InputError("p-sensitivity needs perturbation_set.py next to validator.py, "
                             f"which holds the perturbation set ({exc})") from exc
        try:
            return list(perturbation_set.select(self.folder, self.layout))
        except perturbation_set.PerturbationDataError as exc:
            raise InputError(str(exc)) from exc


class DomainGates:
    """The gates of the target's domain, read from the result files the cell's code writes.

    Every family records through the interface of CheckerCore: record() and
    pending() for a row, the layout, the canon, the artifacts and the gate
    table it loaded. The families share that state and nothing else.
    """

    def check_domain_results(self) -> None:
        """The gates of the target's domain (v0.6.0): each 'd-<name>' row of
        the gate table is read from the result file the cell's code wrote
        (layout key 'domain-results'); a declared gate with no result is
        pending, never a pass, and a result for an undeclared gate is a tool
        failure."""
        declared = sorted(g for g in self.gate_rows if DOMAIN_GATE.fullmatch(g))
        seen: set[str] = set()
        for rel in self.resolve(self.layout.get("domain-results", [])):
            result = load_domain_result(self.folder / rel, rel)
            gate = result["gate"]
            if gate not in declared:
                raise InputError(f"domain result {rel} is for '{gate}', which the gate table "
                                 "does not declare")
            if gate in seen:
                raise InputError(f"duplicate domain result for gate '{gate}'")
            seen.add(gate)
            self.domain_result_modes[rel] = ("structured-v2" if result.get("format_version") == "2"
                                             else "legacy-textual")
            hits = self.domain_result_hits(gate, result)
            severity = "blocking" if hits else self.row_severity(gate)
            if not hits and result["result"] == "fail":
                hits = [f"{result['magnitude']} against the limit {result['limit']}"]
            self.current_artifact = rel
            self.record(rel, gate, result["magnitude"], result["limit"], hits, severity=severity)
        for gate in declared:
            if gate not in seen:
                self.pending(self.gates_file, gate, "not measured (no domain result for this "
                             "gate under the layout key domain-results)", "a result file")

    def domain_assertions(self, gate: str) -> tuple[str, tuple]:
        """Load one v2 gate's external assertions; a malformed config is exit 2."""
        try:
            import domain_results as dr
        except ImportError as exc:
            raise InputError("structured domain results need domain_results.py next to validator.py") from exc
        relative = self.layout.get("domain-assertions")
        if not relative:
            raise InputError(f"structured domain result for {gate} has no layout domain-assertions")
        try:
            payload = dr.strict_json_loads(read(self.folder / relative))
            config = dr.load_assertion_config(payload)
        except dr.DomainResultError as exc:
            raise InputError(f"domain assertions {relative}: {exc}") from exc
        if gate not in config:
            raise InputError(f"domain assertions {relative}: no assertions for gate {gate}")
        return relative, config[gate]

    def domain_result_hits(self, gate: str, result: dict) -> list[str]:
        """Check freshness and the version's own measurement contradiction rules."""
        structured = result.get("format_version") == "2"
        assertion_file = ""
        assertions = ()
        if structured:
            assertion_file, assertions = self.domain_assertions(gate)
        hits = stale_input_hits(self.folder, result) or (
            [] if result["inputs"] else ["the result names no input it measured"])
        measured = {posixpath.normpath(item["path"]) for item in result["inputs"]}
        files = sorted({path for art in self.gate_map.get(gate, []) if art in self.artifacts
                        for path in self.resolve(self.artifacts[art].files)})
        if structured:
            files.append(assertion_file)
        hits += [f"the result does not measure `{path}`, a file of the artifacts of its gate row"
                 for path in files if posixpath.normpath(path) not in measured]
        if not structured:
            return hits + contradiction_hits(result)
        if hits:
            return hits
        try:
            import domain_results as dr
            return dr.structured_result_hits(result, assertions)
        except dr.DomainResultError as exc:
            raise InputError(f"structured domain result for {gate}: {exc}") from exc

    def row_severity(self, gate: str) -> str:
        """The severity a failing domain gate carries: the optional Severity
        column of its row, else high. Since the rework of v0.6.0 a column
        below high counts only for a gate a decided owner decision covers: a
        failed identity of results used to become a low note."""
        i_sev = column_if_present(self.gate_table, "Severity")
        row = self.gate_rows.get(gate, [])
        value = clean_cell(row[i_sev]).lower() if i_sev is not None and i_sev < len(row) else ""
        if value not in VALID_SEVERITIES:
            return "high"
        if SEVERITY_RANK[value] < SEVERITY_RANK["high"] and gate not in self.state_context().covered:
            return "high"
        return value


class CheckerCore:
    """The state of one run and the interface every family of gates uses: the
    inputs it loaded, record() and pending() for a row, run() and the report.
    """

    def __init__(self, folder: Path, case_texts: list[str] | None, forbidden: list[str] | None,
                 rubric_hash_file: Path | None, notes_file: Path | None,
                 layout: dict | None = None, registry: dict | None = None) -> None:
        self.folder = folder
        self.load_cases(case_texts or [], registry)
        self.forbidden = forbidden
        self.rubric_hash_file = rubric_hash_file
        self.notes_file = notes_file
        self.layout = layout if layout is not None else dict(DEFAULT_LAYOUT)
        self.external_roots = layout_external_roots(folder, self.layout)
        self.configure_control_paths()
        self.parser = layout_parser(self.layout)
        check_parser_extension(self.parser, self.layout)
        self.experiments_file = self.layout["artifacts"]["experiments"]
        self.registry = registry
        self.load_controls()
        self.load_gates()
        self.roles = {role_name(p) for p in (folder / self.roles_dir).glob("*.md")}
        self.measurements: list[Measurement] = []
        self.notes: list[Note] = []
        self.domain_result_modes: dict[str, str] = {}
        self.current_artifact = ""
        self.cited_prior_ids: set[str] = set()
        self.handlers: dict[str, Callable[[str, str], None]] = {
            "p-terms": self.check_terms, "p-canon-link": self.check_canon_link,
            "p-anonymity": self.check_anonymity, "p-form": self.check_form,
            "p-size": self.check_size, "p-table": self.check_table,
            "p-sections": self.check_sections, "p-card": self.check_card,
            "p-limit": self.check_limit, "p-references": self.check_references,
            "p-prior": self.check_prior, "p-prior-mark": self.check_prior_mark,
            "p-prior-pin": self.check_prior_pin,
            "p-contract-shape": self.check_contract_shape,
            "p-recipe": self.check_recipe, "p-components": self.check_components,
            "p-efficacy-mark": self.check_efficacy_mark,
        }
        # Measured once, in check_global; the determinism measurement of the
        # instrument is rendered by main(), which needs two runs to say it.
        self.global_gates = set(GLOBAL_GATES)

    def configure_control_paths(self) -> None:
        """Resolve every control-document path through the layout exactly once."""
        self.canon_file = self.layout["artifacts"]["canon"]
        self.artifacts_file = self.layout["artifacts"]["artifacts"]
        self.gates_file = self.layout["artifacts"]["gates-and-rubric"]
        self.roles_dir = self.layout["artifacts"]["roles-dir"]
        self.sensitivity_file = self.layout["artifacts"]["sensitivity"]
        # A cell names a dedicated rubric; the corpus falls back to the gates file.
        self.rubric_file = self.layout["artifacts"].get("rubric")

    @property
    def lessons_file(self) -> str:
        """The lessons file a [lessons:<title>] label resolves in (v0.6.0)."""
        return self.layout["artifacts"].get("lessons", LESSONS_FILE)

    @property
    def round_record_file(self) -> str:
        """The round record, whose chained lines have rules (v0.6.0)."""
        return self.layout["artifacts"].get("round-record", ROUND_RECORD_FILE)

    def load_cases(self, case_texts: list[str], registry: dict | None) -> None:
        """Identify each --case document by its sha256 against the registry
        (v0.4.0): digest -> executed instance id. The pin compares
        the digests passed with the ones recorded; the number check of a
        [prior:<id>] unit reads the document identified as <id>, in the
        number format its registry entry declares."""
        self.cases_given = bool(case_texts)
        self.case_digests = {hashlib.sha256(text.encode("utf-8")).hexdigest()
                             for text in case_texts}
        executed = {inst.get("sha256"): inst for inst in (registry or {}).get("instances", [])
                    if inst.get("status") == "executed"}
        self.case_docs: dict[str, CaseDocument] = {}
        self.case_texts_by_id: dict[str, str] = {}
        for text in case_texts:
            inst = executed.get(hashlib.sha256(text.encode("utf-8")).hexdigest())
            if inst is not None:
                self.case_texts_by_id[inst["id"]] = text
                number_format = inst.get("number_format")
                fmt = number_format if number_format in NUMBER_FORMATS else None
                self.case_docs[inst["id"]] = case_document(text, fmt)

    def load_controls(self) -> None:
        """The canon and the artifact list, through the layout's parser."""
        self.canon, self.artifacts = load_control_documents(self.folder, self.layout)
        if self.canon_file in self.canon.accepted_paths:
            # Rework of v0.6.0: the canon declares the valve; accepting its
            # own paths would let it pass what it is the judge of.
            raise InputError("canon: the table of accepted paths names the canon itself; "
                             "its own paths are never accepted")

    def load_gates(self) -> None:
        """The gate rows and the size ranges of the gates file, and the gate
        map of the artifact list (the one source, v0.5.0)."""
        gates_text = read(self.folder / self.gates_file)
        self.gates_text = gates_text
        tables = gate_tables(gates_text)
        if not tables:
            raise InputError(f"{self.gates_file}: gate table not found")
        self.gate_table = merged_gate_table(tables, self.gates_file)
        ids = [clean_cell(r[0]) for r in self.gate_table[1:]]
        repeated = sorted({gate for gate in ids if ids.count(gate) > 1})
        if repeated:
            # v0.6.0: a second row of a gate used to measure it twice, with
            # whichever limit, in silence.
            raise InputError(f"{self.gates_file}: the gate table has more than one row for "
                             f"{', '.join(repeated)}; one row per gate")
        self.gate_rows = {clean_cell(r[0]): r for r in self.gate_table[1:]}
        self.gate_map = declared_gate_map(self.artifacts)
        for gate in sorted(set(self.gate_rows) | set(self.gate_map)):
            if (gate not in (*BUILTIN_GATES, *GLOBAL_GATES) and not DOMAIN_GATE.fullmatch(gate)
                    and not PLACEHOLDER.fullmatch(gate)):
                raise InputError(unimplemented_gate_message(gate))
        size_table = first_table(section(gates_text, r"^Size ranges$", 3))
        try:
            self.size_ranges = {clean_cell(r[0]): (int(r[1]), int(r[2])) for r in size_table[1:]}
        except (ValueError, IndexError) as exc:
            raise InputError(f"{self.gates_file}: invalid size range row ({exc})") from exc

    def row_number(self, gate: str, cell: str, pattern: re.Pattern[str]) -> int | None:
        """A number a gate's own row declares (v0.5.0): the minimum words of a
        justification, the minimum steps of a recipe. None when the gate has
        no row or the row does not state it: the gate is then not measured."""
        row = self.gate_rows.get(gate)
        if row is None:
            return None
        i_cell = column(self.gate_table, cell)
        m = pattern.search(cell_at(row, i_cell, f"{self.gates_file}: the row of {gate}"))
        return int(m.group(1)) if m else None

    def resolve(self, patterns: list[str]) -> list[str]:
        """Resolve this cell's declared paths with its one computed root policy."""
        return resolve_patterns(self.folder, patterns, self.external_roots,
                                self.layout.get("version-label"))

    def files_of(self, artifact: str) -> list[str]:
        return self.resolve(self.artifacts[artifact].files)

    def record(self, doc: str, gate: str, magnitude: str, limit: str, hits: list[str],
               severity: str = "high", target: str | None = None,
               advisory: list[str] | None = None) -> None:
        """One measurement; every hit is a note of the severity given and
        fails the row. An advisory is a low note that does not (v0.6.0)."""
        self.measurements.append(Measurement(doc, gate, magnitude, limit, not hits))
        for hit in (advisory or [])[:MAX_NOTES_PER_GATE]:
            self.notes.append(Note(target or self.current_artifact, "low", f"{gate}: {hit}", doc))
        for hit in hits[:MAX_NOTES_PER_GATE]:
            self.notes.append(Note(target or self.current_artifact, severity, f"{gate}: {hit}", doc))
        if len(hits) > MAX_NOTES_PER_GATE:
            self.notes.append(Note(target or self.current_artifact, severity,
                                   f"{gate}: {len(hits) - MAX_NOTES_PER_GATE} more notes omitted", doc))

    def pending(self, doc: str, gate: str, magnitude: str, limit: str) -> None:
        self.measurements.append(Measurement(doc, gate, magnitude, limit, None))

    def run(self) -> None:
        doc_gates: dict[str, list[tuple[str, str]]] = {}
        for gate, arts in self.gate_map.items():
            if DOMAIN_GATE.fullmatch(gate):
                continue  # read from its result file in check_global
            for art in arts:
                if art not in self.artifacts:
                    continue
                for doc in self.files_of(art):
                    doc_gates.setdefault(doc, []).append((gate, art))
        # The pin gate is self-collecting: the ids it has to pin are the
        # [prior:<id>] labels cited in the documents that carry p-prior,
        # whichever order the gates run in.
        for doc, pairs in doc_gates.items():
            if any(gate == "p-prior" for gate, _ in pairs):
                self.cited_prior_ids |= set(prior_ids(read(self.folder / doc)))
        if not doc_gates:
            # Since v0.3.0: a run that measures no documents is green
            # for nothing; a scaffolded cell fails here until it has real
            # artifacts ("files of the empty template match no file").
            self.notes.append(Note("artifacts", "blocking",
                                   "no documents were measured; a production with "
                                   "no documents is not green", self.artifacts_file))
        for doc in sorted(doc_gates):
            text = read(self.folder / doc)
            for gate, art in sorted(doc_gates[doc]):
                self.current_artifact = art
                self.check(doc, gate, text)
        check_pilot_manifest_aggregate(self)
        self.check_global()
        self.check_limit_column()

    def check(self, doc: str, gate: str, text: str) -> None:
        if gate in self.global_gates:
            return
        handler = self.handlers.get(gate)
        if handler is None:
            raise InputError(unimplemented_gate_message(gate))
        handler(doc, text)

    def pending_empty(self, doc: str, gate: str, canon_list: str, limit: str) -> None:
        """Since v0.5.0: a gate whose object is a list of the canon, with the
        list empty, measured nothing; it is pending with the reason, never a
        pass of 0 of 0 (the scaffold ships every such list empty)."""
        self.pending(doc, gate, f"not measured (the canon's '{canon_list}' list is empty)", limit)

    def amend(self, doc: str, gate: str, hits: list[str]) -> None:
        """Add hits to the row of a gate on a document, failing it; a document
        with no such row gets one."""
        for k, m in enumerate(self.measurements):
            if m.document == doc and m.gate == gate:
                total = int(m.magnitude) + len(hits) if m.magnitude.isdigit() else len(hits)
                self.measurements[k] = Measurement(doc, gate, str(total), m.limit, False)
                break
        else:
            self.measurements.append(Measurement(doc, gate, str(len(hits)), "0", False))
        target = next((name for name in sorted(self.artifacts) if doc in self.files_of(name)), doc)
        self.notes += [Note(target, "high", f"{gate}: {hit}", doc) for hit in hits]

    def pending_by_gate(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for m in self.measurements:
            if m.passed is None:
                counts[m.gate] = counts.get(m.gate, 0) + 1
        return dict(sorted(counts.items()))

    def unaccepted_pending(self, allowed: frozenset[str]) -> dict[str, int]:
        """Since v0.5.0: the pending gates the caller did not accept with
        --allow-pending; any of them makes the exit 4, never 0."""
        return {gate: n for gate, n in self.pending_by_gate().items() if gate not in allowed}

    def pending_lines(self, allowed: frozenset[str]) -> list[str]:
        def listing(counts: dict[str, int]) -> str:
            return ", ".join(f"`{g}` ({n} {'row' if n == 1 else 'rows'})"
                             for g, n in counts.items()) or "none"
        accepted = {g: n for g, n in self.pending_by_gate().items() if g in allowed}
        unaccepted = self.unaccepted_pending(allowed)
        lines = ["", f"Pending accepted by the caller (--allow-pending): {listing(accepted)}.",
                 f"Pending not accepted: {listing(unaccepted)}"
                 + ("; the run exits 4 unless a note exits 1." if unaccepted else ".")]
        idle = sorted(allowed - set(accepted))
        if idle:
            # v0.6.0: an accepted gate with nothing pending is said, so the
            # caller sees that the acceptance covered nothing.
            lines.append("Accepted but not pending: " + ", ".join(f"`{g}`" for g in idle) + ".")
        return lines

    def domain_compatibility_lines(self) -> list[str]:
        """Identify the semantics applied to each accepted domain result."""
        lines = ["", "## Domain result compatibility", ""]
        if not self.domain_result_modes:
            lines.append("No domain results.")
        else:
            lines += [f"- `{rel}`: {mode}" for rel, mode in sorted(self.domain_result_modes.items())]
        return lines

    def report(self, allowed: frozenset[str] = frozenset()) -> str:
        report_file = self.layout["artifacts"].get("report", REPORT_FILE)
        lines = ["# Validator report", "",
                 f"Generated by `{validator_path_of(report_file)}`. Deterministic: no date, "
                 "relative paths,",
                 "sorted by document and gate. The prior method document and the list of forbidden",
                 "identifiers are passed as arguments and are not quoted here. A pending gate was not",
                 "measured, because its input was not provided; it is neither a pass nor a fail.", "",
                 "## Measurements", "",
                 "| Document | Gate | Magnitude | Limit | Result |",
                 "| --- | --- | --- | --- | --- |"]
        for m in sorted(self.measurements, key=lambda m: (m.document, m.gate)):
            result = "pending" if m.passed is None else ("pass" if m.passed else "fail")
            lines.append(f"| `{m.document}` | `{m.gate}` | {m.magnitude} | {m.limit} | {result} |")
        lines += self.pending_lines(allowed)
        lines += self.domain_compatibility_lines()
        lines += ["", "## Instrument measurement", "",
                  "`m-determinism` measures the instrument (this validator: two runs",
                  "on the same input produce the same report), not an artifact of the",
                  "corpus; it is a measurement, not a gate, and it is not measured",
                  "unless --determinism was passed.", "",
                  "| Measurement | Artifact | Magnitude | Expected | Result |",
                  "| --- | --- | --- | --- | --- |",
                  determinism_row("pending", "not measured (no --determinism flag)", report_file),
                  "", instrument_line()]
        counts = {s: sum(1 for n in self.notes if n.severity == s) for s in VALID_SEVERITIES}
        lines += ["", "## Notes", "",
                  "Count: " + ", ".join(f"{counts[s]} {s}" for s in reversed(VALID_SEVERITIES)) + ".", ""]
        if self.notes:
            lines += ["| Target | Severity | Text | Evidence |", "| --- | --- | --- | --- |"]
            for n in sorted(set(self.notes), key=Note.sort_key):
                lines.append(f"| `{n.target}` | {n.severity} | {n.text.replace('|', '/')} | `{n.evidence}` |")
        else:
            lines.append("No notes.")
        return "\n".join(lines) + "\n"

    def blocking(self) -> bool:
        return any(n.severity in BLOCKING for n in self.notes)


class Checker(FormGates, PriorGates, ContractGates, RecordGates, DomainGates,
              CheckerCore):
    """One run of the validator: the families of gates (v0.6.0: one class each,
    the methods of what was one class split for a maintainer who is not the
    author; 71 methods after the closing pass of v0.6.0), over the state and the
    interface of CheckerCore."""


# ---------------------------------------------------------------- self-test

class SelfTest:
    """Counts the checks so that the self-test reports how many it ran."""

    def __init__(self) -> None:
        self.count = 0

    def expect(self, condition: object, label: str) -> None:
        self.count += 1
        if not condition:
            raise SelfTestError(f"self-test case failed: {label}")


def self_test_terms_and_anonymity(t: SelfTest) -> None:
    """Execute the original terms_and_anonymity checks in order."""
    # p-terms: whole word, case-insensitive, outside code and link targets.
    t.expect(count_avoid_terms("a Pipeline here", ["pipeline"]) == [("pipeline", 1)], "avoid-word found")
    t.expect(count_avoid_terms("the `sprint` in code, [x](sprint.md) and a sprinter", ["sprint"]) == [],
             "avoid-word in code, link target or inside a longer word")
    t.expect(count_avoid_terms("two tickets", ["ticket"]) == [("ticket", 1)], "plural of an avoid-word")
    t.expect(count_avoid_terms("the ruler and the ruler\u00E9", ["ruler"]) == [("ruler", 1)],
             "accented letters are word characters")
    t.expect(split_alternatives("client / sponsor") == ["client", "sponsor"], "avoid cell alternatives")
    t.expect(split_alternatives("and/or") == ["and/or"], "a slash without spaces is not a separator")
    # p-anonymity.
    t.expect(anonymity_hits("see /etc/x/y", []) != [], "absolute path")
    t.expect(anonymity_hits("120 km/h, and/or, 1/255, ../01-principle.md, 03-roles/x.md", []) == [],
             "relative paths, units and fractions are not absolute paths")
    t.expect(anonymity_hits("v1 of 2027 and March 2027", []) == [], "a year alone is not a date")
    t.expect(anonymity_hits("made on 3 May", []) != [], "authoring date, day first")
    t.expect(anonymity_hits("written on May 3", []) != [], "authoring date, month first")
    # Sample dates are assembled at run time, so that the source itself carries no date.
    iso_sample, dmy_sample = "-".join(("2000", "01", "02")), "/".join(("02", "01", "2000"))
    t.expect(anonymity_hits(f"generated on {iso_sample}", []) != [], "authoring date, ISO")
    t.expect(anonymity_hits("decisions made on the brief", []) == [], "'made on' without a date")
    t.expect(anonymity_hits(f"on {dmy_sample}", []) != [], "day/month/year date")
    t.expect(anonymity_hits("built by acme-lab", ["acme-lab"]) != [], "forbidden identifier")
    t.expect(anonymity_hits("built by acme-labs", ["acme-lab"]) == [], "forbidden identifier is whole word")


def self_test_form_and_prior_numbers(t: SelfTest) -> None:
    """Execute the original form_and_prior_numbers checks in order."""
    # p-form.
    t.expect(form_hits("text <b>x</b>") != [], "HTML tag")
    t.expect(form_hits("a `<b>` in code and x \u2264 2 -> y") == [], "tag in code, arrows, comparisons")
    t.expect(form_hits("```python\nx\n```\n") != [], "fenced block without text")
    t.expect(form_hits("```text\nx\n```\n") == [], "fenced block marked text")
    # p-prior: numbers in [prior:...] units, decimal point/comma normalised.
    case = case_number_index("49 items, 0,546 s and 1.200 notes; section 1.10")
    t.expect(prior_number_hits("there are 49 artifacts [prior:000-demo]", case) == [], "prior number present")
    t.expect(prior_number_hits("there are 48 artifacts [prior:000-demo]", case) != [], "prior number absent")
    t.expect(prior_number_hits("there are 48 artifacts", case) == [], "unmarked unit is not checked")
    t.expect(prior_number_hits("- it gave 48 notes, and the\n  two were false [prior:000-demo]", case) != [],
             "number wrapped onto the marked line (units, not lines)")
    t.expect(prior_number_hits("there are 46 artifacts [prior:000-demo]", case_number_index("146 items")) != [],
             "46 does not match inside 146")
    t.expect(prior_number_hits("a drift of 0.546 s [prior:000-demo]", case) == [], "decimal point equals decimal comma")
    t.expect(prior_number_hits("p95 of 0.39 s [prior:000-demo]", case_number_index("39 s")) != [],
             "0.39 is not 39")
    t.expect(prior_number_hits("it is 39 [prior:000-demo]", case_number_index("0,39 s")) != [], "39 is not 0,39")
    t.expect(prior_number_hits("1,200 notes [prior:000-demo]", case) == [], "English thousands equal Portuguese thousands")
    t.expect(prior_number_hits("section 1.10 [prior:000-demo]", case) == [], "section number matches itself")
    t.expect(prior_number_hits("0.10 s [prior:000-demo]", case_number_index("0,10 s")) == [], "trailing zero kept")
    t.expect(prior_number_hits("0.1 s [prior:000-demo]", case_number_index("0,10 s")) == [], "trailing zero dropped")
    t.expect(prior_number_hits("12,5 s [prior:000-demo]", case_number_index("12.5 s")) == [], "comma in the document")
    t.expect(prior_number_hits("1,200 [prior:000-demo]", case_number_index("1\u00A0200 notes")) == [],
             "no-break space as thousands separator")
    t.expect(prior_number_hits("the `1.11` code [prior:000-demo]", case) == [], "numbers in code are not checked")
    t.expect(prior_number_hits("```text\na\nb\n```\n\nit gave 48 [prior:000-demo]", case) == [
        "line 6: '48' is not in the prior method document"], "line numbers survive a fenced block")
    t.expect(prior_number_hits("the instance [prior:000-demo] gave 49", case) == [],
             "digits inside the mark are never checked")
    t.expect(prior_ids("one [prior:000-demo] and [prior:001-other]") ==
             ["000-demo", "001-other"], "prior ids extracted")


def self_test_prior_section_facts(t: SelfTest) -> None:
    """Execute the original prior_section_facts checks in order."""
    # p-prior, section check: a number with a recorded-fact row is verified
    # in the union of the sections that row cites.
    case = case_number_index("49 items, 0,546 s and 1.200 notes; section 1.10")
    facts = [RecordedFact(numbers=["49"], sections=["2.1"]),
             RecordedFact(numbers=["38", "2"], sections=["14"])]
    sections = {"2.1": case_number_index("the graph had 49 artifacts"),
                "14": case_number_index("the validator gave 38 notes")}
    t.expect(prior_number_hits("49 artifacts [prior:000-demo]", case, facts, sections) == [],
             "number found in its cited section")
    t.expect(prior_number_hits("48 artifacts [prior:000-demo]", case, facts, sections) != [],
             "number absent from its cited sections and from the document")
    t.expect(prior_number_hits("38 notes [prior:000-demo]", case, facts, sections) == [],
             "second row of the union is used")
    unresolvable = [RecordedFact(numbers=["49"], sections=["9.9"])]
    t.expect(prior_number_hits("49 artifacts [prior:000-demo]", case, unresolvable, sections) != [],
             "unresolvable section label of a recorded fact")
    t.expect(prior_number_findings("2 of them high [prior:000-demo]", case, facts, sections)[1] == 0,
             "numbers with a row are not counted as global checks")
    t.expect(prior_number_findings("section 1.10 [prior:000-demo]", case, facts, sections)[1] == 1,
             "numbers without a row are counted as global checks")


def self_test_prior_markers(t: SelfTest) -> None:
    """Execute the original prior_markers checks in order."""
    # p-prior-mark: the trigger phrases come from the canon's table.
    triggers = ["reference case", "reference-case", "prior instance", "of the case",
                "the executed instance", "instance 0"]
    t.expect(prior_mark_hits("In the reference case, one role compensated\nfor another's defect.", triggers) != [],
             "statement about the prior without the mark")
    t.expect(prior_mark_hits("In the reference case, the part arrived\nattenuated [prior:000-demo].", triggers) == [],
             "marked statement on a wrapped line")
    t.expect(prior_mark_hits("Lines marked `[prior:<id>]` say what happened in the reference case.", triggers) != [],
             "a mark inside a code span is no mark (v0.5.0)")
    t.expect(prior_mark_hits("In the prior instance, the engine delivered less [prior:000-demo].", triggers) == [],
             "trigger phrase with the mark present")
    t.expect(prior_mark_hits("In the prior instance, the engine delivered less.", triggers) != [],
             "trigger phrase without the mark")
    t.expect(prior_mark_hits("Prior instances differ from one another.", triggers) == [],
             "plural of a trigger does not match")
    t.expect(prior_mark_hits("It reproduces the case end to end.", triggers) == [],
             "'the case' alone is not a trigger")
    t.expect(prior_mark_hits("See the reference-case method document [prior:000-demo].", triggers) == [],
             "hyphenated trigger with the mark")
    t.expect(prior_mark_hits("The reference-case wording is banned.", triggers) != [],
             "hyphenated trigger without the mark")
    t.expect(re.search(trigger_pattern("instance 0"), "see instance 0 for this", re.I) is not None
             and re.search(trigger_pattern("instance 0"), "see instance 01", re.I) is None,
             "multiword trigger is whole word on both sides")


def self_test_references_and_components(t: SelfTest) -> None:
    """Execute the original references_and_components checks in order."""
    # p-references.
    t.expect(find_cycle({"a": ["b"], "b": ["a"]}) != [], "cycle")
    t.expect(find_cycle({"a": ["b"], "b": []}) == [], "no cycle")
    card = "- **Notes it emits:** to the `x` (`high`); to `y`.\n- **Code-conversion degree:** (a) to `z`"
    t.expect(note_target_hits(card, {"x", "y"}, "r") == [], "declared note targets")
    t.expect(note_target_hits(card, {"x"}, "r") == ["r: note aimed at 'y', which is not a declared artifact"],
             "undeclared note target")
    fp = "**Notes it emits:** when a `[prior:<id>]` number is missing, or a block is not `text`, to the `x`.\n"
    t.expect(note_target_hits(fp, {"x"}, "r") == [], "code spans that are not destinations")
    t.expect(note_target_hits("**Notes it emits:** up to `high`, to the `x`.\n", {"x"}, "r") == [],
             "a severity after 'to' is not a target")
    t.expect(note_target_hits("**Notes it emits:** it turns into `y`, to the `x`.\n", {"x"}, "r") == [],
             "'to' inside a longer word is not a destination")
    # p-components.
    t.expect(re.search(component_pattern("role card"), "Role cards", flags=re.I), "plural component")
    t.expect(re.search(component_pattern("gate"), "the gates", flags=re.I), "plural gate")
    t.expect(not re.search(component_pattern("gate"), "investigate", flags=re.I), "word inside a word")
    t.expect(not re.search(component_pattern("stopping criterion"), "criterion", flags=re.I), "partial term")
    t.expect(re.search(component_pattern("stopping criterion"), "stopping criteria", flags=re.I),
             "Greek plural")
    t.expect(re.search(component_pattern("gate sensitivity test"), "the gate\nsensitivity tests", flags=re.I),
             "term across a line break")


def self_test_limits_and_registry(t: SelfTest) -> None:
    """Execute the original limits_and_registry checks in order."""
    # p-limit.
    gates = ("| Gate | Artifact | Magnitude | Limit | Justification |\n| --- | --- | --- | --- | --- |\n"
             "| `g` | `a` | m | 1 | [method] six words make the minimum here |\n"
             "| `h` | `a` | m | 1 | four words only here |\n")
    t.expect(limit_hits(gates, ["[method]"], 6) == ["h: justification without an origin label",
                                                    "h: justification with fewer than 6 words"], "limit rules")
    # p-references: legacy note targets map to the renamed artifacts.
    t.expect(alias_target("bible") == "canon", "legacy note target aliased")
    t.expect(alias_target("canon") == "canon", "current note target untouched")
    t.expect(alias_target("corpus") == "corpus", "other targets untouched")
    legacy_card = "**Notes it emits:** to the `bible`, per finding.\n"
    t.expect(note_target_hits(legacy_card, {"canon"}, "r") == [],
             "card may aim a note at the legacy artifact name")
    # registry validation.
    t.expect(validate_registry({"instances": [{"id": "000-demo"}]})["instances"][0]["id"] == "000-demo",
             "registry with one valid instance")
    for bad in ({}, {"instances": {}}, {"instances": [{}]}, {"instances": [42]}):
        try:
            validate_registry(bad)
        except InputError:
            t.expect(True, "registry shape rejected")
        else:
            t.expect(False, "registry shape rejected")


def self_test_layout_overrides(t: SelfTest) -> None:
    """Execute the original layout_overrides checks in order."""
    # layout overlay and the parser registry.
    custom = merge_layout(DEFAULT_LAYOUT, {"version": 1, "artifacts": {"canon": "canon.md"}})
    t.expect(custom["artifacts"]["canon"] == "canon.md", "layout remaps the canon path")
    t.expect(custom["artifacts"]["artifacts"] == DEFAULT_LAYOUT["artifacts"]["artifacts"],
             "layout keeps the unmapped paths")
    t.expect(layout_parser(custom) == "builtin-markdown", "default layout names the markdown parser")
    json_cell = merge_layout(DEFAULT_LAYOUT, {
        "version": 1,
        "artifacts": {"canon": "02-canon.json", "artifacts": "03-artifacts.json"},
        "gates": {gate: "builtin-json-canon" for gate in BUILTIN_GATES},
        "registry": "priors.json"})
    t.expect(layout_parser(json_cell) == "builtin-json-canon", "cell layout names the JSON parser")
    t.expect(check_parser_extension("builtin-json-canon", json_cell) is None,
             "JSON parser agrees with the JSON artifacts")
    for bad_layout in ({"version": 1, "gates": {"p-terms": "custom"}},
                       {"version": 1, "gates": {"not-a-gate": "builtin-markdown"}},
                       {"version": 1, "artifacts": {"canon": "02-canon.json"},
                        "gates": {"p-terms": "builtin-json-canon"}}):
        try:
            merge_layout(DEFAULT_LAYOUT, bad_layout)
        except InputError:
            t.expect(True, "layout rejected (unknown parser, unknown gate, mixed parsers)")
        else:
            t.expect(False, "layout rejected (unknown parser, unknown gate, mixed parsers)")
    try:
        check_parser_extension("builtin-markdown", json_cell)
    except InputError:
        t.expect(True, "parser disagrees with the file extension")
    else:
        t.expect(False, "parser disagrees with the file extension")


def self_test_json_canon(t: SelfTest) -> None:
    """Execute the original json_canon checks in order."""
    # builtin-json-canon: the Canon loads from the scaffold's JSON.
    canon_json = {key: [] for key in JSON_CANON_KEYS}
    canon_json["version"] = CANON_SCHEMA_VERSION
    canon_json["terms to avoid"] = ["pipeline"]
    canon_json["method components"] = ["artifact graph", "gate"]
    with tempfile.TemporaryDirectory() as tmpdir:
        canon_path = Path(tmpdir) / "02-canon.json"
        canon_path.write_text(json.dumps(canon_json), encoding="utf-8")
        loaded = load_canon_json(canon_path)
        t.expect(loaded.avoid_terms == ["pipeline"] and loaded.components == ["artifact graph", "gate"],
                 "JSON canon loads with the consumed sections")
        t.expect(loaded.recorded_facts == [] and loaded.prior_triggers == [],
                 "JSON canon starts with empty facts and triggers")
        # Since v0.3.1: a canon of a different schema version is
        # refused, not misread — both the JSON field and the markdown row.
        t.expect(canon_schema_row_version(
            "| Section | Owner | Version | State |\n| --- | --- | --- | --- |\n"
            "| Canon schema | verifier | v1 | ready |\n") == CANON_SCHEMA_VERSION,
            "markdown canon declares the schema version row")
        for bad in (None, "v9"):
            try:
                check_canon_version(bad, "fixture")
                t.expect(False, "canon of another schema version is refused")
            except InputError:
                t.expect(True, "canon of another schema version is refused")
        broken = Path(tmpdir) / "broken.json"
        broken.write_text("{not json", encoding="utf-8")
        try:
            load_canon_json(broken)
        except InputError:
            t.expect(True, "JSON canon that does not parse is rejected")
        else:
            t.expect(False, "JSON canon that does not parse is rejected")


def self_test_version_layout_and_prior_pins(t: SelfTest) -> None:
    """Execute the original version_layout_and_prior_pins checks in order."""
    try:
        merge_layout(DEFAULT_LAYOUT, {"version": 2})
    except InputError:
        t.expect(True, "layout rejects another version")
    else:
        t.expect(False, "layout rejects another version")
    # p-prior-pin: the sha256 of the passed document against the registry.
    registry = {"instances": [{"id": "000-demo", "status": "executed",
                                "sha256": "a" * 64}]}
    t.expect(pin_findings({"000-demo"}, registry, {"a" * 64})[0] == [], "pin of the right document")
    t.expect(any("wrong or edited prior document" in h
                 for h in pin_findings({"000-demo"}, registry, {"b" * 64})[0]),
             "pin of a different document")
    null_registry = {"instances": [{"id": "000-demo", "status": "executed", "sha256": None}]}
    t.expect(any("no sha256 pinned" in h for h in pin_findings({"000-demo"}, null_registry, {"a" * 64})[0]),
             "executed prior without a pinned sha256")
    t.expect(pin_findings({"000-demo"}, registry, None)[0] == [],
             "without the prior document the pin finds nothing (pending, never a pass)")
    t.expect(pin_findings({"001-designed"}, registry, {"a" * 64}) == ([], 0),
             "a designed instance is not pinned")


def self_test_schema_and_measurements(t: SelfTest) -> None:
    """Execute the original schema_and_measurements checks in order."""
    # p-contract-shape: keyword census and the stdlib mini-validator.
    t.expect(unsupported_keywords({"type": "string", "format": "date"}) == ["format"],
             "keyword outside the supported subset is flagged")
    t.expect(unsupported_keywords({"type": "object", "properties": {"a": {"enum": [1]}}}) == [],
             "supported keywords pass the census")
    schema = {"$schema": "http://json-schema.org/draft-07/schema#",
              "type": "object", "additionalProperties": False,
              "required": ["id", "sha256"],
              "properties": {"id": {"type": "string", "pattern": "^[0-9]{3}-"},
                             "sha256": {"type": ["string", "null"], "pattern": "^[0-9a-f]{64}$"},
                             "round": {"type": "integer", "minimum": 1}}}
    t.expect(check_against_schema({"id": "000-x", "sha256": "a" * 64, "round": 1}, schema, "$") == [],
             "data that satisfies the schema")
    bad = check_against_schema({"id": "x", "sha256": "zz", "round": 0, "extra": 1}, schema, "$")
    t.expect(len(bad) == 4, "type, pattern, minimum and unknown field are violations")
    t.expect(validate_data_text(json.dumps([{"id": "000-x"}]),
                                {"$schema": "http://json-schema.org/draft-07/schema#",
                                 "type": "array", "items": schema}, "$") != [],
             "items are validated one by one")
    # p-notes contract fields and rubric hash.
    t.expect(rubric_hash("x\n## Rubric\nA\n## Next\n") == rubric_hash("y\n## Rubric\nA\n"), "rubric hash scope")
    # m-determinism: a measurement of the instrument, not a corpus gate
    # (v0.2.2).
    t.expect(determinism_row("pending", "not measured (no --determinism flag)").startswith(
        "| `m-determinism` |"), "the instrument measurement names itself, not a document gate")
    t.expect("p-determinism" not in determinism_row("pass", "sha256 equal in 2 runs"),
             "the determinism row carries no gate name")



def self_test() -> int:
    """Run every original positive and negative self-test in the original order."""
    t = SelfTest()
    self_test_terms_and_anonymity(t)
    self_test_form_and_prior_numbers(t)
    self_test_prior_section_facts(t)
    self_test_prior_markers(t)
    self_test_references_and_components(t)
    self_test_limits_and_registry(t)
    self_test_layout_overrides(t)
    self_test_json_canon(t)
    self_test_version_layout_and_prior_pins(t)
    self_test_schema_and_measurements(t)
    return self_test_later_rules(t)


def self_test_later_rules(t: SelfTest) -> int:
    """The rules added after the self-test stopped growing (v0.4.0 on)."""
    self_test_rules_v04(t)
    self_test_rules_v05(t)
    return self_test_rules_v06(t)


def self_test_rules_v06(t: SelfTest) -> int:
    """The rules of v0.6.0 (the false greens of the panel that reviewed
    v0.5.0), one short function per rule."""
    self_test_fences(t)
    self_test_prior_mark_grammar(t)
    self_test_ledger_chain(t)
    self_test_labels_v06(t)
    return t.count


def self_test_fences(t: SelfTest) -> None:
    """One CommonMark reader of fences: tildes, indentation up to three
    spaces, longer fences, comments."""
    t.expect(form_hits("~~~sh\nls\n~~~\n") != [], "a tilde fence without the text mark fails")
    t.expect(form_hits("- item\n\n  ```sh\n  ls\n  ```\n") != [], "an indented fence is read")
    t.expect(form_hits("````text\nplain\n````\n") == [], "a four-backtick text fence passes")
    t.expect(form_hits("<!-- hidden -->\n") != [], "an HTML comment fails p-form")
    t.expect(anonymity_hits("~~~python\n", []) == [], "a tilde fence is no home folder")


def self_test_prior_mark_grammar(t: SelfTest) -> None:
    """A mark whose id breaks the grammar is malformed, never a silent skip."""
    t.expect(malformed_prior_marks("x [prior:000-AV-x] y [prior:] z") == ["[prior:000-AV-x]", "[prior:]"],
             "malformed prior marks are found")
    t.expect(prior_ids("[prior:000-a] [prior: 000-a]") == ["000-a"], "only well-formed ids count")
    t.expect(open_code_spans("p95 of `0.746` s") == "p95 of 0.746 s", "code spans are opened")


def self_test_ledger_chain(t: SelfTest) -> None:
    """The hash chain of an append-only ledger."""
    lines = ['{"a": 1}', '{"a": 2}']
    third = json.dumps({"a": 3, "prev": chain_prev(lines, 2)})
    good = lines + [third]
    t.expect(chain_hits(good, [json.loads(x) for x in good], 2) == [], "a valid chain passes")
    bad = ['{"a": 9}', lines[1], third]
    t.expect(chain_hits(bad, [json.loads(x) for x in bad], 2) != [], "an edited old line breaks it")
    t.expect(chain_hits(lines, [json.loads(x) for x in lines], 1) != [],
             "an unchained line after the legacy ones is a hit")


def self_test_labels_v06(t: SelfTest) -> None:
    """[lessons:<title>] resolves; a hypothesis with a number is advisory."""
    t.expect(lessons_label_hits("ok [lessons:A]", {"A"}, "l.md") == [], "a known entry resolves")
    t.expect(lessons_label_hits("ok [lessons:B]", {"A"}, "l.md") != [], "an unknown entry is a hit")
    t.expect(hypothesis_advisories("It pays off in 90 % of cases [hypothesis].", ["pays off"]) != [],
             "a numeric hypothesis is advisory")


def self_test_rules_v04(t: SelfTest) -> int:
    """The rules of v0.4.0 and v0.4.1, which until v0.4.1 only the pytest
    suite covered; one short function per rule keeps self_test from growing."""
    self_test_recorded_fact_rule(t)
    self_test_section_references(t)
    self_test_instance_ids(t)
    self_test_number_format(t)
    self_test_layout_keys(t)
    self_test_registry_status(t)
    self_test_experiment_status(t)
    self_test_no_bytecode(t)
    return t.count


def self_test_no_bytecode(t: SelfTest) -> None:
    """No bytecode cache in the material (v0.4.2): the switch is on in this
    process, and a child run carries -B, which it would not inherit."""
    t.expect(sys.dont_write_bytecode, "the bytecode switch is on in this process")
    t.expect(python_command("x.py", "--y")[1:] == [NO_BYTECODE_FLAG, "x.py", "--y"],
             "a child Python run carries -B")


def self_test_rules_v05(t: SelfTest) -> int:
    """The rules of v0.5.0 (the false greens of the panel that reviewed
    v0.4.2), one short function per rule."""
    self_test_marks_in_code(t)
    self_test_placeholders(t)
    self_test_anonymity_forms(t)
    self_test_pending_and_rows(t)
    self_test_status_ledger(t)
    self_test_gate_map(t)
    return t.count


def self_test_marks_in_code(t: SelfTest) -> None:
    """Since v0.5.0: a mark or a label inside a code span is notation, not a mark."""
    triggers = ["reference case"]
    t.expect(prior_mark_hits("The phrase `reference case` is defined in the canon.", triggers) == [],
             "a trigger inside a code span is notation")
    t.expect("inside a code span" in prior_mark_hits("In the reference case `[prior:000-x]` it gave 3.",
                                                     triggers)[0], "the note says the mark is in code")
    t.expect(efficacy_mark_hits("It pays off `[hypothesis]`.", ["pays off"]) != [],
             "an efficacy label inside a code span is no label")
    t.expect(efficacy_mark_hits("It pays off [hypothesis].", ["pays off"]) == [], "a real label")


def self_test_placeholders(t: SelfTest) -> None:
    """Since v0.5.0: a placeholder outside code is an unfilled field."""
    t.expect(placeholders("- <fill in>") == ["'<fill in>'"], "angle-bracket placeholder")
    t.expect(placeholders("Stopping criterion: TBD") == ["'TBD'"], "TBD marker")
    t.expect(placeholders("the `[prior:<id>]` mark, x <- y, a < b > c") == [],
             "notation in code, arrows and comparisons are not placeholders")
    card = "**Decides:** <fill in>\n**Does not decide:** the text\n"
    t.expect(card_hits(card, ["Decides", "Does not decide"], True) ==
             ["card: placeholder '<fill in>' in the card"], "a card with a placeholder")
    gates = ("| Gate | Artifact | Magnitude | Limit | Justification |\n| --- | --- | --- | --- | --- |\n"
             "| `g` | `a` | m | <limit> | [method] six words make the minimum here |\n")
    t.expect(limit_hits(gates, ["[method]"], 6) == ["g: placeholder '<limit>'"], "a gate row placeholder")


def self_test_anonymity_forms(t: SelfTest) -> None:
    """Since v0.5.0: dates with the month's name or dots, one-segment roots, file
    URLs and home folders by user name."""
    day, month, year = "29", "October", "2026"
    for sample in (f"{day} {month} {year}", f"{month} {day}, {year}", f"Oct {day} {year}",
                   ".".join((day, "10", year)), "see /tmp for it", "file:///x", "~joe/work"):
        t.expect(anonymity_hits(sample, []) != [], f"anonymity form '{sample[:6]}...'")
    for sample in (f"{month} {year}", "version 0.4.2", "120 km/h", "about ~4 minutes", "a/tmp b"):
        t.expect(anonymity_hits(sample, []) == [], f"not an anonymity form '{sample[:6]}...'")


def self_test_pending_and_rows(t: SelfTest) -> None:
    """--allow-pending names the closed list of acceptable gates (v0.6.0)
    and an implemented gate outside it is refused; a truncated table row is
    malformed input, never an IndexError."""
    t.expect(allowed_pending("p-anonymity, p-prior") == frozenset({"p-anonymity", "p-prior"}),
             "--allow-pending reads a comma-separated list")
    for bad in (lambda: allowed_pending("p-anonymty"), lambda: allowed_pending("p-sensitivity"),
                lambda: allowed_pending("p-notes"), lambda: cell_at(["a"], 2, "x")):
        try:
            bad()
            t.expect(False, "malformed input is an InputError")
        except InputError:
            t.expect(True, "malformed input is an InputError")


def self_test_status_ledger(t: SelfTest) -> None:
    """Since v0.5.0: every note of the ledger has one status line."""
    lines = ('{"ref": "notes:1", "status": "fixed", "closed_in": "0.5.0"}\n'
             '{"ref": "panel:0.4.2:CR1", "status": "open"}\n')
    t.expect(notes_status_hits(lines, 1) == ({"open": 1, "fixed": 1, "disputed": 0,
                                              "out of scope": 0}, []), "a complete state ledger")
    t.expect(notes_status_hits(lines, 2)[1] == ["note 2 of the ledger has no status line"],
             "a note without a status line")
    t.expect(notes_status_hits('{"ref": "notes:1", "status": "fixed"}\n', 1)[1] != [],
             "a closing status without its version")


def self_test_gate_map(t: SelfTest) -> None:
    """Since v0.5.0: the gate table mirrors the artifact list."""
    arts = {"a": Artifact("a", ["a.md"], "w", [], gates=["p-form", "p-terms"])}
    table = [["Gate", "Artifact"], ["`p-form`", "`a`"]]
    t.expect(gate_map_hits(arts, table) == ["gate `p-terms` declared for `a` has no row in the "
                                            "gates table"], "a deleted gate row is a finding")
    t.expect(gate_map_hits(arts, table + [["`p-terms`", "`a`"]]) == [], "the two tables agree")


def self_test_recorded_fact_rule(t: SelfTest) -> None:
    """A number about a prior needs its row in 'Recorded facts' (v0.4.0)."""
    doc = case_document("# M\n\n## 1 Results\n\nThe tool gave 49 items and 21 runs.\n", "point-decimal")
    facts = [RecordedFact(numbers=["49"], sections=["1"])]
    t.expect(number_hits("x", "49", doc, facts, require_row=True)[0] == [],
             "number with its row, found in the section the row cites")
    t.expect(number_hits("x", "21", doc, facts, require_row=True)[0] != [],
             "number without a row fails even though the document contains it")
    t.expect(number_hits("x", "21", doc, facts)[0] == [],
             "the single-document primitive still checks presence")


def self_test_section_references(t: SelfTest) -> None:
    """A section reference is a label; a continuation needs the lookahead."""
    labels, rest = section_references("see section 1.4 and 7 rounds")
    t.expect(labels == ["1.4"] and DOCUMENT_NUMBER.findall(rest) == ["7"],
             "a count after a section reference stays a number")
    t.expect(section_references("sections 1.10 and 4.14 of the case")[0] == ["1.10", "4.14"],
             "a continued section reference before 'of'")
    t.expect(section_references("steps 15, 16 and 17.")[0] == ["15", "16", "17"],
             "a list of steps before punctuation")
    t.expect(DOCUMENT_NUMBER.findall("p95 and v1 of 3") == ["3"], "a digit attached to a letter is a name")


def self_test_instance_ids(t: SelfTest) -> None:
    """Only the full registered id is a name (v0.4.1); a bare prefix counts."""
    ids = instance_ids_of({"instances": [{"id": "003-hpc"}, {"id": "004-adoption-guide"}]})
    t.expect(DOCUMENT_NUMBER.findall(without_instance_ids("instance 004-adoption-guide gave 9", ids)) == ["9"],
             "a full instance id is not read as a number")
    t.expect(DOCUMENT_NUMBER.findall(without_instance_ids("the prior has 003 phases", ids)) == ["003"],
             "a bare id prefix is read as a number")
    out = PriorCheck()
    docs = {"000-demo": case_document("# M\n\n## 1 R\n\n49 items\n", "point-decimal")}
    unit_number_check(1, "the prior has 003 phases [prior:000-demo]", docs, [], out, ids)
    t.expect(any("'003' has no row" in hit for hit in out.hits), "a bare id prefix in a marked unit fails")


def self_test_number_format(t: SelfTest) -> None:
    """One reading per declared format; values and literals apart (v0.4.0)."""
    t.expect(number_readings("1.200", "comma-decimal") == {VALUE_TAG + "1200"}, "comma-decimal thousands")
    t.expect(number_readings("1.10", "comma-decimal") == {LITERAL_TAG + "1.10"},
             "a token that does not parse in the format is its literal")
    t.expect(not document_readings("1.2", "comma-decimal") & number_readings("1.200", "comma-decimal"),
             "'1.2' never meets a comma-decimal '1.200'")
    t.expect(not document_readings("1.200", "comma-decimal") & number_readings("1.2", "comma-decimal"),
             "a value never meets the literal of a section number")
    t.expect(bool(document_readings("0.546", "comma-decimal") & number_readings("0,546", "comma-decimal")),
             "the same decimal in each one's format")


def self_test_layout_keys(t: SelfTest) -> None:
    """An unknown layout key is refused; gate-semantics is known (v0.4.0)."""
    for bad in ({"version": 1, "artifacts": {"sensitivty": "x.md"}}, {"version": 1, "registy": "x.json"}):
        try:
            merge_layout(DEFAULT_LAYOUT, bad)
            t.expect(False, "an unknown layout key is refused")
        except InputError as exc:
            t.expect("unknown" in str(exc), "an unknown layout key is refused")
    known = merge_layout(DEFAULT_LAYOUT, {"version": 1, "artifacts": {"gate-semantics": "g.md"}})
    t.expect(known["artifacts"]["gate-semantics"] == "g.md", "gate-semantics is a known layout key")


def self_test_registry_status(t: SelfTest) -> None:
    """The contract of a registry entry by status (v0.4.1)."""
    def hits(*entries: dict) -> list[str]:
        return registry_status_hits(json.dumps({"instances": list(entries)}))
    executed = {"id": "000-demo", "status": "executed", "document": "m.md", "sha256": "a" * 64,
                "locator": "../cell", "number_format": "comma-decimal"}
    t.expect(hits(executed) == [], "a complete executed entry")
    t.expect(hits(dict(executed, locator=LOCATOR_OWNER_HELD)) == [], "the reserved locator")
    for name in STATUS_FIELDS:
        t.expect(any(name in hit for hit in hits(dict(executed, **{name: None}))),
                 f"an executed entry without its {name}")
    t.expect(hits(dict(executed, locator="/etc/cell")) != [], "an absolute locator")
    designed = {"id": "001-demo", "status": "designed", "document": None, "sha256": None}
    t.expect(hits(designed) == [], "a designed entry with null fields")
    t.expect(hits(dict(designed, locator="../x")) != [], "a designed entry that carries a locator")


def self_test_experiment_status(t: SelfTest) -> None:
    """Only an executed experiment backs a claim; a subheading is no id (v0.4.1)."""
    record = ("# Experiments\n\n## E1 — one\n\n| Field | Value |\n| --- | --- |\n"
              "| Status | `executed`; closed |\n\n### Question\n\nWhy.\n\n"
              "## E2 — two\n\nStatus: designed\n\n## E3 — three\n\nNo status.\n")
    statuses = experiment_statuses(record)
    t.expect(statuses == {"E1": EXECUTED, "E2": "designed", "E3": None}, "the status of each block")
    t.expect(registered_experiments(record) == {"E1"}, "only an executed experiment is registered")
    t.expect(experiment_label_hits("E1", statuses, "r") == [], "an executed experiment backs a claim")
    t.expect("cites a designed experiment as evidence" in experiment_label_hits("E2", statuses, "r")[0],
             "a designed experiment does not back a claim")
    t.expect("not registered" in experiment_label_hits("Question", statuses, "r")[0],
             "a subheading never names an experiment")


# ---------------------------------------------------------------- main

def parse_args(argv: list[str]) -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Validator of the reflexive-application production.",
        epilog="exit codes: 0 every gate measured (or its pending accepted with "
               "--allow-pending) and no high/blocking note; 1 at least one high/blocking "
               "note; 2 invalid input or tool failure; 4 no such note, but a gate not "
               "measured that --allow-pending does not accept.",
        allow_abbrev=False)
    p.add_argument("--folder", type=Path, default=Path("."))
    p.add_argument("--layout", type=Path,
                   help="layout.json that remaps artifacts to paths and gates to parsers; "
                        "default is the markdown layout of this corpus")
    p.add_argument("--registry", type=Path,
                   help="instance registry for [prior:<id>] labels; default is "
                        "../instances/registry.json relative to the folder, "
                        "when present; without a registry the p-prior gate is pending")
    p.add_argument("--case", type=Path, action="append",
                   help="prior method document, repeatable (one per executed prior; "
                        "each is identified by its sha256 in the registry); without "
                        "any, the numbers inside [prior:...] units are not measured")
    p.add_argument("--forbidden", type=Path,
                   help="list of forbidden identifiers, one per line; without it, that part of "
                        "the anonymity gate is pending")
    p.add_argument("--rubric-hash", type=Path, help="file with the frozen sha256 of the Rubric section")
    p.add_argument("--freeze-rubric", type=Path,
                   help="write the current sha256 of the rubric to this file and exit; "
                        "refuses if the file already exists")
    p.add_argument("--re-freeze-rubric", type=Path,
                   help="replace an existing frozen rubric deliberately "
                        "(record why in the CHANGELOG)")
    p.add_argument("--notes", type=Path, help="notes.json to validate against the contract")
    p.add_argument("--output", type=Path, help="write the report to this file")
    p.add_argument("--determinism", action="store_true",
                   help="run twice with different hash seeds and compare the reports")
    p.add_argument("--allow-pending", default="",
                   help="gates whose pending rows the caller accepts, comma-separated "
                        "(e.g. p-anonymity in a production with no forbidden list); "
                        "the report names them, and any other pending gate exits 4")
    p.add_argument("--self-test", action="store_true")
    return p.parse_args(argv)


def read_forbidden(path: Path | None) -> list[str] | None:
    if path is None:
        return None
    return [line.strip() for line in read(path).splitlines() if line.strip()]


def load_layout(args: argparse.Namespace) -> dict:
    """The default layout overlaid with --layout, when it is given."""
    if args.layout is None:
        return dict(DEFAULT_LAYOUT)
    try:
        return merge_layout(DEFAULT_LAYOUT, json.loads(read(args.layout)))
    except json.JSONDecodeError as exc:
        raise InputError(f"layout: invalid JSON ({exc.msg}, line {exc.lineno})") from exc


def allowed_pending(value: str) -> frozenset[str]:
    """The gates of --allow-pending; an id this validator does not implement
    is a typo until proven otherwise, a tool failure (exit 2)."""
    gates = frozenset(part.strip() for part in value.split(",") if part.strip())
    unknown = sorted(gates - set(BUILTIN_GATES) - set(GLOBAL_GATES) - {SYNTHETIC_GATE})
    if unknown:
        raise InputError(f"--allow-pending names gates this validator does not implement: "
                         f"{', '.join(unknown)}")
    refused = sorted(gates - set(ACCEPTABLE_PENDING))
    if refused:
        raise InputError(f"--allow-pending accepts only {', '.join(ACCEPTABLE_PENDING)} (the "
                         "inputs the material does not distribute); "
                         f"{', '.join(refused)} has to be measured, never accepted by name")
    return gates


def exit_code(checker: Checker, allowed: frozenset[str]) -> int:
    """1 for a high/blocking note, else 4 for a pending the caller did not
    accept, else 0 (v0.5.0)."""
    if checker.blocking():
        return EXIT_BLOCKING
    return EXIT_PENDING if checker.unaccepted_pending(allowed) else EXIT_OK


def build_report(args: argparse.Namespace) -> tuple[str, int]:
    allowed = allowed_pending(args.allow_pending)
    folder = args.folder.resolve()
    layout = load_layout(args)
    registry_path = args.registry
    if registry_path is None:
        # The registry path of the layout is relative to the production
        # folder; the default resolves to the registry next to the folder.
        candidate = folder / layout["registry"]
        registry_path = candidate if candidate.exists() else None
    registry = load_registry(registry_path) if registry_path is not None else None
    case_texts = [read(path) for path in args.case or []]
    checker = Checker(folder, case_texts, read_forbidden(args.forbidden), args.rubric_hash,
                      args.notes, layout, registry)
    checker.run()
    return checker.report(allowed), exit_code(checker, allowed)


def report_summary(report: str, code: int) -> str:
    """One line for the terminal when the report goes to a file (v0.6.0: a
    failing run with --output printed nothing)."""
    count = re.search(r"^Count: (.+)\.$", report, re.M)
    unaccepted = re.search(r"^Pending not accepted: (.+?)(?:;|\.$)", report, re.M)
    return (f"validator: exit {code}; notes: {count.group(1) if count else 'none'}; "
            f"pending not accepted: {unaccepted.group(1) if unaccepted else 'none'}")


def without_option(argv: list[str], option: str, takes_value: bool) -> list[str]:
    out: list[str] = []
    skip = False
    for arg in argv:
        if skip:
            skip = False
            continue
        if arg == option:
            skip = takes_value
            continue
        if takes_value and arg.startswith(option + "="):
            continue
        out.append(arg)
    return out


def determinism_row(result: str, magnitude: str, report_file: str = REPORT_FILE) -> str:
    """The `m-determinism` row: a measurement of the instrument, not a gate.

    Since v0.2.2 the report's determinism is a measurement with its own
    section (it had been injected as a corpus-gate row after the table it
    promised was sorted); the row it starts from is the pending one,
    replaced by main() when --determinism runs. Since v0.6.0 it names the
    report path of the layout, not the corpus's.
    """
    return f"| `m-determinism` | `{report_file}` | {magnitude} | equal | {result} |"


def instrument_line() -> str:
    """What the report was made with besides its inputs (v0.6.0): the count
    of the embedded self-test and the sha256 of the test suite next to the
    validator, when there is one."""
    tests = Path(__file__).resolve().with_name("test_validator.py")
    digest = content_digest(tests) if tests.is_file() else "no test suite next to the validator"
    return f"Self-test: {self_test()} checks passed. Test suite sha256: {digest}."


def validator_path_of(report_file: str) -> str:
    """The validator as the report names it: the script next to the report
    of the layout ('80-validator/validator.py' in the corpus)."""
    folder = os.path.dirname(report_file)
    return f"{folder}/validator.py" if folder else "validator.py"


def python_command(script: str, *args: str) -> list[str]:
    """The argv of a child Python run: -B explicitly, since the bytecode
    switch of this process is not inherited (v0.4.2)."""
    return [sys.executable, NO_BYTECODE_FLAG, script, *args]


def determinism_check(argv: list[str]) -> tuple[bool, list[str]]:
    base = without_option(without_option(argv, "--determinism", False), "--output", True)
    digests = []
    for seed in ("1", "2"):
        env = dict(os.environ, PYTHONHASHSEED=seed, PYTHONIOENCODING=CHILD_ENCODING)
        if seed == "2":
            env["LC_ALL"] = "C"  # v0.6.0: the second run also changes the locale
        proc = subprocess.run(python_command(os.path.abspath(__file__), *base),
                              capture_output=True, env=env, check=False)
        if proc.returncode == EXIT_TOOL_FAILURE:
            raise InputError("tool failure in the determinism run: "
                             + proc.stderr.decode(CHILD_ENCODING, errors="replace")[-300:])
        digests.append(hashlib.sha256(proc.stdout).hexdigest())
    return digests[0] == digests[1], digests


def run_freeze(args: argparse.Namespace) -> int:
    """The freeze path (v0.3.0): the rubric resolves through
    the layout, and an existing pin is refused — replacement is deliberate."""
    if args.freeze_rubric is not None and args.re_freeze_rubric is not None:
        raise InputError("--freeze-rubric and --re-freeze-rubric are mutually "
                         "exclusive: pass the one you mean (the first freezes "
                         "a new pin, the second replaces an existing one)")
    if args.freeze_rubric is not None and args.freeze_rubric.exists():
        pinned = read(args.freeze_rubric).strip()
        # A scaffolded cell ships the 'not-frozen' placeholder in its pin:
        # an explicit absence, not a pin, so the first real freeze replaces it.
        if pinned != RUBRIC_UNFROZEN:
            raise InputError(
                f"the rubric is already frozen at {args.freeze_rubric}; to "
                "replace it deliberately pass --re-freeze-rubric FILE "
                "(and record why in the CHANGELOG)")
    target = args.freeze_rubric or args.re_freeze_rubric
    layout = load_layout(args)
    digest = rubric_digest(args.folder.resolve(), layout)
    target.write_text(digest + "\n", encoding="utf-8")
    print(digest)
    return EXIT_OK


def utf8_streams() -> None:
    """The standard streams write UTF-8 whatever the console's code page."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding=CHILD_ENCODING)


def main(argv: list[str]) -> int:
    if sys.version_info < MIN_PYTHON:
        print(f"validator: Python {'.'.join(map(str, MIN_PYTHON))} or later is required "
              f"(this is {sys.version.split()[0]})", file=sys.stderr)
        return EXIT_TOOL_FAILURE
    utf8_streams()
    args = parse_args(argv)
    try:
        if args.self_test:
            count = self_test()
            print(f"self-test: all {count} checks passed")
            return EXIT_OK
        if args.freeze_rubric or args.re_freeze_rubric:
            return run_freeze(args)
        report, code = build_report(args)
        if args.determinism:
            report_file = load_layout(args)["artifacts"].get("report", REPORT_FILE)
            report, same = with_determinism(report, argv, report_file)
            code = code if same else EXIT_BLOCKING
        if args.output:
            args.output.write_text(report, encoding="utf-8")
            print(report_summary(report, code), file=sys.stderr)
        else:
            sys.stdout.write(report)
    except (InputError, SelfTestError, OSError) as exc:
        print(f"validator: {exc}", file=sys.stderr)
        return EXIT_TOOL_FAILURE
    except Exception as exc:  # noqa: BLE001 - a tool failure is exit 2, never 1 (v0.5.0)
        print(f"validator: unexpected tool failure: {type(exc).__name__}: {exc}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return EXIT_TOOL_FAILURE
    return code


def with_determinism(report: str, argv: list[str],
                     report_file: str = REPORT_FILE) -> tuple[str, bool]:
    """The report with the m-determinism row measured (two child runs)."""
    same, digests = determinism_check(argv)
    row = determinism_row("pass" if same else "fail",
                          f"sha256 {'equal' if same else 'different'} in 2 runs", report_file)
    report = report.replace(determinism_row("pending", "not measured (no --determinism flag)",
                                            report_file), row, 1)
    if not same:
        report += f"\nHigh note: report differs between runs ({digests[0][:12]} and {digests[1][:12]}).\n"
    return report, same


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
