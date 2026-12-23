"""What is written in a diagram language is valid there, and reads back as it was."""

import warnings

import pytest

from ij.core import DiagramIR, Edge, EdgeType, Node, NodeType
from ij.parsers import MermaidParser
from ij.parsers.d2 import D2Parser
from ij.renderers import D2Renderer, GraphvizRenderer, MermaidRenderer

LABELS = [
    "plain",
    "Don't stop",
    "'quoted'",
    'say "hi"',
    "save(order)",
    "f(['a'], {b})",
    "x > 0 and y[0] | z",
    "a --> b",
    "a -- b",
    "end",
    "50% & more; really #1",
    "C:\\",
    'a \\"b',
    "one\\ntwo",
    "Café ☕",
    "",
]


def _diagram(label, edge_label=None, edge_type=EdgeType.DIRECT):
    diagram = DiagramIR()
    diagram.add_node(Node("a", label, NodeType.DECISION))
    diagram.add_node(Node("b", "B"))
    diagram.add_edge(Edge("a", "b", label=edge_label, edge_type=edge_type))
    return diagram


def _content(diagram):
    nodes = [(n.id, n.label, n.node_type) for n in diagram.nodes]
    edges = [(e.source, e.target, e.label, e.edge_type) for e in diagram.edges]
    return nodes, edges


def _mermaid_nodes_and_edges(*lines):
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        diagram = MermaidParser(strict=True).parse("\n".join(["flowchart TD", *lines]))
    nodes, edges = _content(diagram)
    return [n[:2] for n in nodes], [e[:3] for e in edges]


# ---------------------------------------------------------------------------- Mermaid


@pytest.mark.parametrize(
    "line, a_label",
    [
        ("A[Don't stop] --> B", "Don't stop"),
        ("A['tis John's] --> B", "'tis John's"),
        ("A['a ] b'] --> B", "'a ] b'"),
        ('A[6" pipe] --> B', '6" pipe'),
        ('A["a ] --> b"] --> B', "a ] --> b"),
    ],
)
def test_mermaid_quotes_in_a_label_do_not_hide_the_edge(line, a_label):
    assert _mermaid_nodes_and_edges(line) == (
        [("A", a_label), ("B", "B")],
        [("A", "B", None)],
    )


def test_mermaid_apostrophes_in_link_labels():
    nodes, edges = _mermaid_nodes_and_edges("a -- don't --> b -- can't --> c")
    assert edges == [("a", "b", "don't"), ("b", "c", "can't")]
    nodes, edges = _mermaid_nodes_and_edges("a[Don't] -->|won't| b[Can't]")
    assert (nodes, edges) == ([("a", "Don't"), ("b", "Can't")], [("a", "b", "won't")])


@pytest.mark.parametrize("label", LABELS)
def test_mermaid_round_trip_of_labels(label):
    diagram = _diagram(label, edge_label=label or None)
    text = MermaidRenderer().render(diagram)
    assert _content(MermaidParser(strict=True).parse(text)) == _content(diagram)


def test_mermaid_quotes_only_the_labels_that_need_it():
    text = MermaidRenderer().render(_diagram("Is it ready?", "yes, now"))
    assert "a{Is it ready?}" in text and "a -->|yes, now| b" in text
    text = MermaidRenderer().render(_diagram('save("x")', "a|b"))
    assert 'a{"save(#quot;x#quot;)"}' in text and 'a -->|"a|b"| b' in text


def test_mermaid_line_break_in_a_label_stays_on_the_line():
    assert 'a{"try:<br/>    x"}' in MermaidRenderer().render(_diagram("try:\n    x"))


@pytest.mark.parametrize("title", ["My Process", "Control Flow: main", 'a "b" \\ #1'])
def test_mermaid_round_trip_of_titles(title):
    diagram = _diagram("A")
    diagram.metadata["title"] = title
    text = MermaidRenderer().render(diagram)
    assert MermaidParser().parse(text).metadata["title"] == title
    assert (f"title: {title}\n" in text) is (title == "My Process")


@pytest.mark.parametrize("direction", ["TD", "LR", "BT", "RL"])
def test_mermaid_keeps_the_direction_of_the_diagram(direction):
    text = f"flowchart {direction}\n    a[A]"
    diagram = MermaidParser().parse(text)
    assert MermaidRenderer().render(diagram) == text
    assert "flowchart BT" in MermaidRenderer(direction="BT").render(diagram)


def test_mermaid_tb_is_td():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        diagram = MermaidParser().parse("flowchart TB\n    a[A]")
    assert diagram.metadata["direction"] == "TD"
    assert "direction: down" in D2Renderer().render(diagram)


# -------------------------------------------------------------------------------- D2


