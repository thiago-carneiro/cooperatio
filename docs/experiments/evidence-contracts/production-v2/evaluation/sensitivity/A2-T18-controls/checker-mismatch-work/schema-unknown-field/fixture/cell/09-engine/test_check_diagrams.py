"""Behavioral tests for the diagram consistency parser."""

from pathlib import Path

import check_diagrams


def test_mermaid_parser_preserves_exact_graph_ids_and_direction(tmp_path: Path) -> None:
    """Node ids and labelled consumer-to-provider edge ids survive the projection."""
    source = tmp_path / "dependencias.mmd"
    source.write_text(
        "flowchart LR\n"
        '  consumer:profile["consumer:profile"]\n'
        '  provider["provider"]\n'
        "  consumer:profile -->|consumer:profile->provider:include:1| provider\n",
        encoding="utf-8",
    )

    nodes, edges = check_diagrams.parse_mermaid(source)

    assert nodes == ["consumer:profile", "provider"]
    assert edges == [{"consumer": "consumer:profile", "provider": "provider",
                      "edge_id": "consumer:profile->provider:include:1"}]
