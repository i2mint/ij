"""D2 diagram parser.

Parses D2 (Terrastruct) syntax to DiagramIR, completing bidirectional
support for the modern D2 format.
"""

import re
import warnings
from typing import Dict, List, Optional, Tuple

from .._quoting import D2_KEYWORDS, unquoted
from ..core import DiagramIR, Edge, EdgeType, Node, NodeType


class D2ParseWarning(UserWarning):
    """Warns that part of a D2 line could not be interpreted and was dropped."""


_STRING = r'"(?:\\.|[^"\\])*"' r"|'[^']*'"

# An id: a quoted string, or a run of characters (spaces and single hyphens included)
_ID = (
    rf"""(?:{_STRING}|[^\s"'|:;{{}}\[\]()<>#*&!@.-]"""
    r"""(?:[^"'|:;{}\[\]()<>#*\n-]|-(?![->]))*)"""
)

# A label: a quoted string, or everything up to a block or a comment. ``@file`` is an
# import, and ``null`` removes the node.
_LABEL = (
    rf"""(?:{_STRING}|(?!null\s*(?:\#|$)|[\s"'|;{{}}\[#@])"""
    r"""(?:(?!\s\#)(?:\$\{[^{}]*\}|[^;{}]))+)"""
)

_NODE_PATTERN = re.compile(rf"(?P<id>{_ID})\s*:\s*(?P<label>{_LABEL})\s*(?P<rest>.*)")

_ARROW = r"<->|->|--"

_EDGE_PATTERN = re.compile(
    rf"(?P<source>{_ID})\s*(?P<arrow>{_ARROW})\s*(?P<target>{_ID})"
    rf"(?:\s*:\s*(?P<label>{_LABEL}))?\s*(?P<rest>.*)"
)

_SHAPE_PATTERN = re.compile(r"\bshape:\s*[\"']?([\w-]+)")

# A text block (``n1: |md``), which goes on until the same bars, on this line or a later one
_TEXT_BLOCK_PATTERN = re.compile(
    rf"(?P<key>(?:{_STRING}|[^\"'|:])*):\s*(?P<bars>\|+[^\w\s|]?)(?P<text>.*)"
)

# A string starts where a value or an id does: the apostrophe of ``Bob's`` is a letter
_STRING_TOKEN = re.compile(rf"(^|[:;.{{(\[>-])\s*(?:{_STRING})")

# What a line opens a block for, when it is not a node with a label
_BLOCK_KEY_PATTERN = re.compile(rf"(?P<id>{_ID})\s*(?::\s*)?\{{")

# Shapes whose block lists fields
_SHAPES_WITH_FIELDS = {"sql_table", "class"}

# Boards: blocks named by a keyword that hold nodes
_BOARDS = {"layers", "scenarios", "steps"}

# What an open block belongs to, when not to a node: something that holds no nodes
# (properties, fields), or a container without a label
_SKIPPED, _CONTAINER = object(), None


def _depth_change(line: str) -> int:
    """How many more blocks a line opens than it closes.

    >>> _depth_change('a: "{" {'), _depth_change("} # {"), _depth_change("a: {shape: oval}")
    (1, -1, 0)
    """
    line = re.sub(r"(?:^|\s)#.*", "", _STRING_TOKEN.sub(r"\1", line))
    return line.count("{") - line.count("}")


def _text(token: str) -> str:
    """The text of an id or a label, which may be quoted.

    >>> print(_text('"a \\\\"b\\\\""'), _text("'c'"), _text("d e "))
    a "b" c d e
    """
    if token.startswith('"'):
        return unquoted(token[1:-1])
    return token[1:-1] if token.startswith("'") else token.strip()


def _sets_a_property(node_id: str) -> bool:
    """Whether an unquoted key names a property (of a node, or of the diagram).

    >>> _sets_a_property("n1.style.fill"), _sets_a_property("n1")
    (True, False)
    """
    return any(part.strip().lower() in D2_KEYWORDS for part in node_id.split("."))


