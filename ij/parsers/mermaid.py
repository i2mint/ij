"""Mermaid diagram parser.

Converts Mermaid syntax back to DiagramIR, enabling bidirectional conversion.

Lines the parser cannot interpret are *reported* rather than dropped: each one
is recorded in ``MermaidParser.unparsed_lines`` and raised as a
``MermaidParseWarning`` (or, with ``strict=True``, a ``ValueError``). Silently
discarding them used to turn generator drift into a silently wrong diagram --
e.g. an LLM emitting ``check_user --|Yes|--> show_dashboard`` instead of
``check_user -->|Yes| show_dashboard`` cost both the edge and the
``check_user{...}`` decision node it referenced, with no signal at all.
"""

import re
import warnings
from typing import Dict, List

from .._node_types import mentions
from .._quoting import mermaid_label
from ..core import DiagramIR, Edge, EdgeType, Node, NodeType


class MermaidParseWarning(UserWarning):
    """Warns that a Mermaid line could not be interpreted and was skipped."""


class MermaidParser:
    """Parses Mermaid flowchart syntax to DiagramIR.

    Supports basic flowchart syntax including:
    - Node definitions with various shapes, standalone or inline on an edge line,
      before or after the first use of the node (the last label and shape win)
    - Edge connections with labels, including chained edges
    - Title metadata

    A line matching none of the above is reported instead of being dropped:
    see ``unparsed_lines`` and the ``strict`` argument.

    Attributes:
        strict: Whether an unparseable line raises instead of warning
        nodes: Nodes found by the last parse, keyed by node id
        edges: Edges found by the last parse
        metadata: Diagram-level metadata (title, direction) from the last parse
        unparsed_lines: Lines the last parse could not interpret
    """

    # Pattern for flowchart declaration ('graph' is Mermaid's legacy synonym)
    FLOWCHART_PATTERN = re.compile(r"(?:flowchart|graph)\s+(TD|TB|LR|BT|RL)")

    # Pattern for title
    TITLE_PATTERN = re.compile(r"title:\s*(.+)")

    # Valid Mermaid lines that carry no IR content (comments, subgraph
    # bookkeeping, styling directives). Recognized explicitly so that they are
    # skipped quietly instead of being reported as unparseable.
    IGNORED_LINE_PATTERN = re.compile(
        r"^(?:"
        r"%%"  # comment
        r"|(?:subgraph|direction|style|classDef|class|click|linkStyle)\s"
        r"|end\s*$"  # subgraph terminator
        r")"
    )

    # Node shapes, in match order: (opening delimiter, closing delimiter, type).
    # Single source of truth for both NODE_PATTERNS and ENDPOINT_PATTERN.
    NODE_SHAPES = [
        ("([", "])", NodeType.START),  # Stadium: n1([Label])
        ("{", "}", NodeType.DECISION),  # Rhombus: n1{Label}
        ("[(", ")]", NodeType.DATA),  # Cylindrical: n1[(Label)]
        ("[[", "]]", NodeType.SUBPROCESS),  # Subroutine: n1[[Label]]
        ("[", "]", NodeType.PROCESS),  # Rectangle: n1[Label]
    ]

    # Pattern for node with shape. A label in double quotes may hold the closing delimiter
    NODE_PATTERNS = [
        (
            re.compile(rf'(\w+){re.escape(opening)}("[^"]*"|.+?){re.escape(closing)}'),
            node_type,
        )
        for opening, closing, node_type in NODE_SHAPES
    ]

    # A node id carrying no shape; Mermaid allows a bare `n1` on its own line
    BARE_ID_PATTERN = re.compile(r"\w+")

    # One endpoint of an edge: a node id with an optional inline shape, as in
    # `check_user{Is user authenticated?}`
    ENDPOINT_PATTERN = re.compile(
        r"\w+(?:"
        + "|".join(
            re.escape(opening) + ".+?" + re.escape(closing)
            for opening, closing, _ in NODE_SHAPES
        )
        + r")?"
    )

    # Link arrows, longest first so the alternation below is unambiguous
    ARROW_TO_EDGE_TYPE = {
        "<-->": EdgeType.BIDIRECTIONAL,
        "-.->": EdgeType.CONDITIONAL,
        "-->": EdgeType.DIRECT,
        "---": EdgeType.UNDIRECTED,  # an open link: a --- b
    }

    _ARROWS = "|".join(re.escape(arrow) for arrow in ARROW_TO_EDGE_TYPE)

    # An edge link: an arrow with an optional `|label|`. Used with re.split, so
    # an edge line becomes [endpoint, arrow, label, endpoint, arrow, label, ...]
    LINK_PATTERN = re.compile(rf'\s*({_ARROWS})(?:\|("[^"]*"|[^|]*)\|)?\s*')

    # Non-canonical link spellings, normalized to the `ARROW|label|` form before
    # parsing. The first is *invalid* Mermaid but a frequent LLM drift (observed
    # from gpt-4o-mini: `check_user --|Yes|--> show_dashboard`); the other two
    # are valid Mermaid alternatives to `-->|label|`.
    LINK_NORMALIZATIONS = [
        (re.compile(r"--\|([^|]*)\|(-->|-\.->)"), r"\2|\1|"),  # a --|L|--> b
        (
            re.compile(r"--\s+([^|>]+?)\s+(-->|---)"),
            r"\2|\1|",
        ),  # a -- L --> b, a -- L --- b
        (re.compile(r"-\.\s+([^|>]+?)\s+\.->"), r"-.->|\1|"),  # a -. L .-> b
    ]

    # A stadium-shaped node whose label reads like a terminus is an END, not a
    # START (Mermaid uses the same shape for both)
    END_LABEL_WORDS = ("end", "finish", "complete", "done")

    def __init__(self, *, strict: bool = False):
        """Initialize parser.

        Args:
            strict: If True, raise ValueError on a line that cannot be parsed
                instead of warning and skipping it
        """
        self.strict = strict
        self.nodes: Dict[str, Node] = {}
        self.edges: List[Edge] = []
        self.metadata: Dict = {}
        self.unparsed_lines: List[str] = []

    def parse(self, mermaid_text: str) -> DiagramIR:
        """Parse Mermaid syntax to DiagramIR.

        Args:
            mermaid_text: Mermaid flowchart syntax

        Returns:
            DiagramIR representation

        Raises:
            ValueError: If ``strict`` is set and a line cannot be parsed

        Example:
            >>> parser = MermaidParser()
            >>> diagram = parser.parse('''flowchart TD
            ...     start([Start]) --> check{Ok?}
            ...     check --|Yes|--> done([Done])''')
            >>> [(node.id, node.node_type.value) for node in diagram.nodes]
            [('start', 'start'), ('check', 'decision'), ('done', 'end')]
            >>> [(edge.source, edge.target, edge.label) for edge in diagram.edges]
            [('start', 'check', None), ('check', 'done', 'Yes')]
        """
        self.nodes = {}
        self.edges = []
        self.metadata = {}
        self.unparsed_lines = []

        lines = mermaid_text.strip().split("\n")

        for lineno, raw_line in enumerate(lines, start=1):
            line = raw_line.strip()
            if (
                not line
                or line.startswith("---")
                or self.IGNORED_LINE_PATTERN.match(line)
            ):
                continue

            # Check for title
            title_match = self.TITLE_PATTERN.match(line)
            if title_match:
                self.metadata["title"] = self._title_text(title_match.group(1).strip())
                continue

            # Check for flowchart declaration
            flowchart_match = self.FLOWCHART_PATTERN.match(line)
            if flowchart_match:
                # TB is the other name of TD: one of them is enough for the renderers
                self.metadata["direction"] = flowchart_match.group(1).replace(
                    "TB", "TD"
                )
                continue

            # Try to parse as edge, then as node
            if self._parse_edge(line, lineno) or self._parse_node(line):
                continue

            self._report_unparsed(line, lineno)

        # Build DiagramIR
        diagram = DiagramIR(metadata=self.metadata)
        for node in self.nodes.values():
            diagram.add_node(node)
        for edge in self.edges:
            diagram.add_edge(edge)

        return diagram

    def _parse_node(self, line: str) -> bool:
        """Parse a standalone node definition.

        Args:
            line: Line containing node definition

        Returns:
            True if successfully parsed, False otherwise
        """
        # At the start of the line first: what looks like a node further on may be label text
        for find in (re.Pattern.match, re.Pattern.search):
            for pattern, node_type in self.NODE_PATTERNS:
                match = find(pattern, line)
                if match:
                    # ... so it may add a node, but not rename one
                    if match.start() == 0 or match.group(1) not in self.nodes:
                        self._add_node(match.group(1), match.group(2), node_type)
                    return True

        # A bare id on its own line declares a node labelled by its id
        if self.BARE_ID_PATTERN.fullmatch(line):
            self._mention_node(line)
            return True

        return False

    #: Quoted text. An apostrophe only quotes a whole label: in ``[Don't stop]`` it is
    #: a letter like any other, as is a double quote that never closes.
    _QUOTED_PATTERN = re.compile(r"\"[^\"]*\"|(?<=[(\[{])'[^']*'(?=[)\]}])")

    #: A node label: quoted text, or a bracketed run (one nesting level deep)
    _LABEL_PATTERN = re.compile(
        r"[(\[{]'[^']*'[)\]}]|\"[^\"]*\"|\[(?:[^\[\]]|\[[^\[\]]*\])*\]"
        r"|\{[^{}]*\}|\((?:[^()]|\([^()]*\))*\)"
    )

    #: Delimiters that open / close a node label
    _OPENERS = "([{"
    _CLOSERS = ")]}"

    def _split_links(self, line: str) -> List[str]:
        """Split a line on link arrows that sit outside node labels.

        Like ``LINK_PATTERN.split`` (``[endpoint, arrow, label, endpoint, ...]``)
        but an arrow-looking run inside ``[...]``, ``(...)``, ``{...}`` or a
        quoted string is label text, not a link: ``a[Load --- Save] --> b`` is
        one edge.

        Args:
            line: A (normalized) edge line

        Returns:
            The alternating endpoint / arrow / label parts, as ``re.split`` gives
        """
        parts, start, i, depth = [], 0, 0, 0
        while i < len(line):
            char = line[i]
            quoted = self._QUOTED_PATTERN.match(line, i)
            if quoted:
                i = quoted.end()
                continue
            if char in self._OPENERS:
                depth += 1
            elif char in self._CLOSERS:
                depth = max(depth - 1, 0)
            elif depth == 0:
                match = self.LINK_PATTERN.match(line, i)
                if match and match.group(1):
                    parts += [line[start:i], match.group(1), match.group(2)]
                    start = i = match.end()
                    continue
            i += 1
        return parts + [line[start:]]

    def _parse_edge(self, line: str, lineno: int = 0) -> bool:
        """Parse an edge definition, including chains and inline node shapes.

        Args:
            line: Line containing one or more edge connections
            lineno: Its 1-based position, for reporting

        Returns:
            True if the line was handled (parsed, or reported as unparseable
            because it has a link but not valid endpoints), False if it has no
            link at all
        """
        parts = self._split_links(self._normalize_links(line))
        endpoints, arrows, labels = parts[0::3], parts[1::3], parts[2::3]
        if not arrows:
            return False

        endpoints = [endpoint.strip() for endpoint in endpoints]
        if not all(self.ENDPOINT_PATTERN.fullmatch(e) for e in endpoints):
            # A real link with a malformed side: report it rather than let the
            # node parser quietly keep half the line
            self._report_unparsed(line, lineno)
            return True

        node_ids = [self._resolve_endpoint(e) for e in endpoints]
        for source, target, arrow, label in zip(node_ids, node_ids[1:], arrows, labels):
            self.edges.append(
                Edge(
                    source=source,
                    target=target,
                    label=mermaid_label(label.strip()) if label else None,
                    edge_type=self.ARROW_TO_EDGE_TYPE.get(arrow, EdgeType.DIRECT),
                )
            )

        return True

    def _normalize_links(self, line: str) -> str:
        """Rewrite non-canonical link spellings to the `ARROW|label|` form.

        Node labels (inside brackets or quotes) are shielded first, so that
        ``a[Load --- Save]`` is not mistaken for a ``-- L ---`` link.

        Args:
            line: Line to normalize

        Returns:
            The line with every known link-label variant canonicalized
        """
        shielded: List[str] = []

        def shield(match):
            shielded.append(match.group(0))
            return f"\x00{len(shielded) - 1}\x00"

        line = self._LABEL_PATTERN.sub(shield, line)
        for pattern, replacement in self.LINK_NORMALIZATIONS:
            line = pattern.sub(replacement, line)
        return re.sub(r"\x00(\d+)\x00", lambda m: shielded[int(m.group(1))], line)

    def _resolve_endpoint(self, endpoint: str) -> str:
        """Resolve an edge endpoint to a node id, defining the node if needed.

        Args:
            endpoint: Endpoint text, e.g. `check_user` or `check_user{Ok?}`

        Returns:
            The node id the endpoint refers to
        """
        for pattern, node_type in self.NODE_PATTERNS:
            match = pattern.fullmatch(endpoint)
            if match:
                self._add_node(match.group(1), match.group(2), node_type)
                return match.group(1)

        self._mention_node(endpoint)
        return endpoint

    @staticmethod
    def _title_text(title: str) -> str:
        """The text of a title, which may be a quoted YAML string."""
        if len(title) > 1 and title[0] == title[-1] == '"':
            return re.sub(r"\\(.)", r"\1", title[1:-1])
        return title

    def _add_node(self, node_id: str, label: str, node_type: NodeType) -> None:
        """Register a node written with a shape; the last one written wins.

        Args:
            node_id: Node identifier
            label: Node label
            node_type: Shape-derived node type; a START whose label reads like a
                terminus (see END_LABEL_WORDS) is recorded as an END
        """
        label = mermaid_label(label)
        if node_type == NodeType.START and mentions(label, self.END_LABEL_WORDS):
            node_type = NodeType.END

        self.nodes[node_id] = Node(id=node_id, label=label, node_type=node_type)

    def _mention_node(self, node_id: str) -> None:
        """Register a node written as its bare id, which is its label until a shape is seen."""
        self.nodes.setdefault(
            node_id, Node(id=node_id, label=node_id, node_type=NodeType.PROCESS)
        )

    def _report_unparsed(self, line: str, lineno: int) -> None:
        """Record and surface a line the parser could not interpret.

        Args:
            line: The offending line
            lineno: Its 1-based position in the parsed text

        Raises:
            ValueError: If ``strict`` is set
        """
        self.unparsed_lines.append(line)
        message = (
            f"Could not parse Mermaid line {lineno}: {line!r}. "
            "The line was skipped, so the diagram is incomplete."
        )
        if self.strict:
            raise ValueError(message)
        warnings.warn(message, MermaidParseWarning, stacklevel=3)

    def parse_file(self, filename: str) -> DiagramIR:
        """Parse Mermaid file to DiagramIR.

        Args:
            filename: Path to Mermaid file

        Returns:
            DiagramIR representation
        """
        with open(filename, "r") as f:
            return self.parse(f.read())