def test_d2_round_trip_of_node_types():
    diagram = DiagramIR()
    types = [NodeType.START, NodeType.DECISION, NodeType.DATA, NodeType.PROCESS]
    for i, node_type in enumerate([*types, NodeType.END]):
        diagram.add_node(Node(f"n{i}", f"Label {i}", node_type))
        if i:
            diagram.add_edge(Edge(f"n{i - 1}", f"n{i}"))
    assert _content(D2Parser().parse(D2Renderer().render(diagram))) == _content(diagram)


@pytest.mark.parametrize("edge_type", list(EdgeType))
@pytest.mark.parametrize("label", [None, "Yes", "a -> b -> c"])
def test_d2_round_trip_of_edges(edge_type, label):
    diagram = _diagram("A", label, edge_type)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        again = D2Parser().parse(D2Renderer().render(diagram))
    assert _content(again) == _content(diagram)


@pytest.mark.parametrize("label", LABELS)
def test_d2_round_trip_of_labels(label):
    diagram = _diagram(label, edge_label=label or None)
    assert _content(D2Parser().parse(D2Renderer().render(diagram))) == _content(diagram)


@pytest.mark.parametrize(
    "node_id", ["get_/users", "a.b", "my-node", "Load data", 'x"y', "label", "a->b"]
)
def test_d2_round_trip_of_ids(node_id):
    diagram = DiagramIR()
    diagram.add_node(Node(node_id, "A"))
    diagram.add_node(Node("b", "B"))
    diagram.add_edge(Edge(node_id, "b", label="L", edge_type=EdgeType.CONDITIONAL))
    diagram.add_edge(Edge("b", node_id))
    assert _content(D2Parser().parse(D2Renderer().render(diagram))) == _content(diagram)


def test_d2_style_is_written_beside_the_shape():
    text = D2Renderer().render(_diagram("A", "L", EdgeType.CONDITIONAL))
    assert "  shape: diamond\n  style.fill: '#FFE4B5'\n" in text
    assert 'a -> b: "L" {style.stroke-dash: 3}' in text


def test_d2_reads_a_shape_followed_by_a_style_block():
    # as written up to 0.1.20
    text = "n1: \"A\" {\n  shape: diamond {style.fill: '#FFE4B5'}\n}\nn2: \"B\""
    assert _content(D2Parser().parse(text))[0] == [
        ("n1", "A", NodeType.DECISION),
        ("n2", "B", NodeType.PROCESS),
    ]


def test_d2_labels_without_quotes_and_blocks_on_one_line():
    text = """
direction: right
start: Begin here {shape: oval}
check: Is it ok? # a comment
db: My data {
  shape: cylinder
  style.fill: red
}
start -> check: go on
check -> db: yes {style.stroke-dash: 3}
start.style.fill: blue
db.shape: cylinder
"""
    nodes, edges = _content(D2Parser().parse(text))
    assert nodes == [
        ("start", "Begin here", NodeType.START),
        ("check", "Is it ok?", NodeType.PROCESS),
        ("db", "My data", NodeType.DATA),
    ]
    assert edges == [
        ("start", "check", "go on", EdgeType.DIRECT),
        ("check", "db", "yes", EdgeType.CONDITIONAL),
    ]


def test_d2_text_blocks_and_containers_make_no_nodes():
    text = 'note: |md\n  # Title\n  see: this\n|\nbox: {\n  a: "A"\n}\nstyle: {\n  fill: red\n}'
    assert _content(D2Parser().parse(text))[0] == [("a", "A", NodeType.PROCESS)]


def test_d2_title_is_a_comment_above_the_diagram():
    parse = D2Parser().parse
    assert parse('# The title\n# more\na: "A"').metadata["title"] == "The title"
    assert "title" not in parse('a: "A"\n# not a title').metadata


# --------------------------------------------------------------------------- Graphviz


def test_graphviz_quotes_ids_that_are_not_words():
    diagram = DiagramIR()
    for node_id in ["get_/users", "n1", "node"]:
        diagram.add_node(Node(node_id, "A"))
    diagram.add_edge(Edge("get_/users", "n1", label='say "hi"'))
    diagram.add_edge(Edge("n1", "node", edge_type=EdgeType.CONDITIONAL))
    text = GraphvizRenderer().render(diagram)
    assert '  "get_/users" [label="A"' in text
    assert '  n1 [label="A"' in text
    assert '  "get_/users" -> n1 [label="say \\"hi\\""];' in text
    assert '  n1 -> "node" [style=dashed];' in text


def test_graphviz_label_ending_with_a_backslash_is_closed():
    assert 'a [label="C:\\\\", shape' in GraphvizRenderer().render(_diagram("C:\\"))
