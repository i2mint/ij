"""The flow found in a text or in a Python function, and the types of its steps."""

import base64

import pytest

from ij.analyzers import PythonCodeAnalyzer
from ij.converters import EnhancedTextConverter, SimpleTextConverter
from ij.core import EdgeType, NodeType
from ij.importers.drawio import from_drawio_xml
from ij.parsers import MermaidParser


def _edges(diagram):
    """The edges as (source label, target label, edge label), once each."""
    labels = {node.id: node.label for node in diagram.nodes}
    assert diagram.validate()
    return sorted(
        (labels[e.source], labels[e.target], e.label or "") for e in diagram.edges
    )


def _labels(diagram):
    return [node.label for node in diagram.nodes]


# ------------------------------------------------------------------------- node types

STEPS = [
    ("Send email", NodeType.PROCESS),
    ("Notify the team", NodeType.PROCESS),
    ("Restart the job", NodeType.PROCESS),
    ("Recall the item", NodeType.PROCESS),
    ("Verify credentials", NodeType.DECISION),
    ("Validates input", NodeType.DECISION),
    ("check_user", NodeType.DECISION),
    ("checkUser", NodeType.DECISION),
    ("HTTPCheck", NodeType.DECISION),
    ("MySQLDatabase", NodeType.DATA),
    ("Write to datastore", NodeType.DATA),
    ("Startup", NodeType.START),
    ("Ready?", NodeType.DECISION),
    ("Saving results", NodeType.DATA),
    ("Two databases", NodeType.DATA),
    ("The end", NodeType.END),
    ("Completed", NodeType.END),
    ("Beginning", NodeType.START),
]


@pytest.mark.parametrize("converter", [SimpleTextConverter, EnhancedTextConverter])
@pytest.mark.parametrize("label, node_type", STEPS)
def test_step_types_come_from_whole_words(converter, label, node_type):
    diagram = converter().convert(f"First\n{label}\nLast")
    assert diagram.nodes[1].node_type == node_type


def test_mermaid_and_drawio_types_come_from_whole_words():
    diagram = MermaidParser().parse("flowchart TD\n a([Send it])\n b([Weekend end])")
    assert [n.node_type for n in diagram.nodes] == [NodeType.START, NodeType.END]

    cells = "".join(
        f'<mxCell id="{i}" value="{value}" style="rounded=1" vertex="1" parent="1"/>'
        for i, value in enumerate(["Send it", "Restart", "Start", "Stopped"], start=2)
    )
    page = f"<mxGraphModel><root>{cells}</root></mxGraphModel>"
    data = base64.b64encode(page.encode()).decode()
    diagram = from_drawio_xml(f"<mxfile><diagram>{data}</diagram></mxfile>")
    assert [n.node_type for n in diagram.nodes] == [
        NodeType.PROCESS,
        NodeType.PROCESS,
        NodeType.START,
        NodeType.END,
    ]


# ------------------------------------------------------------------------------- text


def _convert(text):
    return EnhancedTextConverter().convert(text)


def test_a_repeated_step_is_one_node():
    diagram = _convert("Load -> Work -> Load -> Work -> Stop here")
    assert _labels(diagram) == ["Load", "Work", "Stop here"]
    assert _edges(diagram) == [
        ("Load", "Work", ""),
        ("Work", "Load", ""),
        ("Work", "Stop here", ""),
    ]


@pytest.mark.parametrize(
    "text",
    [
        "If ready then go otherwise wait",
        "Load -> repeat until done -> Stop here",
    ],
)
def test_a_text_without_the_form_of_a_pattern_is_read_as_steps(text):
    diagram = _convert(text)
    assert _labels(diagram) == text.split(" -> ")
    assert len(diagram.edges) == len(diagram.nodes) - 1


def test_the_next_pattern_is_tried_when_one_does_not_fit():
    diagram = _convert("When asked then load -> [Parallel: A, B] -> C")
    assert _labels(diagram) == ["When asked then load", "A", "B", "C"]


def test_steps_before_a_decision_are_chained():
    text = "Begin work -> Load. Look at it. If good: Keep it, else: Drop it"
    assert _edges(_convert(text)) == [
        ("Begin work", "Load", ""),
        ("Load", "Look at it", ""),
        ("Look at it", "good", ""),
        ("good", "Drop it", "No"),
        ("good", "Keep it", "Yes"),
    ]


def test_a_condition_that_was_a_step_becomes_the_decision():
    diagram = _convert("Start -> ok if ok: A, else: B")
    assert _edges(diagram) == [("Start", "ok", ""), ("ok", "A", "Yes"), ("ok", "B", "No")]
    assert diagram.nodes[1].node_type == NodeType.DECISION


def test_a_branch_may_go_back_to_an_earlier_step():
    diagram = _convert("Ask -> Read if good: Keep it, else: Ask")
    assert ("good", "Ask", "No") in _edges(diagram)
    assert _labels(diagram) == ["Ask", "Read", "good", "Keep it"]


