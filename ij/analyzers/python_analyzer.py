"""Python code analyzer for reverse engineering diagrams.

Analyzes Python code to generate flowcharts, call graphs, and class diagrams
following research recommendations for code-to-diagram generation.
"""

import ast
from dataclasses import dataclass, field
from typing import List, NamedTuple, Optional, Sequence, Union

from ..core import DiagramIR, Edge, EdgeType, Node, NodeType


# Statements drawn as one step, with the ``break`` or ``return`` they may hold
_BLOCKS_IN_ONE_STEP = tuple(
    getattr(ast, name)
    for name in ("Try", "TryStar", "With", "AsyncWith", "AsyncFor", "Match")
    if hasattr(ast, name)
)


class _OpenEnd(NamedTuple):
    """Where the flow goes on from: a node, and the label of the edge that will leave it."""

    node: Node
    label: Optional[str] = None


@dataclass
class _Jumps:
    """The open ends of the statements that leave a block early."""

    exits: List[_OpenEnd] = field(default_factory=list)  # return, raise
    breaks: List[_OpenEnd] = field(default_factory=list)
    continues: List[_OpenEnd] = field(default_factory=list)


class PythonCodeAnalyzer:
    """Analyze Python code to generate diagrams.

    Supports:
    - Function call graphs
    - Control flow diagrams
    - Class relationship diagrams
    """

    def __init__(self):
        """Initialize analyzer."""
        self.node_counter = 0

    def analyze_function(
        self, code: str, function_name: Optional[str] = None
    ) -> DiagramIR:
        """Analyze a Python function to create a flowchart.

        Args:
            code: Python source code
            function_name: Specific function to analyze (None = first function)

        Returns:
            DiagramIR representation of the function's control flow

        Example:
            >>> code = '''
            ... def process_order(order):
            ...     if order.is_valid():
            ...         save_to_database(order)
            ...         send_confirmation(order)
            ...     else:
            ...         send_error_notification(order)
            ... '''
            >>> analyzer = PythonCodeAnalyzer()
            >>> diagram = analyzer.analyze_function(code)
        """
        tree = ast.parse(code)

        # Find the target function
        func_def = None
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if function_name is None or node.name == function_name:
                    func_def = node
                    break

        if func_def is None:
            raise ValueError(
                f"Function {function_name or 'not found'} in provided code"
            )

        diagram = DiagramIR(
            metadata={"title": f"Control Flow: {func_def.name}", "type": "function"}
        )

        # Create start node
        start_node = self._create_node(f"Start {func_def.name}", NodeType.START)
        diagram.add_node(start_node)

        # Analyze function body
        jumps = _Jumps()
        ends = self._analyze_block(
            func_def.body, [_OpenEnd(start_node)], diagram, jumps
        )

        # Create end node, where the body and every return lead (if the function ends)
        ends = [*ends, *jumps.exits]
        if ends:
            self._add_step(f"End {func_def.name}", ends, diagram, NodeType.END)

        return diagram

    def analyze_class(self, code: str, class_name: Optional[str] = None) -> DiagramIR:
        """Analyze a Python class to create a class diagram.

        Args:
            code: Python source code
            class_name: Specific class to analyze (None = first class)

        Returns:
            DiagramIR representation of the class structure
        """
        tree = ast.parse(code)

        # Find the target class
        class_def = None
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                if class_name is None or node.name == class_name:
                    class_def = node
                    break

        if class_def is None:
            raise ValueError(f"Class {class_name or 'not found'} in provided code")

        diagram = DiagramIR(
            metadata={"title": f"Class: {class_def.name}", "type": "class"}
        )

        # Class node
        methods = []
        attributes = []

        for item in class_def.body:
            if isinstance(item, ast.FunctionDef):
                methods.append(item.name)
            elif isinstance(item, ast.Assign):
                for target in item.targets:
                    if isinstance(target, ast.Name):
                        attributes.append(target.id)

        class_label = f"{class_def.name}\\n"
        if attributes:
            class_label += f"Attributes: {', '.join(attributes)}\\n"
        if methods:
            class_label += f"Methods: {', '.join(methods[:5])}"
            if len(methods) > 5:
                class_label += "..."

        class_node = self._create_node(class_label, NodeType.PROCESS)
        diagram.add_node(class_node)

        # Add inheritance relationships
        for base in class_def.bases:
            if isinstance(base, ast.Name):
                base_node = self._create_node(base.id, NodeType.PROCESS)
                diagram.add_node(base_node)
                diagram.add_edge(
                    Edge(
                        source=base_node.id,
                        target=class_node.id,
                        label="inherits",
                    )
                )

        return diagram

    def analyze_module_calls(self, code: str) -> DiagramIR:
        """Analyze function calls in a module to create a call graph.

        Args:
            code: Python source code

        Returns:
            DiagramIR representation of function call relationships
        """
        tree = ast.parse(code)

        diagram = DiagramIR(metadata={"title": "Call Graph", "type": "calls"})

        # Extract all function definitions
        functions = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                functions[node.name] = node

        # Analyze calls in each function
        for func_name, func_def in functions.items():
            caller_node = self._get_or_create_function_node(func_name, diagram)

            # Find all function calls
            for node in ast.walk(func_def):
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        callee_name = node.func.id  # Use .id for ast.Name
                        callee_node = self._get_or_create_function_node(
                            callee_name, diagram
                        )
                        # Add edge if not already present
                        edge_exists = any(
                            e.source == caller_node.id and e.target == callee_node.id
                            for e in diagram.edges
                        )
                        if not edge_exists:
                            diagram.add_edge(
                                Edge(source=caller_node.id, target=callee_node.id)
                            )

        return diagram

    # The flow of control. Each ``_analyze_*`` method takes the open ends that lead to a
    # statement, links them to it, and returns the open ends it leaves for the next one.

    def _analyze_block(
        self,
        stmts: Sequence[ast.stmt],
        ends: List[_OpenEnd],
        diagram: DiagramIR,
        jumps: _Jumps,
    ) -> List[_OpenEnd]:
        """Analyze statements in sequence, up to the one that no path goes past."""
        for stmt in stmts:
            if not ends:
                break
            ends = self._analyze_statement(stmt, ends, diagram, jumps)
        return ends

    def _analyze_statement(
        self,
        stmt: ast.stmt,
        ends: List[_OpenEnd],
        diagram: DiagramIR,
        jumps: _Jumps,
    ) -> List[_OpenEnd]:
        """Analyze a single statement and add to diagram."""
        if isinstance(stmt, ast.If):
            return self._analyze_if(stmt, ends, diagram, jumps)
        elif isinstance(stmt, ast.While):
            condition = self._expr_to_string(stmt.test)
            return self._analyze_loop(
                condition, stmt, ends, diagram, jumps, label="Continue"
            )
        elif isinstance(stmt, ast.For):
            target = self._expr_to_string(stmt.target)
            iter_expr = self._expr_to_string(stmt.iter)
            return self._analyze_loop(
                f"For {target} in {iter_expr}", stmt, ends, diagram, jumps
            )

        node = self._add_step(self._step_label(stmt), ends, diagram)
        if isinstance(stmt, (ast.Return, ast.Raise)):
            jumps.exits.append(_OpenEnd(node))
        elif isinstance(stmt, ast.Break):
            jumps.breaks.append(_OpenEnd(node))
        elif isinstance(stmt, ast.Continue):
            jumps.continues.append(_OpenEnd(node))
        else:
            return [_OpenEnd(node)]
        return []

    def _analyze_if(
        self, stmt: ast.If, ends: List[_OpenEnd], diagram: DiagramIR, jumps: _Jumps
    ) -> List[_OpenEnd]:
        """Analyze an if statement: both branches lead to what follows it."""
        decision_node = self._add_step(
            self._expr_to_string(stmt.test), ends, diagram, NodeType.DECISION
        )
        open_ends = []
        for branch, label in ((stmt.body, "Yes"), (stmt.orelse, "No")):
            open_ends += self._analyze_block(
                branch, [_OpenEnd(decision_node, label)], diagram, jumps
            )
        return open_ends

    def _analyze_loop(
        self,
        title: str,
        stmt: Union[ast.For, ast.While],
        ends: List[_OpenEnd],
        diagram: DiagramIR,
        jumps: _Jumps,
        *,
        label: Optional[str] = None,
    ) -> List[_OpenEnd]:
        """Analyze a loop: its body leads back to it, with edges labelled ``label``."""
        loop_node = self._add_step(title, ends, diagram, NodeType.DECISION)
        loop_jumps = _Jumps(exits=jumps.exits)
        body_ends = self._analyze_block(
            stmt.body, [_OpenEnd(loop_node)], diagram, loop_jumps
        )
        for end in [*body_ends, *loop_jumps.continues]:
            diagram.add_edge(
                Edge(
                    source=end.node.id,
                    target=loop_node.id,
                    edge_type=EdgeType.CONDITIONAL,
                    label=end.label or label,
                )
            )
        test = getattr(stmt, "test", None)
        is_endless = (  # ``while True``, if all its ways out are drawn
            isinstance(test, ast.Constant)
            and test.value
            and not any(
                isinstance(node, _BLOCKS_IN_ONE_STEP) for node in ast.walk(stmt)
            )
        )
        finished = [] if is_endless else [_OpenEnd(loop_node)]
        finished = self._analyze_block(stmt.orelse, finished, diagram, jumps)
        return [*finished, *loop_jumps.breaks]

    def _step_label(self, stmt: ast.stmt) -> str:
        """The label of a statement that is one step of the flow."""
        if isinstance(stmt, ast.Return):
            value = f" {self._expr_to_string(stmt.value)}" if stmt.value else ""
            return f"Return{value}"
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            args = ", ".join(map(self._expr_to_string, stmt.value.args))
            return f"{self._expr_to_string(stmt.value.func)}({args})"
        return self._stmt_to_string(stmt)

    def _add_step(
        self,
        label: str,
        ends: List[_OpenEnd],
        diagram: DiagramIR,
        node_type: NodeType = NodeType.PROCESS,
    ) -> Node:
        """Add a node, and an edge to it from each open end."""
        node = self._create_node(label, node_type)
        diagram.add_node(node)
        for end in ends:
            diagram.add_edge(Edge(end.node.id, node.id, label=end.label))
        return node

    def _create_node(self, label: str, node_type: NodeType = NodeType.PROCESS) -> Node:
        """Create a node with unique ID."""
        node_id = f"n{self.node_counter}"
        self.node_counter += 1
        return Node(id=node_id, label=label, node_type=node_type)

    def _get_or_create_function_node(self, func_name: str, diagram: DiagramIR) -> Node:
        """Get existing function node or create new one."""
        # Check if node exists
        for node in diagram.nodes:
            if node.label == func_name:
                return node

        # Create new node
        node = self._create_node(func_name, NodeType.SUBPROCESS)
        diagram.add_node(node)
        return node

    def _expr_to_string(self, expr: ast.expr) -> str:
        """Convert AST expression to string."""
        try:
            return ast.unparse(expr)
        except AttributeError:
            # Python < 3.9 fallback
            if isinstance(expr, ast.Name):
                return expr.id
            elif isinstance(expr, ast.Constant):
                return str(expr.value)
            elif isinstance(expr, ast.Attribute):
                return f"{self._expr_to_string(expr.value)}.{expr.attr}"
            elif isinstance(expr, ast.Call):
                func = self._expr_to_string(expr.func)
                return f"{func}(...)"
            else:
                return "<expr>"

    def _stmt_to_string(self, stmt: ast.stmt) -> str:
        """Convert AST statement to string."""
        try:
            return ast.unparse(stmt)[:50]
        except AttributeError:
            return f"{stmt.__class__.__name__}"
