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
    "`code` runs",
    "`code`",
    "|",
    ":|",
    "{",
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


def test_mermaid_text_that_would_not_be_valid_as_it_stands():
    # refused by Mermaid 10: a keyword, a link, an empty string, a Markdown text left open
    for label, written in [
        ("the end", '"the end"'),
        ("a -- b", '"a -- b"'),
        ("", '" "'),
        ("`code` runs", '"#96;code` runs"'),
    ]:
        assert f"a{{{written}}}" in MermaidRenderer().render(_diagram(label))


def test_mermaid_ids_are_words_and_stay_distinct():
    diagram = DiagramIR()
    ids = ["get_/users", "end", "End", "Style", "_self", "a b", "a.b", "n1", "é"]
    for node_id in ids:
        diagram.add_node(Node(node_id, node_id))
        diagram.add_edge(Edge("n1", node_id))
    again = MermaidParser(strict=True).parse(MermaidRenderer().render(diagram))
    written = [n.id for n in again.nodes]
    assert written == [
        "get__users", "end_", "End", "Style", "_self_", "a_b", "a_b_2", "n1", "é"
    ]  # fmt: skip
    assert [n.label for n in again.nodes] == ids
    assert [(e.source, e.target) for e in again.edges] == [("n1", w) for w in written]
    assert [n.id for n in diagram.nodes] == ids


def test_mermaid_line_break_in_a_label_stays_on_the_line():
    assert 'a{"try:<br/>    x"}' in MermaidRenderer().render(_diagram("try:\n    x"))


@pytest.mark.parametrize(
    "title", ["My Process", "Control Flow: main", 'a "b" \\ #1', "No", "null"]
)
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


def _d2(text):
    """The labels and types of the nodes, and the edges, that D2Parser reads."""
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        nodes, edges = _content(D2Parser().parse(text))
    return {i: (label, t.value) for i, label, t in nodes}, [e[:3] for e in edges]


AB = {"a": ("A", "process"), "b": ("B", "process")}


@pytest.mark.parametrize("header", ["net: Network {", 'net: "Network" {'])
def test_d2_a_container_is_a_node_and_its_children_are_read(header):
    nodes, edges = _d2(
        header
        + '\n  a: "A" {\n    shape: oval\n  }\n  style: {\n    fill: red\n  }'
        + '\n  label: "Net"\n  shape: diamond\n  b: "B"\n  a -> b\n}\nx: X\nb -> x'
    )
    assert nodes == {
        "net": ("Network", "decision"),
        "a": ("A", "start"),
        "b": ("B", "process"),
        "x": ("X", "process"),
    }
    assert edges == [("a", "b", None), ("b", "x", None)]


@pytest.mark.parametrize(
    "block",
    [
        "title: |md\n  # T: x\n| {near: top-center}",
        "title: |md\n  # T: x\n| {\n  near: top-center\n  x: y\n}",
        "c: |`ts\n  x: 'a | b'\n  c -> d\n`|",
        "title: |md one line |",
        "vars: {\n  d2-config: {\n    layout-engine: elk\n    pad: 10\n  }\n}",
        "classes: {\n  ok: {\n    style: {\n      fill: red\n    }\n  }\n}",
        "t: {\n  shape: sql_table\n  id: int {constraint: primary_key}\n  n: text\n}",
        't: {\n  shape: class\n  +reader: io.Reader\n  peek(): "(r rune)"\n}',
        "(a -> b)[0].style.stroke: red",
        "(a -> b)[0].style: {\n  stroke: red\n  x: y\n}",
        "(* -> *)[*].style.stroke: red",
        "*.style.fill: red",
        "a.style: {\n  x: y\n}",
        "x: null",
        "x: @file",
        "...@file",
    ],
)
def test_d2_what_is_not_a_node_makes_none(block):
    assert _d2(f'a: "A"\nb: "B"\n{block}\na -> b') == (AB, [("a", "b", None)])


@pytest.mark.parametrize(
    "text_block",
    [
        "|js if (x) { |",
        "|c++\n  if (x) {\n|",
        "|md # Title\n  a: b\n|",
        "|md\n  a: b\n  the end | {\n  near: x\n}",
        "||\n  a | b {\n||",
    ],
)
def test_d2_the_text_of_a_text_block_is_not_read(text_block):
    nodes, edges = _d2(f'c: {text_block}\na: "A"\nb: "B"\na -> b')
    nodes.pop("c", None)
    assert (nodes, edges) == (AB, [("a", "b", None)])