class D2Parser:
    """Parse D2 syntax to DiagramIR.

    Supports basic D2 syntax including:
    - Node definitions with shapes and labels
    - Edge connections with labels
    - Direction metadata
    """

    # Shape to NodeType mapping
    SHAPE_TO_TYPE = {
        "oval": NodeType.START,  # Could be START or END, we'll infer
        "rectangle": NodeType.PROCESS,
        "diamond": NodeType.DECISION,
        "cylinder": NodeType.DATA,
    }

    def __init__(self):
        """Initialize parser."""
        self.nodes: Dict[str, Node] = {}
        self.edges: List[Edge] = []
        self.metadata: Dict = {}

    def parse(self, d2_text: str) -> DiagramIR:
        """Parse D2 syntax to DiagramIR.

        Args:
            d2_text: D2 diagram source

        Returns:
            DiagramIR representation

        Example:
            >>> parser = D2Parser()
            >>> d2_code = '''
            ... n1: "Start" {
            ...   shape: oval
            ... }
            ... n2: "Process" {
            ...   shape: rectangle
            ... }
            ... n1 -> n2
            ... '''
            >>> diagram = parser.parse(d2_code)
        """
        self.nodes = {}
        self.edges = []
        self.metadata = {}

        lines = d2_text.strip().split("\n")
        i = 0
        blocks = []  # what each open block belongs to: a node id, _SKIPPED or _CONTAINER

        while i < len(lines):
            line = lines[i].strip()

            # Skip empty lines and comments
            if not line or line.startswith("#"):
                # A comment above everything else is the title
                is_above = not (self.nodes or self.edges or self.metadata)
                if line.startswith("#") and is_above:
                    title = line[1:].strip()
                    if title and not title.startswith(" "):
                        self.metadata["title"] = title
                i += 1
                continue

            change = _depth_change(line)
            owner = blocks[-1] if blocks else None
            opened = owner  # what a block that this line opens belongs to
            i += 1

            text_block = _TEXT_BLOCK_PATTERN.fullmatch(line)
            if text_block:  # its lines are prose
                bars = text_block["bars"][::-1]
                rest = [text_block["text"], *lines[i:]]
                end = next((n for n, text in enumerate(rest) if bars in text), None)
                change = 0
                if end is not None:
                    i += end
                    change = _depth_change(rest[end].split(bars, 1)[1])
                opened = _SKIPPED
                line = text_block["key"]  # an edge, or nothing more to read

            if change < 0:
                del blocks[change:]
            if owner == _SKIPPED or line.startswith("("):  # ``(a -> b)[0].style: ...``
                blocks += [_SKIPPED] * change
                continue

            # Check for direction
            if not blocks and line.startswith("direction:"):
                direction = line.split(":", 1)[1].strip()
                self.metadata["direction"] = self._convert_direction(direction)
                continue

            # Check for the shape of the node this block is about
            shape_match = _SHAPE_PATTERN.match(line)
            if shape_match:
                if owner in self.nodes:
                    self.nodes[owner].node_type = self._node_type(shape_match)
                blocks += [_SKIPPED] * change
                continue

            if change > 0 and self._lists_fields(line, lines[i:]):
                opened = _SKIPPED

            # Check for node definition
            node_match = _NODE_PATTERN.match(line)
            if node_match:
                node_id, label = _text(node_match["id"]), _text(node_match["label"])
                block = node_match["rest"]
                has_block = block.startswith("{")
                is_word_with_string = not blocks and re.match(r'\w+:\s*"', line)
                if (
                    not is_word_with_string
                    and node_match["id"][0] not in "\"'"
                    and _sets_a_property(node_id)
                ):
                    blocks += [_SKIPPED] * change
                    continue

                if has_block or node_id not in self.nodes:
                    shape_match = _SHAPE_PATTERN.search(block) if has_block else None
                    self.nodes[node_id] = Node(
                        id=node_id, label=label, node_type=self._node_type(shape_match)
                    )
                blocks += [_SKIPPED if opened == _SKIPPED else node_id] * change
                continue

            # Check for edge
            edge_match = self._parse_edge_line(line)
            if edge_match:
                source, target, label, edge_type, is_chain = edge_match
                if is_chain:
                    warnings.warn(
                        f"D2 edge chain not supported, only the first link was "
                        f"kept: {line!r}",
                        D2ParseWarning,
                        stacklevel=2,
                    )
                # Ensure nodes exist
                if source not in self.nodes:
                    self.nodes[source] = Node(
                        id=source, label=source, node_type=NodeType.PROCESS
                    )
                if target not in self.nodes:
                    self.nodes[target] = Node(
                        id=target, label=target, node_type=NodeType.PROCESS
                    )

                self.edges.append(
                    Edge(source=source, target=target, label=label, edge_type=edge_type)
                )
                opened = _SKIPPED
            elif change > 0 and opened != _SKIPPED:
                key_match = _BLOCK_KEY_PATTERN.match(line)
                key = key_match["id"] if key_match else "style"
                is_board = key.split(".")[0].strip() in _BOARDS
                is_property = _sets_a_property(key) and not is_board
                opened = _SKIPPED if is_property else _CONTAINER

            blocks += [opened] * change

        # Infer START/END for oval nodes
        self._infer_start_end()

        # Build diagram
        diagram = DiagramIR(metadata=self.metadata)
        for node in self.nodes.values():
            diagram.add_node(node)
        for edge in self.edges:
            diagram.add_edge(edge)

        return diagram

    def _parse_edge_line(
        self, line: str
    ) -> Optional[Tuple[str, str, Optional[str], EdgeType, bool]]:
        """Parse an edge line, such as ``n1 -> n2: "label" {style.stroke-dash: 3}``.

        Returns: (source, target, label, edge_type, is_chain) or None, where is_chain
            says that another link follows (D2 chains them, this parser reads one)
        """
        match = _EDGE_PATTERN.match(line)
        if not match:
            return None

        edge_type = {
            "->": EdgeType.DIRECT,
            "--": EdgeType.UNDIRECTED,
            "<->": EdgeType.BIDIRECTIONAL,
        }[match["arrow"]]
        if edge_type == EdgeType.DIRECT and "stroke-dash" in match["rest"]:
            edge_type = EdgeType.CONDITIONAL
        return (
            _text(match["source"]),
            _text(match["target"]),
            _text(match["label"]) if match["label"] else None,
            edge_type,
            bool(re.match(_ARROW, match["rest"])),
        )

    @staticmethod
    def _lists_fields(line: str, lines_after: List[str]) -> bool:
        """Whether the block that ``line`` opens is that of a table or of a class."""
        depth, bars = 1, None
        for text in [line.rsplit("{", 1)[-1], *lines_after]:
            text_block = None if bars else _TEXT_BLOCK_PATTERN.fullmatch(text.strip())
            if text_block:
                bars, text = text_block["bars"][::-1], text_block["text"]
            if bars:  # prose, up to the bars
                if bars not in text:
                    continue
                text, bars = text.split(bars, 1)[1], None
            shape = _SHAPE_PATTERN.match(text.strip()) if depth == 1 else None
            if shape and shape.group(1) in _SHAPES_WITH_FIELDS:
                return True
            depth += _depth_change(text.strip())
            if depth <= 0:
                break
        return False

    def _node_type(self, shape_match: Optional[re.Match]) -> NodeType:
        """The type of a node, given the match of its shape (if it says one)."""
        shape = shape_match and shape_match.group(1)
        return self.SHAPE_TO_TYPE.get(shape, NodeType.PROCESS)

    def _convert_direction(self, d2_direction: str) -> str:
        """Convert D2 direction to Mermaid direction."""
        direction_map = {
            "down": "TD",
            "up": "BT",
            "right": "LR",
            "left": "RL",
        }
        return direction_map.get(d2_direction, "TD")

    def _infer_start_end(self):
        """Infer which oval nodes are START vs END based on edges."""
        # Nodes with no incoming edges are likely START
        # Nodes with no outgoing edges are likely END
        incoming = set()
        outgoing = set()

        for edge in self.edges:
            outgoing.add(edge.source)
            incoming.add(edge.target)

        for node_id, node in self.nodes.items():
            if node.node_type == NodeType.START:  # oval nodes
                if node_id in outgoing and node_id not in incoming:
                    node.node_type = NodeType.START
                elif node_id in incoming and node_id not in outgoing:
                    node.node_type = NodeType.END
                elif node_id not in outgoing and node_id not in incoming:
                    # Isolated oval, default to START
                    node.node_type = NodeType.START

    def parse_file(self, filename: str) -> DiagramIR:
        """Parse D2 file to DiagramIR.

        Args:
            filename: Path to D2 file

        Returns:
            DiagramIR representation
        """
        with open(filename, "r") as f:
            return self.parse(f.read())
