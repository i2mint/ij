"""Tests for PlantUML, D2, and Graphviz renderers."""

import pytest
from ij.core import DiagramIR, Edge, EdgeType, Node, NodeType
from ij.renderers import PlantUMLRenderer, D2Renderer, GraphvizRenderer


def create_sample_diagram():
    """Create a sample diagram for testing."""
    diagram = DiagramIR(metadata={"title": "Test Process"})
    diagram.add_node(Node(id="n1", label="Start", node_type=NodeType.START))
    diagram.add_node(Node(id="n2", label="Process", node_type=NodeType.PROCESS))
    diagram.add_node(Node(id="n3", label="End", node_type=NodeType.END))
    diagram.add_edge(Edge(source="n1", target="n2"))
    diagram.add_edge(Edge(source="n2", target="n3"))
    return diagram


def test_plantuml_simple_diagram():
    """Test PlantUML rendering."""
    diagram = create_sample_diagram()
    renderer = PlantUMLRenderer()
    output = renderer.render(diagram)

    assert "@startuml" in output
    assert "@enduml" in output
    assert "title Test Process" in output
    assert "start" in output
    assert "stop" in output
    assert ":Process;" in output


def test_plantuml_without_skinparam():
    """Test PlantUML without styling."""
    diagram = create_sample_diagram()
    renderer = PlantUMLRenderer(use_skinparam=False)
    output = renderer.render(diagram)

    assert "skinparam" not in output
    assert "@startuml" in output


def test_d2_simple_diagram():
    """Test D2 rendering."""
    diagram = create_sample_diagram()
    renderer = D2Renderer()
    output = renderer.render(diagram)

    assert "# Test Process" in output
    assert 'n1: "Start"' in output
    assert "shape: oval" in output
    assert 'n2: "Process"' in output
    assert 'n3: "End"' in output
    assert "n1 -> n2" in output
    assert "n2 -> n3" in output


def test_d2_with_decision():
    """Test D2 rendering with decision nodes."""
    diagram = DiagramIR()
    diagram.add_node(Node(id="n1", label="Check", node_type=NodeType.DECISION))
    diagram.add_node(Node(id="n2", label="Yes path"))
    diagram.add_edge(Edge(source="n1", target="n2", label="Yes"))

    renderer = D2Renderer()
    output = renderer.render(diagram)

    assert "shape: diamond" in output
    assert 'n1 -> n2: "Yes"' in output


def test_d2_direction():
    """Test D2 direction conversion."""
    diagram = DiagramIR(metadata={"direction": "LR"})
    diagram.add_node(Node(id="n1", label="A"))

    renderer = D2Renderer()
    output = renderer.render(diagram)

    assert "direction: right" in output


def test_graphviz_simple_diagram():
    """Test Graphviz rendering."""
    diagram = create_sample_diagram()
    renderer = GraphvizRenderer()
    output = renderer.render(diagram)

    assert "digraph G {" in output
    assert "}" in output
    assert 'label="Test Process"' in output
    assert 'n1 [label="Start"' in output
    assert 'n2 [label="Process"' in output
    assert 'n3 [label="End"' in output
    assert "n1 -> n2" in output
    assert "n2 -> n3" in output


def test_graphviz_node_shapes():
    """Test Graphviz node shapes."""
    diagram = DiagramIR()
    diagram.add_node(Node(id="n1", label="Start", node_type=NodeType.START))
    diagram.add_node(Node(id="n2", label="Decide", node_type=NodeType.DECISION))
    diagram.add_node(Node(id="n3", label="Data", node_type=NodeType.DATA))

    renderer = GraphvizRenderer()
    output = renderer.render(diagram)

    assert "shape=oval" in output  # START
    assert "shape=diamond" in output  # DECISION
    assert "shape=cylinder" in output  # DATA


def test_graphviz_edge_types():
    """Test Graphviz edge types."""
    from ij.core import EdgeType

    diagram = DiagramIR()
    diagram.add_node(Node(id="n1", label="A"))
    diagram.add_node(Node(id="n2", label="B"))
    diagram.add_node(Node(id="n3", label="C"))

    diagram.add_edge(Edge(source="n1", target="n2", edge_type=EdgeType.CONDITIONAL))
    diagram.add_edge(Edge(source="n2", target="n3", edge_type=EdgeType.BIDIRECTIONAL))

    renderer = GraphvizRenderer()
    output = renderer.render(diagram)

    assert "style=dashed" in output  # CONDITIONAL
    assert "dir=both" in output  # BIDIRECTIONAL


def test_graphviz_with_labels():
    """Test Graphviz with edge labels."""
    diagram = DiagramIR()
    diagram.add_node(Node(id="n1", label="A"))
    diagram.add_node(Node(id="n2", label="B"))
    diagram.add_edge(Edge(source="n1", target="n2", label="Yes"))

    renderer = GraphvizRenderer()
    output = renderer.render(diagram)

    assert 'label="Yes"' in output


def test_graphviz_layout():
    """Test Graphviz layout engine selection."""
    diagram = create_sample_diagram()

    for layout in ["dot", "neato", "fdp", "circo"]:
        renderer = GraphvizRenderer(layout=layout)
        output = renderer.render(diagram)
        assert f'layout="{layout}"' in output


def test_all_renderers_produce_output():
    """Test that all renderers produce non-empty output."""
    diagram = create_sample_diagram()

    renderers = [
        PlantUMLRenderer(),
        D2Renderer(),
        GraphvizRenderer(),
    ]

    for renderer in renderers:
        output = renderer.render(diagram)
        assert len(output) > 0
        assert isinstance(output, str)


