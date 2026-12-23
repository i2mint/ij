"""Enhanced text to DiagramIR converter with better NLP.

Provides more sophisticated text parsing with support for:
- Conditional branches
- Parallel flows
- Loop detection
- Better natural language understanding
"""

import re
from typing import Iterable, List, Optional
from .._node_types import mentions
from ..core import DiagramIR, Edge, EdgeType, Node, NodeType


class EnhancedTextConverter:
    """Enhanced text-to-diagram converter with NLP capabilities.

    Supports:
    - Conditional branches (if/else)
    - Parallel flows (parallel keyword)
    - Loops (while, repeat)
    - Better keyword detection
    - Multiple sentence formats
    """

    def __init__(self):
        """Initialize converter."""
        self.node_counter = 0
        self.nodes_created = {}

    def convert(self, text: str, title: Optional[str] = None) -> DiagramIR:
        """Convert enhanced text to DiagramIR.

        Args:
            text: Input text describing a process/flow
            title: Optional diagram title

        Returns:
            DiagramIR representation

        Examples:
            >>> converter = EnhancedTextConverter()
            >>> # Conditional
            >>> diagram = converter.convert("Start -> Check user. If authenticated: Show dashboard, else: Show login")
            >>> # Parallel
            >>> diagram = converter.convert("Start -> [parallel: Process A, Process B] -> End")
        """
        diagram = DiagramIR()
        if title:
            diagram.metadata["title"] = title

        self.node_counter = 0
        self.nodes_created = {}

        # Detect and handle different patterns. A text may contain the words of a pattern
        # without having its form: the parser then says so, and the next one is tried.
        for is_candidate, parse in (
            (self._contains_conditional, self._parse_conditional),
            (self._contains_parallel, self._parse_parallel),
            (self._contains_loop, self._parse_loop),
        ):
            if is_candidate(text) and parse(text, diagram):
                return diagram

        self._parse_simple(text, diagram)
        return diagram

    def _contains_conditional(self, text: str) -> bool:
        """Check if text contains conditional logic."""
        return bool(
            re.search(
                r"\b(if|when|unless|whether)\b.*\b(then|else|otherwise)\b",
                text,
                re.IGNORECASE,
            )
        )

    def _contains_parallel(self, text: str) -> bool:
        """Check if text contains parallel flows."""
        return bool(re.search(r"\[parallel:", text, re.IGNORECASE))

    def _contains_loop(self, text: str) -> bool:
        """Check if text contains loops."""
        return bool(re.search(r"\b(while|repeat|loop|until)\b", text, re.IGNORECASE))

    def _parse_conditional(self, text: str, diagram: DiagramIR) -> bool:
        """Parse text with conditional branches. False if it does not have the form."""
        # Pattern: "... If condition: action1, else: action2 ..."
        pattern = r"(.+?)\s+[Ii]f\s+(.+?):\s*([^,]+),?\s*else:\s*(.+?)(?:\s*->|\s*\.|$)"
        match = re.search(pattern, text)
        if not match:
            return False
        before, condition, true_action, false_action = map(str.strip, match.groups())

        previous = self._add_steps_before(before, diagram)
        decision_node = self._add_step(condition, diagram, NodeType.DECISION)
        decision_node.node_type = NodeType.DECISION  # it may have been a step before
        if previous and previous is not decision_node:
            self._link(previous, decision_node, diagram)
        for action, label in ((true_action, "Yes"), (false_action, "No")):
            self._link(decision_node, self._add_step(action, diagram), diagram, label)
        return True

    def _parse_parallel(self, text: str, diagram: DiagramIR) -> bool:
        """Parse text with parallel flows. False if it does not have the form."""
        # Pattern: "[parallel: A, B, C]"
        match = re.search(r"\[parallel:\s*([^\]]+)\]", text, re.IGNORECASE)
        if not match:
            return False

        previous = self._add_steps(self._split_steps(text[: match.start()]), diagram)
        parallel_nodes = []
        for step in filter(None, map(str.strip, match.group(1).split(","))):
            node = self._add_step(step, diagram)
            parallel_nodes.append(node)
            if previous:
                self._link(previous, node, diagram)

        # The parallel steps join at the first step after them
        steps_after = self._split_steps(text[match.end() :])
        if steps_after:
            join = self._add_step(steps_after[0], diagram)
            for node in parallel_nodes or filter(None, [previous]):
                self._link(node, join, diagram)
            self._add_steps(steps_after[1:], diagram, previous=join)
        return True

    def _parse_loop(self, text: str, diagram: DiagramIR) -> bool:
        """Parse text with loops. False if it does not have the form."""
        # Pattern: "... while condition: action ..."
        pattern = r"(.+?)\s+(?:while|repeat|loop)\s+(.+?):\s*(.+?)(?:\s*->|\s*\.|$)"
        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            return False
        before, condition, action = map(str.strip, match.groups())

        previous = self._add_steps_before(before, diagram)
        decision_node = self._add_step(condition, diagram, NodeType.DECISION)
        if previous:
            self._link(previous, decision_node, diagram)
        action_node = self._add_step(action, diagram)
        self._link(decision_node, action_node, diagram, "Continue")
        self._link(action_node, decision_node, diagram, edge_type=EdgeType.CONDITIONAL)
        return True

    def _parse_simple(self, text: str, diagram: DiagramIR) -> None:
        """Parse simple linear flow."""
        steps = self._split_steps(text)
        types = [self._infer_type(s, i, len(steps)) for i, s in enumerate(steps)]
        self._add_steps(steps, diagram, types=types)

    @staticmethod
    def _split_steps(text: str) -> List[str]:
        """The steps of a linear flow: split at arrows, line breaks and sentence ends."""
        parts = re.split(r"\s*->\s*|\s*→\s*|\n|\.(?:\s|$)", text)
        return [part.strip() for part in parts if part.strip()]

    def _add_steps_before(self, before: str, diagram: DiagramIR) -> Optional[Node]:
        """Add the steps that lead to a decision; a lone "Start" is left out."""
        if before.lower() in ["start", "begin"]:
            return None
        return self._add_steps(self._split_steps(before), diagram)

    def _add_steps(
        self,
        steps: Iterable[str],
        diagram: DiagramIR,
        *,
        previous: Optional[Node] = None,
        types: Iterable[Optional[NodeType]] = (),
    ) -> Optional[Node]:
        """Add steps that follow each other (and ``previous``). Returns the last one."""
        types = iter(types)
        for step in steps:
            node = self._add_step(step, diagram, next(types, None))
            if previous:
                self._link(previous, node, diagram)
            previous = node
        return previous

    def _add_step(
        self, label: str, diagram: DiagramIR, node_type: Optional[NodeType] = None
    ) -> Node:
        """The node of a step, added to the diagram the first time the step is met."""
        is_new = label not in self.nodes_created
        node = self._create_node(label, node_type)
        if is_new:
            diagram.add_node(node)
        return node

    @staticmethod
    def _link(
        source: Node,
        target: Node,
        diagram: DiagramIR,
        label: Optional[str] = None,
        *,
        edge_type: EdgeType = EdgeType.DIRECT,
    ) -> None:
        """Add an edge, unless the diagram has it (steps may be repeated)."""
        edge = Edge(source.id, target.id, label=label, edge_type=edge_type)
        if edge not in diagram.edges:
            diagram.add_edge(edge)

    def _create_node(self, label: str, node_type: Optional[NodeType] = None) -> Node:
        """Create a node with unique ID."""
        # Check if we've already created this node
        if label in self.nodes_created:
            return self.nodes_created[label]

        node_id = f"n{self.node_counter}"
        self.node_counter += 1

        if node_type is None:
            node_type = self._infer_type(label, 0, 1)

        node = Node(id=node_id, label=label, node_type=node_type)
        self.nodes_created[label] = node
        return node

    def _infer_type(self, text: str, index: int, total: int) -> NodeType:
        """Infer node type from text content."""
        # Check for explicit keywords (order matters)
        if mentions(
            text, ["start", "startup", "begin", "initialize", "open", "launch"]
        ):
            return NodeType.START
        elif mentions(text, ["end", "finish", "complete", "close", "done"]):
            return NodeType.END
        elif "?" in text or mentions(
            text, ["if", "decide", "check", "verify", "validate", "whether", "when"]
        ):
            return NodeType.DECISION
        elif mentions(text, ["database", "datastore", "store", "save", "persist"]):
            return NodeType.DATA
        elif mentions(text, ["subprocess", "subroutine", "call"]):
            return NodeType.SUBPROCESS

        # Use position as hint
        if index == 0 and total > 1:
            return NodeType.START
        elif index == total - 1 and total > 1:
            return NodeType.END

        return NodeType.PROCESS
