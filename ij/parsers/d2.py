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
    rf"""(?:{_STRING}|[^\s"'|:;{{}}\[\]<>#*&!@.-]"""
    r"""(?:[^"'|:;{}\[\]<>#*\n-]|-(?![->]))*)"""
)

# A label: a quoted string, or everything up to a block or a comment
_LABEL = rf"""(?:{_STRING}|[^\s"'|;{{}}\[#](?:(?!\s\#)[^;{{}}])*)"""

_NODE_PATTERN = re.compile(rf"(?P<id>{_ID})\s*:\s*(?P<label>{_LABEL})\s*(?P<rest>.*)")

_ARROW = r"<->|->|--"

_EDGE_PATTERN = re.compile(
    rf"(?P<source>{_ID})\s*(?P<arrow>{_ARROW})\s*(?P<target>{_ID})"
    rf"(?:\s*:\s*(?P<label>{_LABEL}))?\s*(?P<rest>.*)"
)

_SHAPE_PATTERN = re.compile(r"\bshape:\s*[\"']?([\w-]+)")

# The start of a text block (``n1: |md``), which ends with the same bars
_TEXT_BLOCK_PATTERN = re.compile(r":\s*(\|+[^\w\s|]?)\w*$")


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

            # Check for direction
            if line.startswith("direction:"):
                direction = line.split(":", 1)[1].strip()
                self.metadata["direction"] = self._convert_direction(direction)
                i += 1
                continue

            # Skip a text block: its lines are prose
            text_block = _TEXT_BLOCK_PATTERN.search(line)
            if text_block:
                i += 1
                while i < len(lines) and not lines[i].rstrip().endswith(
                    text_block.group(1)[::-1]
                ):
                    i += 1
                i += 1
                continue

            # Check for node definition
            node_match = _NODE_PATTERN.match(line)
            if node_match:
                i += 1
                node_id, label = _text(node_match["id"]), _text(node_match["label"])
                block = node_match["rest"]
                is_word_with_string = re.match(r'\w+:\s*"', line)
                if (
                    not is_word_with_string
                    and node_match["id"][0] not in "\"'"
                    and _sets_a_property(node_id)
                ):
                    continue

                if not block.startswith("{"):
                    if node_id not in self.nodes:
                        self.nodes[node_id] = Node(
                            id=node_id, label=label, node_type=NodeType.PROCESS
                        )
                    continue

                # Parse node properties
                if "}" not in block:
                    while i < len(lines):
                        prop_line = lines[i].strip()
                        i += 1
                        if prop_line == "}":
                            break
                        if prop_line.startswith("shape:"):
                            block = prop_line
                shape = _SHAPE_PATTERN.search(block)
                node_type = self.SHAPE_TO_TYPE.get(
                    shape and shape.group(1), NodeType.PROCESS
                )
                self.nodes[node_id] = Node(id=node_id, label=label, node_type=node_type)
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
                i += 1
                continue

            i += 1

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