DOWN = "top to bottom direction"  # says too that this is no sequence diagram


def _plantuml(edges, *, nodes=(), **metadata):
    """The lines of a diagram, without styling; ``nodes`` are a, b and c when not given."""
    nodes = list(nodes) or [Node(id=x, label=x.upper()) for x in "abc"]
    diagram = DiagramIR(nodes=nodes, edges=edges, metadata=metadata)
    lines = PlantUMLRenderer(use_skinparam=False).render(diagram).split("\n")
    assert (lines[0], lines[-1]) == ("@startuml", "@enduml")
    return lines[1:-1]


def test_plantuml_writes_a_sequence_in_the_order_of_its_edges():
    assert _plantuml([Edge("c", "a"), Edge("a", "b")]) == [":C;", ":A;", ":B;"]


@pytest.mark.parametrize(
    "edges, arrows",
    [
        ([Edge("c", "a"), Edge("a", "b", label="yes")], ["c --> a", "a --> b : yes"]),
        ([Edge("a", "b"), Edge("a", "c")], ["a --> b", "a --> c"]),
        ([Edge("a", "c"), Edge("b", "c")], ["a --> c", "b --> c"]),
        ([Edge("a", "b"), Edge("b", "a")], ["a --> b", "b --> a"]),
        (
            [Edge("a", "b"), Edge("b", "c"), Edge("c", "b")],
            ["a --> b", "b --> c", "c --> b"],
        ),
        ([Edge("a", "a"), Edge("b", "c")], ["a --> a", "b --> c"]),
        ([Edge("a", "b")], ["a --> b"]),  # c stands alone
        (
            [Edge("a", "b"), Edge("a", "b"), Edge("b", "c")],
            ["a --> b"] * 2 + ["b --> c"],
        ),
        ([], []),
    ],
)
def test_plantuml_keeps_every_node_and_edge(edges, arrows):
    elements = [f'rectangle "{x.upper()}" as {x}' for x in "abc"]
    assert _plantuml(edges) == [DOWN, *elements, *arrows]


@pytest.mark.parametrize(
    "edge_type, arrow",
    [
        (EdgeType.CONDITIONAL, "a ..> b"),
        (EdgeType.BIDIRECTIONAL, "a <--> b"),
        (EdgeType.UNDIRECTED, "a -- b"),
    ],
)
def test_plantuml_arrow_of_each_edge_type(edge_type, arrow):
    edges = [Edge("a", "b", edge_type=edge_type), Edge("b", "c")]
    assert _plantuml(edges)[-2:] == [arrow, "b --> c"]


def test_plantuml_every_type_has_an_element_and_an_arrow():
    assert set(PlantUMLRenderer.NODE_SYNTAX) == set(NodeType)
    assert set(PlantUMLRenderer.ARROWS) == set(EdgeType)


@pytest.mark.parametrize(
    "node, element",
    [
        (Node("a", "Order arrives", NodeType.START), 'usecase "Order arrives" as a'),
        (Node("a", "End", NodeType.END), 'usecase "End" as a'),  # not at the end
        (Node("a", "Ok?", NodeType.DECISION), 'hexagon "Ok?" as a'),
    ],
)
def test_plantuml_sequence_that_would_lose_a_label_is_a_graph(node, element):
    nodes = [node, Node("b", "B")]
    lines = [DOWN, element, 'rectangle "B" as b', "a --> b"]
    assert _plantuml([Edge("a", "b")], nodes=nodes) == lines


def test_plantuml_goes_sideways_when_the_diagram_does():
    edges = [Edge("a", "b", label="yes")]
    assert _plantuml(edges, direction="LR")[0] == "left to right direction"
    assert _plantuml(edges, direction="TD")[0] == DOWN


def test_plantuml_ids_are_words_and_stay_distinct():
    nodes = [Node("a b", "1"), Node("a_b", "2"), Node("title", "3")]
    assert _plantuml([Edge("a b", "title"), Edge("a_b", "title")], nodes=nodes) == [
        DOWN,
        'rectangle "1" as a_b_2',
        'rectangle "2" as a_b',
        'rectangle "3" as title_',
        "a_b_2 --> title_",
        "a_b --> title_",
    ]


@pytest.mark.parametrize(
    "label, written",
    [
        ("Total: 5; R&D [50%]", "Total: 5; R&D [50%]"),
        ('say "hi"', "say <U+0022>hi<U+0022>"),
        ("C:\\new", "C:<U+005C>new"),
        ("two\nlines", r"two\nlines"),
        ("**bold**", "<U+002A><U+002A>bold<U+002A><U+002A>"),
        ("* item", "<U+002A> item"),
        ("a /' b", "a <U+002F>' b"),
        ("a >", "a <U+003E>"),
        (
            "%date() $x &#65; <b> x",
            "<U+0025>date() <U+0024>x <U+0026>#65; <U+003C>b> x",
        ),
    ],
)
def test_plantuml_text_is_shown_as_it_stands(label, written):
    """In a step, an element, an edge and the title (checked with PlantUML 1.2026.10)."""
    nodes = [Node("a", label), Node("b", "B")]
    sequence = _plantuml([Edge("a", "b")], nodes=nodes, title=label)
    assert sequence == [f"title {written}", "", f":{written};", ":B;"]
    graph = _plantuml([Edge("a", "b", label=label)], nodes=nodes)
    assert graph[1] == f'rectangle "{written}" as a'
    assert graph[-1] == f"a --> b : {written}"