@pytest.mark.parametrize("shape", ["sql_table", "class"])
@pytest.mark.parametrize("header", ['t: "T" {', "t: T {", "t: {", "t {"])
@pytest.mark.parametrize(
    "block",
    ["\n  id: int\n  shape: %s\n}", "shape: %s\n  id: int\n}", "\n  id: int\n  shape: %s}"],
)
def test_d2_fields_are_not_nodes_wherever_the_shape_is(shape, header, block):
    text = "net: Net {\n" + header + block % shape + '\na: "A"\nb: "B"\na -> b\n}'
    nodes, edges = _d2(text)
    nodes.pop("t", None)
    assert nodes == {"net": ("Net", "process"), **AB}
    assert edges == [("a", "b", None)]


@pytest.mark.parametrize("prose", ["shape: class", "shape: sql_table", "}", "{"])
def test_d2_prose_does_not_make_a_container_a_table(prose):
    text = f'net: Net {{\n  note: |md\n  {prose}\n  |\n  a: "A"\n  b: "B"\n  a -> b\n}}'
    nodes, edges = _d2(text)
    nodes.pop("note", None)
    assert nodes == {"net": ("Net", "process"), **AB}
    assert edges == [("a", "b", None)]


def test_d2_a_brace_in_the_name_of_an_edge_is_text():
    assert _d2('("a{" -> b)[0].style.stroke: red\na: "A"\nb: "B"')[0] == AB


def test_d2_the_shape_of_a_child_is_not_that_of_its_container():
    text = 'net: Net {\n  t: T {shape: class}\n  a: "A"\n  a -> t\n}'
    assert list(_d2(text)[0]) == ["net", "t", "a"]


@pytest.mark.parametrize(
    "line",
    [
        "p: Bob's {tooltip: it's good}",
        "p: P # it's {",
        "p: '{'",
        'p: "{" {tooltip: "}"}',
        "p -> a: it's # {",
        "style: {\n  x: y {\n  z: t\n  }\n  }",
        "direction: left",
    ],
)
def test_d2_braces_in_text_do_not_open_or_close_blocks(line):
    text = f'net: Net {{\n  {line}\n  shape: diamond\n}}\n"_": U'
    nodes, _ = _d2(text)
    assert nodes["net"] == ("Net", "decision") and nodes["_"] == ("U", "process")
    assert set(nodes) <= {"net", "p", "a", "_"}
    assert "direction" not in D2Parser().parse(text).metadata


def test_d2_the_parent_is_not_a_node():
    assert _d2('a: "A" {\n  _: x\n}\nb: "B"')[0] == AB
    assert '"_": ' in D2Renderer().render(DiagramIR(nodes=[Node("_", "U")]))


def test_d2_the_block_of_an_edge_holds_no_nodes():
    text = 'a: A\nb: B\na -> b: go {\n  source-arrowhead: 1\n  x: y {\n    z: t\n  }\n}'
    assert _d2(text + "\nb -> a") == (AB, [("a", "b", "go"), ("b", "a", None)])


def test_d2_an_edge_with_a_text_block_is_kept():
    assert _d2("a: A\nb: B\na -> b: |md\n  x: y\n|") == (AB, [("a", "b", None)])


def test_d2_a_text_block_that_never_ends_hides_one_line():
    assert _d2('c: |md\na: "A"\nb: "B"\na -> b') == (AB, [("a", "b", None)])


def test_d2_word_with_a_string_is_a_node_even_when_it_is_a_keyword():
    # as written up to 0.1.20
    assert _d2('label: "A"\nlabel -> icon')[0]["label"] == ("A", "process")


def test_d2_a_variable_in_a_label_is_kept():
    assert _d2("a: ${x} y {shape: oval}\na -> b: v${y}") == (
        {"a": ("${x} y", "start"), "b": ("b", "process")},
        [("a", "b", "v${y}")],
    )


@pytest.mark.parametrize("header", ["layers: {\n  one: {", "layers.one: {\n x {"])
def test_d2_boards_and_named_containers_are_read(header):
    text = header + '\n    a: "A"\n    b: "B"\n    a -> b\n  }\n}'
    assert _d2(text) == (AB, [("a", "b", None)])


def test_d2_title_is_a_comment_above_the_diagram():
    parse = D2Parser().parse
    assert parse('# The title\n# more\na: "A"').metadata["title"] == "The title"
    assert "title" not in parse('a: "A"\n# not a title').metadata
    diagram = _diagram("A")
    diagram.metadata["title"] = "one\nb -> c"
    assert _content(parse(D2Renderer().render(diagram))) == _content(diagram)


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