def test_steps_after_a_parallel_block_are_chained():
    assert _edges(_convert("Go -> [parallel: A, B] -> C -> D")) == [
        ("A", "C", ""),
        ("B", "C", ""),
        ("C", "D", ""),
        ("Go", "A", ""),
        ("Go", "B", ""),
    ]


def test_an_empty_parallel_block_is_passed_by():
    assert _edges(_convert("Go -> [parallel: ] -> C")) == [("Go", "C", "")]


def test_a_loop_keeps_its_edges():
    diagram = _convert("Load -> Look while data left: Process it")
    assert _edges(diagram) == [
        ("Load", "Look", ""),
        ("Look", "data left", ""),
        ("Process it", "data left", ""),
        ("data left", "Process it", "Continue"),
    ]


# ----------------------------------------------------------------------------- Python


def _flow(*lines):
    code = "\n".join(["def f(x):", *(f"    {line}" for line in lines)])
    return PythonCodeAnalyzer().analyze_function(code)


def test_both_branches_of_an_if_join():
    assert _edges(_flow("if x:", "    a()", "    b()", "else:", "    c()", "d()")) == [
        ("Start f", "x", ""),
        ("a()", "b()", ""),
        ("b()", "d()", ""),
        ("c()", "d()", ""),
        ("d()", "End f", ""),
        ("x", "a()", "Yes"),
        ("x", "c()", "No"),
    ]


def test_an_if_without_else_can_be_passed_by():
    assert _edges(_flow("if x:", "    a()", "d()")) == [
        ("Start f", "x", ""),
        ("a()", "d()", ""),
        ("d()", "End f", ""),
        ("x", "a()", "Yes"),
        ("x", "d()", "No"),
    ]


def test_elif_and_an_if_at_the_end():
    edges = _edges(_flow("if x:", "    a()", "elif y:", "    b()"))
    assert ("x", "y", "No") in edges and ("y", "End f", "No") in edges
    assert ("a()", "End f", "") in edges and ("b()", "End f", "") in edges


def test_return_and_raise_lead_to_the_end():
    lines = ["if x:", "    return 1", "if y:", "    raise E", "return 2", "a()"]
    assert _edges(_flow(*lines)) == [
        ("Return 1", "End f", ""),
        ("Return 2", "End f", ""),
        ("Start f", "x", ""),
        ("raise E", "End f", ""),
        ("x", "Return 1", "Yes"),
        ("x", "y", "No"),
        ("y", "Return 2", "No"),
        ("y", "raise E", "Yes"),
    ]


def test_loops_with_break_continue_and_return():
    diagram = _flow(
        "while x:",
        "    if a:",
        "        break",
        "    if b:",
        "        continue",
        "    if c:",
        "        return",
        "    d()",
        "e()",
    )
    assert _edges(diagram) == [
        ("Return", "End f", ""),
        ("Start f", "x", ""),
        ("a", "b", "No"),
        ("a", "break", "Yes"),
        ("b", "c", "No"),
        ("b", "continue", "Yes"),
        ("break", "e()", ""),
        ("c", "Return", "Yes"),
        ("c", "d()", "No"),
        ("continue", "x", "Continue"),
        ("d()", "x", "Continue"),
        ("e()", "End f", ""),
        ("x", "a", ""),
        ("x", "e()", ""),
    ]
    back = [e for e in diagram.edges if e.edge_type == EdgeType.CONDITIONAL]
    assert len(back) == 2


def test_a_for_loop_whose_body_returns_is_not_a_loop_back():
    edges = _edges(_flow("for i in x:", "    return i", "a()"))
    assert ("For i in x", "a()", "") in edges
    assert not any(target == "For i in x" and s != "Start f" for s, target, _ in edges)


def test_the_else_of_a_loop_is_passed_unless_it_breaks():
    edges = _edges(
        _flow("for i in x:", "    if i:", "        break", "else:", "    a()", "b()")
    )
    assert ("For i in x", "a()", "") in edges and ("a()", "b()", "") in edges
    assert ("break", "b()", "") in edges
    assert ("For i in x", "b()", "") not in edges


def test_an_endless_loop_is_left_by_break_and_return_only():
    edges = _edges(_flow("while True:", "    if a:", "        break", "b()"))
    assert ("break", "b()", "") in edges and ("True", "b()", "") not in edges
    diagram = _flow("while True:", "    a()", "b()")
    assert _labels(diagram) == ["Start f", "True", "a()"]
    assert _edges(diagram) == [
        ("Start f", "True", ""), ("True", "a()", ""), ("a()", "True", "Continue")
    ]  # fmt: skip


@pytest.mark.parametrize(
    "block",
    [
        ("try:", "    x = get()", "    break", "except E:", "    wait()"),
        ("with lock:", "    if done():", "        return x"),
        ("match get():", "    case 1:", "        break"),
    ],
)
def test_what_follows_a_loop_that_a_block_may_leave_is_kept(block):
    diagram = _flow("while True:", *(f"    {line}" for line in block), "use(x)")
    assert ("True", "use(x)", "") in _edges(diagram)
    assert _labels(diagram)[-1] == "End f"
