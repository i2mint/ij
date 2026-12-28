"""PlantUML diagram renderer.

A plain sequence of steps is written as an activity diagram (``start``, ``:step;``,
``stop``). That syntax has no free edges, so any other diagram (branches, labels on the
edges, cycles, several starts) is written with elements and arrows (``a --> b : yes``),
which hold every node and edge.
"""

from typing import Dict, List, Optional

from .._quoting import plantuml_ids, plantuml_text
from ..core import DiagramIR, Edge, EdgeType, Node, NodeType


class PlantUMLRenderer:
    """Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.

    PlantUML is the enterprise standard for comprehensive UML diagrams
    with support for 25+ diagram types.

    >>> from ij.core import DiagramIR, Edge, Node
    >>> nodes = [Node(id="a", label="A"), Node(id="b", label="B")]
    >>> render = PlantUMLRenderer(use_skinparam=False).render
    >>> print(render(DiagramIR(nodes=nodes, edges=[Edge("a", "b")])))
    @startuml
    :A;
    :B;
    @enduml
    >>> print(render(DiagramIR(nodes=nodes, edges=[Edge("a", "b", label="yes")])))
    @startuml
    top to bottom direction
    rectangle "A" as a
    rectangle "B" as b
    a --> b : yes
    @enduml
    """

    # Map node types to the elements of PlantUML that show their label
    NODE_SYNTAX: Dict[NodeType, str] = {
        NodeType.START: "usecase",  # an oval
        NodeType.END: "usecase",
        NodeType.PROCESS: "rectangle",
        NodeType.DECISION: "hexagon",
        NodeType.DATA: "database",
        NodeType.SUBPROCESS: "component",
        NodeType.CUSTOM: "rectangle",
    }

    ARROWS: Dict[EdgeType, str] = {
        EdgeType.DIRECT: "-->",
        EdgeType.CONDITIONAL: "..>",
        EdgeType.BIDIRECTIONAL: "<-->",
        EdgeType.UNDIRECTED: "--",
    }

    # The nodes that an activity diagram draws without their label, and the labels that
    # say no more than the drawing does
    ACTIVITY_TERMINI = {
        NodeType.START: ("start", {"start"}),
        NodeType.END: ("stop", {"end", "stop"}),
    }

    ACTIVITY_SKIN = [
        "skinparam ActivityFontSize 14",
        "skinparam ActivityBorderColor #2C3E50",
        "skinparam ActivityBackgroundColor #ECF0F1",
        "",
    ]
    GRAPH_SKIN = [
        "skinparam DefaultFontSize 14",
        "skinparam RectangleBorderColor #2C3E50",
        "skinparam RectangleBackgroundColor #ECF0F1",
        "",
    ]

    def __init__(self, use_skinparam: bool = True):
        """Initialize renderer.

        Args:
            use_skinparam: Whether to include modern styling
        """
        self.use_skinparam = use_skinparam

    def render(self, diagram: DiagramIR) -> str:
        """Render a DiagramIR to PlantUML syntax.

        Args:
            diagram: The diagram to render

        Returns:
            PlantUML syntax as a string
        """
        if not diagram.validate():
            raise ValueError("Invalid diagram structure")

        lines = ["@startuml"]
        if "title" in diagram.metadata:
            lines += [f"title {plantuml_text(str(diagram.metadata['title']))}", ""]

        steps = self._sequence(diagram)
        if steps is not None:
            lines += self.ACTIVITY_SKIN if self.use_skinparam else []
            lines += [self._render_step(node) for node in steps]
        else:
            lines += self.GRAPH_SKIN if self.use_skinparam else []
            lines += self._render_graph(diagram)

        lines.append("@enduml")
        return "\n".join(lines)

    def _sequence(self, diagram: DiagramIR) -> Optional[List[Node]]:
        """The nodes in order, when an activity diagram says all there is; else None."""
        nodes = {node.id: node for node in diagram.nodes}
        following = {
            edge.source: edge.target
            for edge in diagram.edges
            if edge.edge_type is EdgeType.DIRECT and not edge.label
        }
        if len(following) != len(diagram.edges) or len(nodes) != len(diagram.nodes):
            return None

        first = [node_id for node_id in nodes if node_id not in following.values()]
        steps = []
        while first and len(steps) < len(nodes):
            steps.append(nodes[first[0]])
            first = [following[first[0]]] if first[0] in following else []
        if len(steps) != len(nodes) or len(following) != max(len(nodes) - 1, 0):
            return None

        for position, node in enumerate(steps):
            if node.node_type is NodeType.DECISION:
                return None
            if node.node_type in self.ACTIVITY_TERMINI:
                place = 0 if node.node_type is NodeType.START else len(steps) - 1
                _, labels = self.ACTIVITY_TERMINI[node.node_type]
                if position != place or node.label.strip().lower() not in labels:
                    return None
        return steps

    def _render_step(self, node: Node) -> str:
        """Render a node of an activity diagram."""
        if node.node_type in self.ACTIVITY_TERMINI:
            return self.ACTIVITY_TERMINI[node.node_type][0]
        note = "\nnote right: Data storage" if node.node_type is NodeType.DATA else ""
        return f":{plantuml_text(node.label)};{note}"

    def _render_graph(self, diagram: DiagramIR) -> List[str]:
        """Render every node as an element, and every edge as an arrow."""
        ids = plantuml_ids(node.id for node in diagram.nodes)
        sideways = diagram.metadata.get("direction") in ("LR", "RL")
        # Always written: databases and arrows alone would be read as a sequence diagram
        direction = "left to right" if sideways else "top to bottom"
        return [
            f"{direction} direction",
            *(
                f'{self.NODE_SYNTAX[node.node_type]} "{plantuml_text(node.label)}"'
                f" as {ids[node.id]}"
                for node in diagram.nodes
            ),
            *(self._render_edge(edge, ids) for edge in diagram.edges),
        ]

    def _render_edge(self, edge: Edge, ids: Dict[str, str]) -> str:
        """Render an edge as an arrow."""
        label = f" : {plantuml_text(edge.label)}" if edge.label else ""
        arrow = self.ARROWS[edge.edge_type]
        return f"{ids[edge.source]} {arrow} {ids[edge.target]}{label}"

    def render_to_file(self, diagram: DiagramIR, filename: str) -> None:
        """Render diagram and save to file.

        Args:
            diagram: The diagram to render
            filename: Path to output file
        """
        content = self.render(diagram)
        with open(filename, "w") as f:
            f.write(content)
