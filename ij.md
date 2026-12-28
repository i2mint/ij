> built 2026-12-28 10:28 UTC from f479f92 (master) · ij 0.1.24. Details: build_info.json

# index.html.md

# ij - Idea Junction

**Connect vague ideas and evolve them to fully functional systems**

Idea Junction (ij) is a bidirectional diagramming system that enables seamless movement between natural language, visual diagrams, and code. Built on research into modern diagramming tools and best practices, it provides a foundation for transforming ideas into structured, analyzable diagrams.

## Features

### Phase 1 (Core) ✅

- **Text-to-Diagram Conversion**: Convert simple text descriptions into diagrams
- **Intermediate Representation (IR)**: AST-like structure for bidirectional conversion
- **Graph Analysis**: Powered by NetworkX for path finding, cycle detection, and graph manipulation
- **Mermaid Support**: Full rendering support for GitHub-native diagrams
- **CLI & Python API**: Use as a command-line tool or integrate into your Python projects
- **Type-Safe**: Full type hints and validation

### Phase 2 (Bidirectional & Multi-Format) ✅

- **Mermaid Parser**: Parse Mermaid diagrams back to IR (true bidirectional conversion)
- **PlantUML Renderer**: Export to PlantUML for enterprise UML diagrams
- **D2 Renderer**: Export to D2 (Terrastruct) for modern, beautiful diagrams
- **Graphviz Renderer**: Export to DOT format with multiple layout engines
- **Enhanced Text Converter**: Support for conditionals, parallel flows, and loops
- **Format Conversion**: Convert between Mermaid, PlantUML, D2, and Graphviz

### Phase 3 (AI & Code Analysis) ✅

- **AI/LLM Integration**: Natural language to diagrams using OpenAI API (10-20x faster)
- **Python Code Analysis**: Reverse engineer flowcharts from Python functions
- **Call Graph Generation**: Visualize function dependencies
- **Class Diagrams**: Generate from Python classes with inheritance
- **Iterative Refinement**: Conversational diagram improvement with AI
- **Hybrid Workflows**: Combine code analysis with AI enhancement

### Phase 4 (Advanced Features) ✅

- **Bidirectional D2**: Parse and render D2 diagrams (complete format support)
- **Sequence Diagrams**: Generate Mermaid sequence diagrams for interactions
- **Interaction Analysis**: Extract sequence diagrams from code and text
- **Diagram Transformations**: Simplify, filter, merge, and optimize diagrams
- **Cycle Detection**: Find circular dependencies and loops
- **Subgraph Extraction**: Extract relevant portions of large diagrams
- **Multi-Format Workflows**: Seamlessly convert between all supported formats
- **Statistics & Analysis**: Comprehensive diagram metrics and insights

## Installation

```bash
pip install ij
```

Or install from source:

```bash
git clone https://github.com/i2mint/ij
cd ij
pip install -e .
```

## Quick Start

### Command Line

```bash
# Convert text to Mermaid diagram
ij "Start -> Process data -> Make decision -> End"

# Save to file
ij "Step 1 -> Step 2 -> Step 3" -o diagram.mmd

# Specify direction
ij "A -> B -> C" -d LR -o horizontal.mmd

# Read from file
ij -f process.txt -o output.mmd
```

### Python API

```python
from ij import text_to_mermaid

# Simple conversion
mermaid = text_to_mermaid("Start -> Process -> End")
print(mermaid)
```

Output:

``

### Manual Diagram Creation

```python
from ij import DiagramIR, Node, Edge, NodeType, MermaidRenderer

# Create diagram programmatically
diagram = DiagramIR(metadata={"title": "My Process"})

diagram.add_node(Node(id="start", label="Start", node_type=NodeType.START))
diagram.add_node(Node(id="process", label="Do work", node_type=NodeType.PROCESS))
diagram.add_node(Node(id="end", label="End", node_type=NodeType.END))

diagram.add_edge(Edge(source="start", target="process"))
diagram.add_edge(Edge(source="process", target="end"))

# Render to Mermaid
renderer = MermaidRenderer(direction="LR")
print(renderer.render(diagram))
```

### Graph Analysis

```python
from ij import DiagramIR, Node, Edge
from ij.graph_ops import GraphOperations

# Create a workflow
diagram = DiagramIR()
diagram.add_node(Node(id="a", label="Start"))
diagram.add_node(Node(id="b", label="Task 1"))
diagram.add_node(Node(id="c", label="Task 2"))
diagram.add_node(Node(id="d", label="End"))

diagram.add_edge(Edge(source="a", target="b"))
diagram.add_edge(Edge(source="b", target="c"))
diagram.add_edge(Edge(source="c", target="d"))
diagram.add_edge(Edge(source="a", target="d"))  # Shortcut path

# Find all paths
paths = GraphOperations.find_paths(diagram, "a", "d")
print(f"Found {len(paths)} paths")  # Output: Found 2 paths

# Get topological order
order = GraphOperations.topological_sort(diagram)
print(order)  # Output: ['a', 'b', 'c', 'd']

# Simplify (remove redundant edges)
simplified = GraphOperations.simplify_diagram(diagram)
```

## Architecture

Based on comprehensive research into bidirectional diagramming systems, ij uses:

- **AST-based IR**: Core data structure for diagram representation
- **Graph Model**: NetworkX for analysis and transformation
- **Extensible Renderers**: Pluggable output formats (Mermaid, PlantUML, D2, etc.)
- **Text-based DSL**: Git-friendly, version-controllable diagram source

```default
Natural Language → DiagramIR → Mermaid/PlantUML/D2
                      ↓
                  NetworkX Graph
                      ↓
                Analysis & Transformation
```

## Node Types

ij supports several node types with automatic inference:

- `START`: Beginning of a process (stadium shape in Mermaid)
- `END`: End of a process (stadium shape)
- `PROCESS`: Processing step (rectangle)
- `DECISION`: Decision point (diamond)
- `DATA`: Data storage (cylinder)
- `SUBPROCESS`: Sub-process (double rectangle)

Keywords like “Start”, “End”, “decide”, “database” automatically set the correct type.

## Examples

See the [examples/](examples/) directory for comprehensive usage examples:

```bash
# Phase 1: Basic features
python examples/basic_usage.py

# Phase 2: Bidirectional conversion and multiple formats
python examples/phase2_features.py
```

**Phase 1 Examples:**

- Simple text-to-diagram conversion
- Manual diagram creation
- Graph analysis (path finding, topological sort)
- Different diagram directions
- Natural language processing
- Saving diagrams to files

**Phase 2 Examples:**

- Bidirectional conversion (Mermaid ↔ IR)
- Multi-format rendering (Mermaid, PlantUML, D2, Graphviz)
- Enhanced text conversion with conditionals
- Parallel flows and loops
- Format conversion workflows
- Complex workflow examples

**Phase 3 Examples:**

- Python code → flowchart diagrams
- Call graph generation
- Class diagram generation
- AI-powered natural language → diagram
- Iterative refinement with AI
- Hybrid code + AI workflows

See [PHASE2.md](PHASE2.md) and [PHASE3.md](PHASE3.md) for complete documentation.

## Viewing Diagrams

Generated Mermaid diagrams can be viewed in:

1. **GitHub/GitLab** - Paste in markdown files (native support)
2. **Mermaid Live Editor** - https://mermaid.live/
3. **VS Code** - Install Mermaid preview extension
4. **Command line** - Use `mmdc` (Mermaid CLI)

Example in markdown:

```markdown
```mermaid
flowchart TD
    A[Start] --> B{Decision?}
    B -->|Yes| C[Process]
    B -->|No| D[Skip]
    C --> E[End]
    D --> E
```
```

## Development

### Running Tests

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

All tests should pass:

```default
71 passed in 1.41s
```

Test breakdown:

- Phase 1: 26 tests (core, renderers, converters, graph operations)
- Phase 2: 26 tests (parsers, new renderers, enhanced converter)
- Phase 3: 19 tests (AI mocks, Python analyzer, +2 optional real API tests)

**Note:** AI tests use mocks by default. For real OpenAI API tests:

```bash
export OPENAI_API_KEY=your-key
pytest tests/test_llm_converter.py -v  # Includes real API tests
```

### Code Quality

```bash
# Run linter
ruff check ij/

# Format code
ruff format ij/
```

## Roadmap

### Phase 1 (Core Foundation) ✅

- Core DiagramIR architecture
- Mermaid renderer
- NetworkX integration
- CLI interface
- Basic text-to-diagram conversion
- Comprehensive tests (26 tests)

### Phase 2 (Bidirectional & Multi-Format) ✅

- Mermaid parser (Mermaid → IR bidirectional)
- PlantUML renderer
- D2 renderer
- Graphviz/DOT renderer
- Enhanced text converter (conditionals, parallel, loops)
- Comprehensive tests (52 total tests)
- Multi-format examples

### Phase 3 (AI & Code Analysis) ✅

- AI/LLM integration with OpenAI API
- Python code-to-diagram reverse engineering
- Function flowchart generation
- Call graph visualization
- Class diagram generation
- Iterative refinement with AI
- Comprehensive tests (71 total tests, including AI mocks)
- Optional real API tests

### Phase 4 (Future)

- Visual editor integration
- Real-time collaboration (CRDT-based)
- Java/JavaScript code analysis
- Additional parsers (PlantUML, D2 → IR)
- Web-based interactive editor
- Local LLM support (Ollama, etc.)
- Sequence diagram generation

## Research Foundation

This project is built on comprehensive research into:

- Diagram-as-code languages (Mermaid, PlantUML, D2, Graphviz)
- Python libraries (NetworkX, diagrams, graphviz)
- JavaScript frameworks (React Flow, Cytoscape.js)
- Bidirectional editing patterns
- AI-powered generation
- Technical architecture patterns

See [misc/REASEARCH.md](misc/REASEARCH.md) for the full research report.

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

MIT License - see LICENSE file for details

## Links

- **Repository**: https://github.com/i2mint/ij
- **Issues**: https://github.com/i2mint/ij/issues
- **Mermaid Docs**: https://mermaid.js.org
- **NetworkX Docs**: https://networkx.org

---

**Idea Junction** - From vague ideas to fully functional systems


# api.html.md

# API reference

| [`ij`](_autosummary/ij.html.md#module-ij)   | Idea Junction - Connect vague ideas and evolve them to fully functional systems.   |
|-----------------------------------------------------------------|------------------------------------------------------------------------------------|


# _autosummary/ij.html.md

# ij

Idea Junction - Connect vague ideas and evolve them to fully functional systems.

A bidirectional diagramming system that enables seamless movement between
natural language, visual diagrams, and code.

### Functions

| [`quick_export`](_autosummary/ij.html.md#ij.quick_export)(diagram, output_path[, format, ...])   | Quick export diagram to image.                                      |
|------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`register_plugin`](_autosummary/ij.html.md#ij.register_plugin)(plugin)                             | Register plugin with global manager.                                |
| [`register_transform`](_autosummary/ij.html.md#ij.register_transform)(name)                            | Decorator to register a transform function.                         |
| [`serve_diagram`](_autosummary/ij.html.md#ij.serve_diagram)(diagram[, port, theme, ...])          | Quickly serve a diagram in browser.                                 |
| [`text_to_mermaid`](_autosummary/ij.html.md#ij.text_to_mermaid)(text[, title, direction])           | Convert text description to Mermaid diagram (convenience function). |
| [`analyze_package_json`](_autosummary/ij.html.md#ij.analyze_package_json)(file_path)                     | Analyze package.json to show dependency graph.                      |

### Classes

| [`DiagramIR`](_autosummary/ij.html.md#ij.DiagramIR)([nodes, edges, metadata])               | Intermediate Representation for diagrams.                                          |
|----------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`Node`](_autosummary/ij.html.md#ij.Node)(id, label[, node_type, metadata])            | Represents a node in the diagram IR.                                               |
| [`Edge`](_autosummary/ij.html.md#ij.Edge)(source, target[, label, edge_type, ...])     | Represents an edge in the diagram IR.                                              |
| [`NodeType`](_autosummary/ij.html.md#ij.NodeType)(\*values)                                | Types of nodes in a diagram.                                                       |
| [`EdgeType`](_autosummary/ij.html.md#ij.EdgeType)(\*values)                                | Types of edges connecting nodes.                                                   |
| [`SimpleTextConverter`](_autosummary/ij.html.md#ij.SimpleTextConverter)()                             | Simple rule-based text to diagram converter.                                       |
| [`EnhancedTextConverter`](_autosummary/ij.html.md#ij.EnhancedTextConverter)()                           | Enhanced text-to-diagram converter with NLP capabilities.                          |
| [`MermaidRenderer`](_autosummary/ij.html.md#ij.MermaidRenderer)([direction])                      | Renders DiagramIR to Mermaid syntax.                                               |
| [`PlantUMLRenderer`](_autosummary/ij.html.md#ij.PlantUMLRenderer)([use_skinparam])                 | Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows. |
| [`D2Renderer`](_autosummary/ij.html.md#ij.D2Renderer)([layout])                              | Renders DiagramIR to D2 syntax.                                                    |
| [`GraphvizRenderer`](_autosummary/ij.html.md#ij.GraphvizRenderer)([layout, graph_type])            | Renders DiagramIR to Graphviz DOT syntax.                                          |
| [`SequenceDiagramRenderer`](_autosummary/ij.html.md#ij.SequenceDiagramRenderer)()                         | Render DiagramIR as Mermaid sequence diagram.                                      |
| [`InteractionAnalyzer`](_autosummary/ij.html.md#ij.InteractionAnalyzer)()                             | Analyze code or text to identify interaction patterns for sequence diagrams.       |
| [`MermaidParser`](_autosummary/ij.html.md#ij.MermaidParser)(\*[, strict])                       | Parses Mermaid flowchart syntax to DiagramIR.                                      |
| [`D2Parser`](_autosummary/ij.html.md#ij.D2Parser)()                                        | Parse D2 syntax to DiagramIR.                                                      |
| [`GraphOperations`](_autosummary/ij.html.md#ij.GraphOperations)()                                 | Graph manipulation and analysis using NetworkX.                                    |
| [`PythonCodeAnalyzer`](_autosummary/ij.html.md#ij.PythonCodeAnalyzer)()                              | Analyze Python code to generate diagrams.                                          |
| [`DiagramTransforms`](_autosummary/ij.html.md#ij.DiagramTransforms)()                               | Transform and optimize diagram structures.                                         |
| [`DiagramValidator`](_autosummary/ij.html.md#ij.DiagramValidator)()                                | Validate diagrams against various rules.                                           |
| [`DiagramLinter`](_autosummary/ij.html.md#ij.DiagramLinter)()                                   | Lint diagrams for style and best practices.                                        |
| [`ValidationResult`](_autosummary/ij.html.md#ij.ValidationResult)(is_valid, issues)                | Result of diagram validation.                                                      |
| [`DiagramDiff`](_autosummary/ij.html.md#ij.DiagramDiff)()                                     | Compare and diff diagrams.                                                         |
| [`DiagramHistory`](_autosummary/ij.html.md#ij.DiagramHistory)()                                  | Track diagram history and changes over time.                                       |
| [`ERDiagram`](_autosummary/ij.html.md#ij.ERDiagram)([title])                                | Entity-Relationship Diagram.                                                       |
| [`Entity`](_autosummary/ij.html.md#ij.Entity)(name[, fields, metadata])                  | An entity in an ERD.                                                               |
| [`Field`](_autosummary/ij.html.md#ij.Field)(name, type[, primary_key, ...])             | A field in an entity.                                                              |
| [`Cardinality`](_autosummary/ij.html.md#ij.Cardinality)(\*values)                             | Relationship cardinality.                                                          |
| [`StateMachine`](_autosummary/ij.html.md#ij.StateMachine)([name, initial_state])               | Finite State Machine diagram.                                                      |
| [`State`](_autosummary/ij.html.md#ij.State)(name[, state_type, on_enter, on_exit, ...]) | A state in a state machine.                                                        |
| [`ImageExporter`](_autosummary/ij.html.md#ij.ImageExporter)([format, engine])                   | Export diagrams to image formats.                                                  |
| [`LayoutEngine`](_autosummary/ij.html.md#ij.LayoutEngine)([algorithm])                         | Apply layout algorithms to diagrams.                                               |
| [`ForceDirectedLayout`](_autosummary/ij.html.md#ij.ForceDirectedLayout)([iterations, ...])            | Force-directed layout using Fruchterman-Reingold algorithm.                        |
| [`HierarchicalLayout`](_autosummary/ij.html.md#ij.HierarchicalLayout)([direction, ...])              | Hierarchical layout using Sugiyama algorithm.                                      |
| [`PluginManager`](_autosummary/ij.html.md#ij.PluginManager)()                                   | Manage and execute plugins.                                                        |
| [`ViewerServer`](_autosummary/ij.html.md#ij.ViewerServer)([port, theme])                       | Interactive web server for diagram viewing.                                        |
| [`LLMConverter`](_autosummary/ij.html.md#ij.LLMConverter)([api_key, model, temperature, ...])  | AI-powered text to diagram converter using LLMs.                                   |
| [`TypeScriptAnalyzer`](_autosummary/ij.html.md#ij.TypeScriptAnalyzer)()                              | Analyze TypeScript/JavaScript code to create diagrams.                             |

### Exceptions

| [`MermaidParseWarning`](_autosummary/ij.html.md#ij.MermaidParseWarning)   | Warns that a Mermaid line could not be interpreted and was skipped.   |
|------------------------------------------------------------------------|-----------------------------------------------------------------------|

### *class* ij.Cardinality(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Relationship cardinality.

### *class* ij.D2Parser

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parse D2 syntax to DiagramIR.

Supports basic D2 syntax including:

- Node definitions with shapes and labels
- Edge connections with labels
- Direction metadata

#### parse(d2_text)

Parse D2 syntax to DiagramIR.

* **Parameters:**
  **d2_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – D2 diagram source
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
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
```

#### parse_file(filename)

Parse D2 file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to D2 file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### *class* ij.D2Renderer(layout='dagre')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to D2 syntax.

D2 is a modern diagram language with clean syntax, multiple layout engines,
and PowerPoint export capabilities.

#### render(diagram)

Render a DiagramIR to D2 syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.DiagramDiff

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Compare and diff diagrams.

#### compare(diagram1, diagram2)

Compare two diagrams.

* **Parameters:**
  * **diagram1** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Original diagram
  * **diagram2** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Modified diagram
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges describing differences

### Example

```pycon
>>> differ = DiagramDiff()
>>> changes = differ.compare(old_diagram, new_diagram)
>>> print(f"Added: {len(changes.added_nodes)} nodes")
```

#### compare_files(file1, file2)

Compare two diagram files.

* **Parameters:**
  * **file1** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to first diagram
  * **file2** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to second diagram
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges describing differences

#### generate_diff_report(changes)

Generate human-readable diff report.

* **Parameters:**
  **changes** ([`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)) – DiagramChanges to report
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Formatted diff report string

#### merge(base, branch1, branch2, strategy='union')

Merge two diagram versions with a common base.

* **Parameters:**
  * **base** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Common ancestor diagram
  * **branch1** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – First modified version
  * **branch2** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Second modified version
  * **strategy** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Merge strategy (‘union’, ‘intersection’, ‘ours’, ‘theirs’)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Merged DiagramIR

### Example

```pycon
>>> differ = DiagramDiff()
>>> merged = differ.merge(base, branch1, branch2, strategy='union')
```

### *class* ij.DiagramHistory

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Track diagram history and changes over time.

#### add_version(name, diagram)

Add a version to history.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Version name/identifier
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR snapshot

#### compare_versions(name1, name2)

Compare two versions.

* **Parameters:**
  * **name1** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – First version name
  * **name2** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Second version name
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges between versions

#### get_changelog()

Generate changelog across all versions.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Formatted changelog string

#### get_version(name)

Get a specific version.

* **Parameters:**
  **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Version name
* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)]
* **Returns:**
  DiagramIR if found, None otherwise

#### list_versions()

List all version names.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

### *class* ij.DiagramIR(nodes=list(), edges=list(), metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Intermediate Representation for diagrams.

This serves as the central data structure that can be:

- Generated from natural language
- Converted to various diagram formats (Mermaid, PlantUML, D2)
- Manipulated programmatically
- Parsed back from diagram syntax

#### nodes

List of nodes in the diagram

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### edges

List of edges connecting nodes

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)]

#### metadata

Diagram-level properties (title, description, etc.)

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

#### add_edge(edge)

Add an edge to the diagram.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### add_node(node)

Add a node to the diagram.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### get_node(node_id)

Get a node by ID.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### validate()

Validate the diagram structure.

* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if the diagram is valid, False otherwise

### *class* ij.DiagramLinter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Lint diagrams for style and best practices.

#### lint(diagram)

Lint diagram for style issues.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to lint
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`ValidationIssue`](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]
* **Returns:**
  List of linting issues

### Example

```pycon
>>> linter = DiagramLinter()
>>> issues = linter.lint(diagram)
>>> for issue in issues:
...     print(f"{issue.severity.value.upper()}: {issue.message}")
```

### *class* ij.DiagramTransforms

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Transform and optimize diagram structures.

#### *static* apply_node_filter(diagram, predicate)

Filter nodes using a custom predicate function.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to filter
  * **predicate** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)], [`bool`](https://docs.python.org/3/builtins/functions.html#bool)]) – Function that returns True for nodes to keep
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Filtered DiagramIR

### Example

```pycon
>>> # Keep only nodes with labels containing "error"
>>> filtered = DiagramTransforms.apply_node_filter(
...     diagram, lambda n: "error" in n.label.lower()
... )
```

#### *static* extract_subgraph(diagram, root_node_id, max_depth=None)

Extract subgraph starting from a root node.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Source DiagramIR
  * **root_node_id** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – ID of root node
  * **max_depth** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Maximum depth to traverse (None = unlimited)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR containing subgraph

### Example

```pycon
>>> # Extract subgraph from node 'start' with depth 2
>>> subgraph = DiagramTransforms.extract_subgraph(diagram, "start", max_depth=2)
```

#### *static* filter_by_node_type(diagram, node_types, keep=True)

Filter diagram by node types.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to filter
  * **node_types** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`NodeType`](_autosummary/ij.core.html.md#ij.core.NodeType)]) – List of NodeTypes to filter
  * **keep** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep only these types; if False, remove these types
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Filtered DiagramIR

### Example

```pycon
>>> # Keep only PROCESS nodes
>>> filtered = DiagramTransforms.filter_by_node_type(
...     diagram, [NodeType.PROCESS], keep=True
... )
```

#### *static* find_cycles(diagram)

Find all cycles in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of cycles, where each cycle is a list of node IDs

### Example

```pycon
>>> cycles = DiagramTransforms.find_cycles(diagram)
>>> if cycles:
...     print(f"Found {len(cycles)} cycles")
```

#### *static* get_statistics(diagram)

Get statistics about the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  Dictionary containing diagram statistics

### Example

```pycon
>>> stats = DiagramTransforms.get_statistics(diagram)
>>> print(f"Nodes: {stats['node_count']}, Edges: {stats['edge_count']}")
```

#### *static* merge_diagrams(diagrams, title=None)

Merge multiple diagrams into one.

* **Parameters:**
  * **diagrams** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)]) – List of DiagramIR to merge
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional title for merged diagram
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Merged DiagramIR

### Example

```pycon
>>> diagram1 = DiagramIR()
>>> diagram2 = DiagramIR()
>>> merged = DiagramTransforms.merge_diagrams([diagram1, diagram2])
```

#### *static* merge_sequential_nodes(diagram, separator=' → ')

Merge sequential nodes into single nodes.

Combines nodes that form a linear sequence with no branching.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to transform
  * **separator** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – String to join labels
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR with merged nodes

#### *static* reverse_edges(diagram)

Reverse all edge directions in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to reverse
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR with reversed edges

### Example

```pycon
>>> reversed_diagram = DiagramTransforms.reverse_edges(diagram)
```

#### *static* simplify(diagram, remove_isolated=True)

Simplify diagram by removing redundant nodes and edges.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to simplify
  * **remove_isolated** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Remove nodes with no connections
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Simplified DiagramIR

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> diagram.add_node(Node(id="a", label="A"))
>>> diagram.add_node(Node(id="isolated", label="Isolated"))
>>> diagram.add_edge(Edge(source="a", target="b"))
>>> simplified = DiagramTransforms.simplify(diagram)
>>> len(simplified.nodes)  # isolated node removed; "b" was never added as a Node
1
```

### *class* ij.DiagramValidator

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Validate diagrams against various rules.

#### validate(diagram, rules=None)

Validate diagram against rules.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to validate
  * **rules** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – List of rule names to check (None = all rules)
* **Return type:**
  [`ValidationResult`](_autosummary/ij.validation.html.md#ij.validation.ValidationResult)
* **Returns:**
  ValidationResult with issues found

### Example

```pycon
>>> validator = DiagramValidator()
>>> result = validator.validate(diagram, rules=['no-cycles', 'no-orphaned-nodes'])
>>> if not result.is_valid:
...     for issue in result.errors:
...         print(f"ERROR: {issue.message}")
```

### *class* ij.ERDiagram(title=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Entity-Relationship Diagram.

#### add_entity(entity)

Add an entity to the diagram.

#### add_relationship(from_entity, to_entity, cardinality, label=None)

Add a relationship between entities.

#### to_d2()

Render ERD as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render ERD as Mermaid ER diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid ER diagram syntax

#### to_plantuml()

Render ERD as PlantUML class diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

### *class* ij.Edge(source, target, label=None, edge_type=EdgeType.DIRECT, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an edge in the diagram IR.

#### source

Source node ID

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### target

Target node ID

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### label

Optional edge label

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### edge_type

Type of edge

* **Type:**
  [`EdgeType`](_autosummary/ij.core.html.md#ij.core.EdgeType)

#### metadata

Additional properties for extensibility

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *class* ij.EdgeType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of edges connecting nodes.

#### UNDIRECTED *= 'undirected'*

one edge,
never two opposite ones; `source`/`target` keep the written order.

* **Type:**
  A link with no direction (Mermaid’s open link `a --- b`)

### *class* ij.EnhancedTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Enhanced text-to-diagram converter with NLP capabilities.

Supports:

- Conditional branches (if/else)
- Parallel flows (parallel keyword)
- Loops (while, repeat)
- Better keyword detection
- Multiple sentence formats

#### convert(text, title=None)

Convert enhanced text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Examples

```pycon
>>> converter = EnhancedTextConverter()
>>> # Conditional
>>> diagram = converter.convert("Start -> Check user. If authenticated: Show dashboard, else: Show login")
>>> # Parallel
>>> diagram = converter.convert("Start -> [parallel: Process A, Process B] -> End")
```

### *class* ij.Entity(name, fields=list(), metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An entity in an ERD.

#### add_field(name, field_type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Add a field to the entity.

### *class* ij.Field(name, type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A field in an entity.

### *class* ij.ForceDirectedLayout(iterations=100, optimal_distance=100, repulsion_strength=5000, attraction_strength=0.1, cooling_factor=0.95)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Force-directed layout using Fruchterman-Reingold algorithm.

#### compute(diagram)

Compute node positions using force-directed layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### *class* ij.GraphOperations

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Graph manipulation and analysis using NetworkX.

#### *static* find_critical_nodes(diagram)

Find nodes whose removal would disconnect the graph.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`Set`](https://docs.python.org/3/library/typing.html#typing.Set)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  Set of critical node IDs

#### *static* find_cycles(diagram)

Find all cycles in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of cycles (each cycle is a list of node IDs)

#### *static* find_paths(diagram, source, target)

Find all paths between two nodes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
  * **source** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Source node ID
  * **target** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Target node ID
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of paths (each path is a list of node IDs)

#### *static* from_networkx(G)

Convert NetworkX graph to DiagramIR.

* **Parameters:**
  **G** (`DiGraph`) – NetworkX directed graph
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

#### *static* simplify_diagram(diagram, remove_redundant=True)

Simplify diagram by removing redundant edges and nodes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to simplify
  * **remove_redundant** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, remove transitive edges
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Simplified DiagramIR

#### *static* to_networkx(diagram)

Convert DiagramIR to NetworkX directed graph.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to convert
* **Return type:**
  `DiGraph`
* **Returns:**
  NetworkX DiGraph

#### *static* topological_sort(diagram)

Get topological ordering of nodes (for DAGs).

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to sort
* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of node IDs in topological order, or None if graph has cycles

### *class* ij.GraphvizRenderer(layout='dot', graph_type='digraph')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Graphviz DOT syntax.

Graphviz is the 30-year-old foundation that underpins PlantUML,
Structurizr, and many other tools.

#### render(diagram)

Render a DiagramIR to DOT syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  DOT syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### render_to_image(diagram, filename, format='png')

Render diagram directly to image using graphviz library.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file (without extension)
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output format (png, svg, pdf, etc.)
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.HierarchicalLayout(direction='TB', layer_spacing=100, node_spacing=150)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Hierarchical layout using Sugiyama algorithm.

#### compute(diagram)

Compute node positions using hierarchical layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### *class* ij.ImageExporter(format='svg', engine='mermaid-cli')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Export diagrams to image formats.

#### check_dependencies()

Check which rendering engines are available.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  Dictionary of engine availability

### Example

```pycon
>>> exporter = ImageExporter()
>>> available = exporter.check_dependencies()
>>> if available['graphviz']:
...     print("Graphviz is installed")
```

#### render(diagram, output_path, width=None, height=None, background='white', theme='default')

Render diagram to image file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **width** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image width in pixels (optional)
  * **height** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image height in pixels (optional)
  * **background** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Background color
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram theme (‘default’, ‘dark’, ‘forest’, ‘neutral’)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful, False otherwise

### Example

```pycon
>>> exporter = ImageExporter(format='png', engine='mermaid-cli')
>>> success = exporter.render(diagram, 'output.png', width=800)
```

### *class* ij.InteractionAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze code or text to identify interaction patterns for sequence diagrams.

#### analyze_function_calls(caller, code)

Analyze function calls to create a sequence diagram.

* **Parameters:**
  * **caller** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The calling function/component name
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python code to analyze
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the call sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> code = '''
... api.authenticate(user)
... db.query(user_id)
... cache.store(result)
... '''
>>> diagram = analyzer.analyze_function_calls("client", code)
```

#### from_text_description(text)

Create sequence diagram from text description.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description of interactions
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the interaction sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> text = "User sends request to API. API queries Database. Database returns data to API. API responds to User."
>>> diagram = analyzer.from_text_description(text)
```

### *class* ij.LLMConverter(api_key=None, model='gpt-4o-mini', temperature=0.3, `*`, max_retries=0)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

AI-powered text to diagram converter using LLMs.

Uses OpenAI API with carefully crafted prompts to generate diagrams
from natural language descriptions. Supports iterative refinement.

#### convert(text, title=None, direction='TD')

Convert natural language to DiagramIR using LLM.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
  * **direction** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram direction (TD, LR, etc.)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> converter = LLMConverter()
>>> diagram = converter.convert(
...     "A user logs into the system. If authentication succeeds, "
...     "they see the dashboard. Otherwise, they see an error message."
... )
```

#### convert_with_examples(text, examples, title=None)

Convert with few-shot examples for better quality.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **examples** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – List of {“description”: “…”, “mermaid”: “…”} examples
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

#### refine(diagram, feedback, current_mermaid)

Refine an existing diagram based on feedback.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Current diagram
  * **feedback** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – User feedback/instructions
  * **current_mermaid** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Current Mermaid representation
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Refined DiagramIR

### Example

```pycon
>>> diagram = converter.convert("User login process")
>>> from ij.renderers import MermaidRenderer
>>> mermaid = MermaidRenderer().render(diagram)
>>> refined = converter.refine(
...     diagram,
...     "Add a step for password reset if login fails",
...     mermaid
... )
```

### *class* ij.LayoutEngine(algorithm='hierarchical', \*\*kwargs)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Apply layout algorithms to diagrams.

#### apply(diagram)

Apply layout algorithm to diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### Example

```pycon
>>> engine = LayoutEngine(algorithm='force-directed')
>>> positions = engine.apply(diagram)
>>> print(positions['node1'])  # (x, y)
(150.0, 200.0)
```

### *exception* ij.MermaidParseWarning

Bases: [`UserWarning`](https://docs.python.org/3/builtins/exceptions.html#UserWarning)

Warns that a Mermaid line could not be interpreted and was skipped.

### *class* ij.MermaidParser(`*`, strict=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parses Mermaid flowchart syntax to DiagramIR.

Supports basic flowchart syntax including:

- Node definitions with various shapes, standalone or inline on an edge line,
  before or after the first use of the node (the last label and shape win)
- Edge connections with labels, including chained edges
- Title metadata

A line matching none of the above is reported instead of being dropped:
see `unparsed_lines` and the `strict` argument.

#### strict

Whether an unparseable line raises instead of warning

#### nodes

Nodes found by the last parse, keyed by node id

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### edges

Edges found by the last parse

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)]

#### metadata

Diagram-level metadata (title, direction) from the last parse

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)

#### unparsed_lines

Lines the last parse could not interpret

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### parse(mermaid_text)

Parse Mermaid syntax to DiagramIR.

* **Parameters:**
  **mermaid_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid flowchart syntax
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If `strict` is set and a line cannot be parsed

### Example

```pycon
>>> parser = MermaidParser()
>>> diagram = parser.parse('''flowchart TD
...     start([Start]) --> check{Ok?}
...     check --|Yes|--> done([Done])''')
```

```pycon
>>> [(node.id, node.node_type.value) for node in diagram.nodes]
[('start', 'start'), ('check', 'decision'), ('done', 'end')]
>>> [(edge.source, edge.target, edge.label) for edge in diagram.edges]
[('start', 'check', None), ('check', 'done', 'Yes')]
```

#### parse_file(filename)

Parse Mermaid file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to Mermaid file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### *class* ij.MermaidRenderer(direction=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Mermaid syntax.

Supports flowchart diagrams with various node shapes and edge types.

#### render(diagram)

Render a DiagramIR to Mermaid syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.Node(id, label, node_type=NodeType.PROCESS, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents a node in the diagram IR.

#### id

Unique identifier for the node

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### label

Display label/text

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### node_type

Type of node (process, decision, etc.)

* **Type:**
  [`NodeType`](_autosummary/ij.core.html.md#ij.core.NodeType)

#### metadata

Additional properties for extensibility

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *class* ij.NodeType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of nodes in a diagram.

### *class* ij.PlantUMLRenderer(use_skinparam=True)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.

PlantUML is the enterprise standard for comprehensive UML diagrams
with support for 25+ diagram types.

```pycon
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
```

#### render(diagram)

Render a DiagramIR to PlantUML syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.PluginManager

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Manage and execute plugins.

#### apply_transform(transform_name, diagram, \*\*kwargs)

Apply a registered transform.

* **Parameters:**
  * **transform_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of transform
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to transform
  * **\*\*kwargs** – Transform arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### execute_plugin(plugin_name, diagram, \*\*kwargs)

Execute a plugin on a diagram.

* **Parameters:**
  * **plugin_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of plugin to execute
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to process
  * **\*\*kwargs** – Plugin-specific arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### list_plugins()

List all registered plugins.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of plugin information dictionaries

#### list_transforms()

List all registered transforms.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### load_plugin_file(file_path)

Load plugin from a Python file.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to plugin file

### Example

```pycon
>>> manager.load_plugin_file('plugins/my_plugin.py')
```

#### load_plugins_directory(directory)

Load all plugins from a directory.

* **Parameters:**
  **directory** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Directory containing plugin files

### Example

```pycon
>>> manager.load_plugins_directory('~/.ij/plugins')
```

#### register_hook(event, func)

Register a hook for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name (‘pre_render’, ‘post_parse’, etc.)
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Hook function

### Example

```pycon
>>> def on_render(diagram):
...     print(f"Rendering {len(diagram.nodes)} nodes")
>>> manager.register_hook('pre_render', on_render)
```

#### register_plugin(plugin)

Register a plugin.

* **Parameters:**
  **plugin** ([`Plugin`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.Plugin)) – Plugin instance to register

### Example

```pycon
>>> class MyPlugin(Plugin):
...     name = "my_plugin"
...     def process(self, diagram, **kwargs):
...         # Transform diagram
...         return diagram
>>> manager = PluginManager()
>>> manager.register_plugin(MyPlugin())
```

#### register_transform(name, func)

Register a transform function.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Transform name
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Transform function (diagram, \*\*kwargs) -> diagram

### Example

```pycon
>>> def highlight_critical(diagram, start, end):
...     # Highlight path from start to end
...     return diagram
>>> manager.register_transform('highlight-critical', highlight_critical)
```

#### trigger_hooks(event, \*args, \*\*kwargs)

Trigger all hooks for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name
  * **\*args** – Event arguments
  * **\*\*kwargs** – Event keyword arguments

### *class* ij.PythonCodeAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze Python code to generate diagrams.

Supports:

- Function call graphs
- Control flow diagrams
- Class relationship diagrams

#### analyze_class(code, class_name=None)

Analyze a Python class to create a class diagram.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **class_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific class to analyze (None = first class)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the class structure

#### analyze_function(code, function_name=None)

Analyze a Python function to create a flowchart.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **function_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific function to analyze (None = first function)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the function’s control flow

### Example

```pycon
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
```

#### analyze_module_calls(code)

Analyze function calls in a module to create a call graph.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of function call relationships

### *class* ij.SequenceDiagramRenderer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Render DiagramIR as Mermaid sequence diagram.

Maps DiagramIR concepts to sequence diagrams:

- Nodes -> Participants
- Edges -> Messages between participants
- Edge labels -> Message content
- EdgeType.DIRECT -> Solid arrows (synchronous)
- EdgeType.CONDITIONAL -> Dashed arrows (asynchronous/return)
- EdgeType.BIDIRECTIONAL -> Bidirectional arrows
- EdgeType.UNDIRECTED -> Solid line, no arrowhead

#### render(diagram)

Render DiagramIR as Mermaid sequence diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram syntax

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> diagram.add_node(Node(id="user", label="User"))
>>> diagram.add_node(Node(id="api", label="API"))
>>> diagram.add_edge(Edge(source="user", target="api", label="Request"))
>>> renderer = SequenceDiagramRenderer()
>>> print(renderer.render(diagram))
sequenceDiagram
    participant user as User
    participant api as API
    user->>api: Request
```

#### render_with_activations(diagram, activations)

Render sequence diagram with participant activations.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **activations** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – List of (participant_id, “activate”/”deactivate”) tuples
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with activations

### Example

```pycon
>>> activations = [("api", "activate"), ("api", "deactivate")]
>>> renderer.render_with_activations(diagram, activations)
```

#### render_with_notes(diagram, notes)

Render sequence diagram with notes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **notes** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – Dict mapping participant IDs to list of notes
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with notes

### Example

```pycon
>>> notes = {"user": ["Note about user"], "api": ["API note"]}
>>> renderer.render_with_notes(diagram, notes)
```

### *class* ij.SimpleTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Simple rule-based text to diagram converter.

Parses structured text like:

- “Start -> Process A -> Decision B”
- “If condition: Process C, else: Process D”

#### convert(text, title=None)

Convert structured text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### *class* ij.State(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A state in a state machine.

### *class* ij.StateMachine(name='StateMachine', initial_state=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Finite State Machine diagram.

#### add_state(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None)

Add a state to the machine.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
  * **state_type** ([`StateType`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateType)) – Type of state (NORMAL, INITIAL, FINAL)
  * **on_enter** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on entering state
  * **on_exit** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on exiting state

#### add_transition(from_state, trigger, to_state, condition=None, action=None)

Add a transition between states.

* **Parameters:**
  * **from_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Source state name
  * **trigger** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event that triggers the transition
  * **to_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Target state name
  * **condition** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional condition guard
  * **action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional action to perform during transition

#### get_triggers_from_state(state_name)

Get all possible triggers from a given state.

* **Parameters:**
  **state_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of trigger names

#### simulate(initial_state, events)

Simulate state machine execution.

* **Parameters:**
  * **initial_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Starting state
  * **events** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – List of trigger events
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of states visited (including initial)

#### to_d2()

Render state machine as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render state machine as Mermaid state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid state diagram syntax

#### to_plantuml()

Render state machine as PlantUML state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

#### validate()

Validate state machine for common issues.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of validation issues (empty if valid)

### *class* ij.TypeScriptAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze TypeScript/JavaScript code to create diagrams.

#### analyze_async_flow(code)

Analyze async/await flow in TypeScript/JavaScript.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Code with async operations
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing async flow

### Example

```pycon
>>> code = '''
... async function fetchData() {
...   const response = await fetch('/api');
...   const data = await response.json();
...   return data;
... }
... '''
>>> diagram = analyzer.analyze_async_flow(code)
```

#### analyze_function(code, function_name=None)

Analyze TypeScript/JavaScript function to create flowchart.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – TypeScript/JavaScript code
  * **function_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific function to analyze (or first if None)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing function flow

### Example

```pycon
>>> analyzer = TypeScriptAnalyzer()
>>> code = '''
... function processData(input) {
...   if (input > 0) {
...     return input * 2;
...   }
...   return 0;
... }
... '''
>>> diagram = analyzer.analyze_function(code)
```

#### analyze_module_imports(code)

Analyze TypeScript module imports/exports.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – TypeScript/JavaScript code
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing module dependencies

### Example

```pycon
>>> code = '''
... import { Component } from './components';
... import axios from 'axios';
... export default App;
... '''
>>> diagram = analyzer.analyze_module_imports(code)
```

#### analyze_react_component(code, component_name)

Analyze React component to show component hierarchy.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – React component code
  * **component_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of the component
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing component structure

### Example

```pycon
>>> code = '''
... function App() {
...   return (
...     <div>
...       <Header />
...       <Content />
...       <Footer />
...     </div>
...   );
... }
... '''
>>> diagram = analyzer.analyze_react_component(code, 'App')
```

### *class* ij.ValidationResult(is_valid, issues)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Result of diagram validation.

#### *property* errors *: [List](https://docs.python.org/3/library/typing.html#typing.List)[[ValidationIssue](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]*

Get only error-level issues.

#### *property* warnings *: [List](https://docs.python.org/3/library/typing.html#typing.List)[[ValidationIssue](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]*

Get only warning-level issues.

### *class* ij.ViewerServer(port=8080, theme='default')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Interactive web server for diagram viewing.

#### start(diagram, open_browser=True)

Start the viewer server.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser automatically

### Example

```pycon
>>> server = ViewerServer(port=8080)
>>> server.start(diagram)
Server running at http://localhost:8080
Press Ctrl+C to stop
```

#### stop()

Stop the server.

#### update_diagram(diagram)

Update the displayed diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – New DiagramIR to display

### ij.analyze_package_json(file_path)

Analyze package.json to show dependency graph.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to package.json
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing dependencies

### Example

```pycon
>>> diagram = analyze_package_json('package.json')
```

### ij.quick_export(diagram, output_path, format='svg', engine=None)

Quick export diagram to image.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to export
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Image format (‘svg’, ‘png’, ‘pdf’)
  * **engine** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Rendering engine (auto-detected if None)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> quick_export(diagram, 'diagram.png', format='png')
```

### ij.register_plugin(plugin)

Register plugin with global manager.

### ij.register_transform(name)

Decorator to register a transform function.

### Example

```pycon
>>> @register_transform('my-transform')
... def my_transform(diagram, **kwargs):
...     return diagram
```

### ij.serve_diagram(diagram, port=8080, theme='default', open_browser=True)

Quickly serve a diagram in browser.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **port** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Port number
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid theme
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> serve_diagram(diagram)
```

### ij.text_to_mermaid(text, title=None, direction='TD')

Convert text description to Mermaid diagram (convenience function).

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Text description of the process/flow
  * **title** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Optional diagram title
  * **direction** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Flow direction (TD, LR, etc.)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid syntax string

### Example

```pycon
>>> mermaid = text_to_mermaid("Start -> Process data -> End")
>>> print(mermaid)
flowchart TD
    n0([Start])
    n1[Process data]
    n2([End])
    n0 --> n1
    n1 --> n2
```

### Modules

| [`importers`](_autosummary/ij.importers.html.md#module-ij.importers)             | Import diagrams from external sources.                     |
|--------------------------------------------------------------------------------------------|------------------------------------------------------------|
| [`analyzers`](_autosummary/ij.analyzers.html.md#module-ij.analyzers)             | Code analyzers for reverse engineering diagrams from code. |
| [`cli`](_autosummary/ij.cli.html.md#module-ij.cli)                         | Command-line interface for Idea Junction.                  |
| [`cli_enhanced`](_autosummary/ij.cli_enhanced.html.md#module-ij.cli_enhanced)       | Enhanced command-line interface for Idea Junction.         |
| [`converters`](_autosummary/ij.converters.html.md#module-ij.converters)           | Converters between different representations.              |
| [`core`](_autosummary/ij.core.html.md#module-ij.core)                       | Core data structures for Idea Junction.                    |
| [`diagrams`](_autosummary/ij.diagrams.html.md#module-ij.diagrams)               | Advanced diagram types.                                    |
| [`export`](_autosummary/ij.export.html.md#module-ij.export)                   | Export functionality.                                      |
| [`git_integration`](_autosummary/ij.git_integration.html.md#module-ij.git_integration) | Git integration for diagram version control and diffing.   |
| [`graph_ops`](_autosummary/ij.graph_ops.html.md#module-ij.graph_ops)             | Graph operations using NetworkX.                           |
| [`layout`](_autosummary/ij.layout.html.md#module-ij.layout)                   | Layout algorithms for diagram positioning.                 |
| [`parsers`](_autosummary/ij.parsers.html.md#module-ij.parsers)                 | Diagram parsers for various formats.                       |
| [`plugins`](_autosummary/ij.plugins.html.md#module-ij.plugins)                 | Plugin system for extensibility.                           |
| [`renderers`](_autosummary/ij.renderers.html.md#module-ij.renderers)             | Diagram renderers for various formats.                     |
| [`transforms`](_autosummary/ij.transforms.html.md#module-ij.transforms)           | Diagram transformation and optimization utilities.         |
| [`validation`](_autosummary/ij.validation.html.md#module-ij.validation)           | Diagram validation and linting.                            |
| [`viewer`](_autosummary/ij.viewer.html.md#module-ij.viewer)                   | Interactive web viewer for diagrams.                       |


# _autosummary/ij.importers.html.md

# ij.importers

Import diagrams from external sources.

### Functions

| [`from_database`](_autosummary/ij.importers.html.md#ij.importers.from_database)(connection_string[, schema])   | Import ERD from database schema.              |
|-----------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`from_openapi`](_autosummary/ij.importers.html.md#ij.importers.from_openapi)(spec[, title])                  | Import diagram from OpenAPI specification.    |
| [`from_drawio`](_autosummary/ij.importers.html.md#ij.importers.from_drawio)(file_path[, page])               | Import diagram from draw.io file.             |
| [`from_plantuml`](_autosummary/ij.importers.html.md#ij.importers.from_plantuml)(plantuml_code[, title])        | Parse PlantUML activity diagram to DiagramIR. |

### ij.importers.from_database(connection_string, schema=None)

Import ERD from database schema.

* **Parameters:**
  * **connection_string** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Database connection string
  * **schema** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional schema name
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram representing database schema

### Example

```pycon
>>> erd = from_database('postgresql://user:pass@localhost/mydb')
>>> erd = from_database('sqlite:///path/to/db.sqlite')
```

#### NOTE
Requires sqlalchemy: pip install sqlalchemy

### ij.importers.from_drawio(file_path, page=0)

Import diagram from draw.io file.

* **Parameters:**
  * **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to draw.io (.drawio or .xml) file
  * **page** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Page number to import (0-indexed)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> diagram = from_drawio('flowchart.drawio')
```

#### NOTE
draw.io files use compressed XML. This provides basic support
for flowchart elements.

### ij.importers.from_openapi(spec, title=None)

Import diagram from OpenAPI specification.

Creates a diagram showing API endpoints and their relationships.

* **Parameters:**
  * **spec** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Path to OpenAPI file or dict specification
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing API structure

### Example

```pycon
>>> diagram = from_openapi('openapi.yaml')
>>> diagram = from_openapi({'openapi': '3.0.0', ...})
```

#### NOTE
Requires pyyaml for YAML files: pip install pyyaml

### ij.importers.from_plantuml(plantuml_code, title=None)

Parse PlantUML activity diagram to DiagramIR.

* **Parameters:**
  * **plantuml_code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – PlantUML source code
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> code = '''
... @startuml
... start
... :Process;
... stop
... @enduml
... '''
>>> diagram = from_plantuml(code)
```

#### NOTE
Currently supports basic activity diagrams.
Full PlantUML syntax support is complex and partial.

### Modules

| [`database`](_autosummary/ij.importers.database.html.md#module-ij.importers.database)   | Import diagrams from database schemas.       |
|------------------------------------------------------------------------------------------|----------------------------------------------|
| [`drawio`](_autosummary/ij.importers.drawio.html.md#module-ij.importers.drawio)       | Import diagrams from draw.io files.          |
| [`openapi`](_autosummary/ij.importers.openapi.html.md#module-ij.importers.openapi)     | Import diagrams from OpenAPI specifications. |
| [`plantuml`](_autosummary/ij.importers.plantuml.html.md#module-ij.importers.plantuml)   | Import diagrams from PlantUML format.        |


# _autosummary/ij.importers.database.html.md

# ij.importers.database

Import diagrams from database schemas.

### Functions

| [`from_database`](_autosummary/ij.importers.database.html.md#ij.importers.database.from_database)(connection_string[, schema])   | Import ERD from database schema.   |
|-----------------------------------------------------------------------------------------------|------------------------------------|
| [`from_sql_file`](_autosummary/ij.importers.database.html.md#ij.importers.database.from_sql_file)(file_path)                     | Import ERD from SQL DDL file.      |

### ij.importers.database.from_database(connection_string, schema=None)

Import ERD from database schema.

* **Parameters:**
  * **connection_string** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Database connection string
  * **schema** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional schema name
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram representing database schema

### Example

```pycon
>>> erd = from_database('postgresql://user:pass@localhost/mydb')
>>> erd = from_database('sqlite:///path/to/db.sqlite')
```

#### NOTE
Requires sqlalchemy: pip install sqlalchemy

### ij.importers.database.from_sql_file(file_path)

Import ERD from SQL DDL file.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to SQL file
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram from SQL statements

### Example

```pycon
>>> erd = from_sql_file('schema.sql')
```


# _autosummary/ij.importers.drawio.html.md

# ij.importers.drawio

Import diagrams from draw.io files.

### Functions

| [`from_drawio`](_autosummary/ij.importers.drawio.html.md#ij.importers.drawio.from_drawio)(file_path[, page])   | Import diagram from draw.io file.    |
|-----------------------------------------------------------------------------------|--------------------------------------|
| [`from_drawio_xml`](_autosummary/ij.importers.drawio.html.md#ij.importers.drawio.from_drawio_xml)(xml_content)     | Import from raw draw.io XML content. |

### ij.importers.drawio.from_drawio(file_path, page=0)

Import diagram from draw.io file.

* **Parameters:**
  * **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to draw.io (.drawio or .xml) file
  * **page** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Page number to import (0-indexed)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> diagram = from_drawio('flowchart.drawio')
```

#### NOTE
draw.io files use compressed XML. This provides basic support
for flowchart elements.

### ij.importers.drawio.from_drawio_xml(xml_content)

Import from raw draw.io XML content.

* **Parameters:**
  **xml_content** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – draw.io XML string
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation


# _autosummary/ij.importers.openapi.html.md

# ij.importers.openapi

Import diagrams from OpenAPI specifications.

### Functions

| [`from_openapi`](_autosummary/ij.importers.openapi.html.md#ij.importers.openapi.from_openapi)(spec[, title])            | Import diagram from OpenAPI specification.                      |
|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| [`from_openapi_to_sequence`](_autosummary/ij.importers.openapi.html.md#ij.importers.openapi.from_openapi_to_sequence)(spec[, flow]) | Create sequence diagram from OpenAPI spec showing request flow. |

### ij.importers.openapi.from_openapi(spec, title=None)

Import diagram from OpenAPI specification.

Creates a diagram showing API endpoints and their relationships.

* **Parameters:**
  * **spec** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Path to OpenAPI file or dict specification
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing API structure

### Example

```pycon
>>> diagram = from_openapi('openapi.yaml')
>>> diagram = from_openapi({'openapi': '3.0.0', ...})
```

#### NOTE
Requires pyyaml for YAML files: pip install pyyaml

### ij.importers.openapi.from_openapi_to_sequence(spec, flow='default')

Create sequence diagram from OpenAPI spec showing request flow.

* **Parameters:**
  * **spec** ([`Union`](https://docs.python.org/3/library/typing.html#typing.Union)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)]) – Path to OpenAPI file or dict
  * **flow** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Flow to diagram (e.g., ‘auth’, ‘crud’)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR as sequence diagram

### Example

```pycon
>>> diagram = from_openapi_to_sequence('api.yaml', flow='auth')
```


# _autosummary/ij.importers.plantuml.html.md

# ij.importers.plantuml

Import diagrams from PlantUML format.

### Functions

| [`from_plantuml`](_autosummary/ij.importers.plantuml.html.md#ij.importers.plantuml.from_plantuml)(plantuml_code[, title])   | Parse PlantUML activity diagram to DiagramIR.   |
|------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`from_plantuml_file`](_autosummary/ij.importers.plantuml.html.md#ij.importers.plantuml.from_plantuml_file)(file_path)           | Import PlantUML from file.                      |

### ij.importers.plantuml.from_plantuml(plantuml_code, title=None)

Parse PlantUML activity diagram to DiagramIR.

* **Parameters:**
  * **plantuml_code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – PlantUML source code
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> code = '''
... @startuml
... start
... :Process;
... stop
... @enduml
... '''
>>> diagram = from_plantuml(code)
```

#### NOTE
Currently supports basic activity diagrams.
Full PlantUML syntax support is complex and partial.

### ij.importers.plantuml.from_plantuml_file(file_path)

Import PlantUML from file.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to PlantUML file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation


# _autosummary/ij.analyzers.html.md

# ij.analyzers

Code analyzers for reverse engineering diagrams from code.

### Classes

| [`PythonCodeAnalyzer`](_autosummary/ij.analyzers.html.md#ij.analyzers.PythonCodeAnalyzer)()   | Analyze Python code to generate diagrams.   |
|-------------------------------------------------------------------------|---------------------------------------------|

### *class* ij.analyzers.PythonCodeAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze Python code to generate diagrams.

Supports:

- Function call graphs
- Control flow diagrams
- Class relationship diagrams

#### analyze_class(code, class_name=None)

Analyze a Python class to create a class diagram.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **class_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific class to analyze (None = first class)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the class structure

#### analyze_function(code, function_name=None)

Analyze a Python function to create a flowchart.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **function_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific function to analyze (None = first function)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the function’s control flow

### Example

```pycon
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
```

#### analyze_module_calls(code)

Analyze function calls in a module to create a call graph.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of function call relationships

### Modules

| [`python_analyzer`](_autosummary/ij.analyzers.python_analyzer.html.md#module-ij.analyzers.python_analyzer)   | Python code analyzer for reverse engineering diagrams.   |
|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| [`typescript`](_autosummary/ij.analyzers.typescript.html.md#module-ij.analyzers.typescript)             | TypeScript and JavaScript code analyzer.                 |


# _autosummary/ij.analyzers.python_analyzer.html.md

# ij.analyzers.python_analyzer

Python code analyzer for reverse engineering diagrams.

Analyzes Python code to generate flowcharts, call graphs, and class diagrams
following research recommendations for code-to-diagram generation.

### Classes

| [`PythonCodeAnalyzer`](_autosummary/ij.analyzers.python_analyzer.html.md#ij.analyzers.python_analyzer.PythonCodeAnalyzer)()   | Analyze Python code to generate diagrams.   |
|-------------------------------------------------------------------------|---------------------------------------------|

### *class* ij.analyzers.python_analyzer.PythonCodeAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze Python code to generate diagrams.

Supports:

- Function call graphs
- Control flow diagrams
- Class relationship diagrams

#### analyze_class(code, class_name=None)

Analyze a Python class to create a class diagram.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **class_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific class to analyze (None = first class)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the class structure

#### analyze_function(code, function_name=None)

Analyze a Python function to create a flowchart.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
  * **function_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific function to analyze (None = first function)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of the function’s control flow

### Example

```pycon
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
```

#### analyze_module_calls(code)

Analyze function calls in a module to create a call graph.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python source code
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation of function call relationships


# _autosummary/ij.analyzers.typescript.html.md

# ij.analyzers.typescript

TypeScript and JavaScript code analyzer.

Analyze TypeScript/JavaScript code to generate diagrams.

### Functions

| [`analyze_package_json`](_autosummary/ij.analyzers.typescript.html.md#ij.analyzers.typescript.analyze_package_json)(file_path)   | Analyze package.json to show dependency graph.   |
|------------------------------------------------------------------------------------|--------------------------------------------------|

### Classes

| [`TypeScriptAnalyzer`](_autosummary/ij.analyzers.typescript.html.md#ij.analyzers.typescript.TypeScriptAnalyzer)()   | Analyze TypeScript/JavaScript code to create diagrams.   |
|-------------------------------------------------------------------------|----------------------------------------------------------|

### *class* ij.analyzers.typescript.TypeScriptAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze TypeScript/JavaScript code to create diagrams.

#### analyze_async_flow(code)

Analyze async/await flow in TypeScript/JavaScript.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Code with async operations
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing async flow

### Example

```pycon
>>> code = '''
... async function fetchData() {
...   const response = await fetch('/api');
...   const data = await response.json();
...   return data;
... }
... '''
>>> diagram = analyzer.analyze_async_flow(code)
```

#### analyze_function(code, function_name=None)

Analyze TypeScript/JavaScript function to create flowchart.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – TypeScript/JavaScript code
  * **function_name** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Specific function to analyze (or first if None)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing function flow

### Example

```pycon
>>> analyzer = TypeScriptAnalyzer()
>>> code = '''
... function processData(input) {
...   if (input > 0) {
...     return input * 2;
...   }
...   return 0;
... }
... '''
>>> diagram = analyzer.analyze_function(code)
```

#### analyze_module_imports(code)

Analyze TypeScript module imports/exports.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – TypeScript/JavaScript code
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing module dependencies

### Example

```pycon
>>> code = '''
... import { Component } from './components';
... import axios from 'axios';
... export default App;
... '''
>>> diagram = analyzer.analyze_module_imports(code)
```

#### analyze_react_component(code, component_name)

Analyze React component to show component hierarchy.

* **Parameters:**
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – React component code
  * **component_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of the component
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing component structure

### Example

```pycon
>>> code = '''
... function App() {
...   return (
...     <div>
...       <Header />
...       <Content />
...       <Footer />
...     </div>
...   );
... }
... '''
>>> diagram = analyzer.analyze_react_component(code, 'App')
```

### ij.analyzers.typescript.analyze_package_json(file_path)

Analyze package.json to show dependency graph.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to package.json
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR showing dependencies

### Example

```pycon
>>> diagram = analyze_package_json('package.json')
```


# _autosummary/ij.cli.html.md

# ij.cli

Command-line interface for Idea Junction.

### Functions

| [`main`](_autosummary/ij.cli.html.md#ij.cli.main)()   | Main CLI entry point.   |
|-----------------------------------------------------------|-------------------------|

### ij.cli.main()

Main CLI entry point.


# _autosummary/ij.cli_enhanced.html.md

# ij.cli_enhanced

Enhanced command-line interface for Idea Junction.

Provides subcommands for conversion, validation, diff, and more.

### Module Attributes

| [`DEFAULT_OUTPUT_FORMAT`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.DEFAULT_OUTPUT_FORMAT)   | Output format of a file whose extension names no renderable format.   |
|--------------------------------------------------------------------------|-----------------------------------------------------------------------|

### Functions

| [`cmd_convert`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_convert)(args)                                 | Convert between diagram formats.                                                                                                                                                       |
|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`cmd_diff`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_diff)(args)                                    | Show differences between two diagrams.                                                                                                                                                 |
| [`cmd_extract`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_extract)(args)                                 | Extract a subgraph.                                                                                                                                                                    |
| [`cmd_simplify`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_simplify)(args)                                | Simplify a diagram.                                                                                                                                                                    |
| [`cmd_stats`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_stats)(args)                                   | Show diagram statistics.                                                                                                                                                               |
| [`cmd_validate`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_validate)(args)                                | Validate diagram files.                                                                                                                                                                |
| [`cmd_watch`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.cmd_watch)(args)                                   | Watch files for changes and auto-convert.                                                                                                                                              |
| [`detect_format`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.detect_format)(filename)                           | Detect format from file extension (mermaid when the extension is unknown).                                                                                                             |
| [`detect_output_format`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.detect_output_format)(filename)                    | Detect the format to write `filename` in: its extension's format if there is a renderer for it, else `DEFAULT_OUTPUT_FORMAT` (e.g. `.txt`, read as plain text but written as mermaid). |
| [`get_parser_for_format`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.get_parser_for_format)(format_name)                | Get parser instance for a format.                                                                                                                                                      |
| [`get_renderer_for_format`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.get_renderer_for_format)(format_name, \*\*kwargs)  | Get renderer instance for a format.                                                                                                                                                    |
| [`main`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.main)()                                            | Enhanced CLI entry point.                                                                                                                                                              |
| [`resolve_output_format`](_autosummary/ij.cli_enhanced.html.md#ij.cli_enhanced.resolve_output_format)([format_name, output, ...]) | The format a command writes in.                                                                                                                                                        |

### ij.cli_enhanced.DEFAULT_OUTPUT_FORMAT *= 'mermaid'*

Output format of a file whose extension names no renderable format.

### ij.cli_enhanced.cmd_convert(args)

Convert between diagram formats.

### ij.cli_enhanced.cmd_diff(args)

Show differences between two diagrams.

### ij.cli_enhanced.cmd_extract(args)

Extract a subgraph.

### ij.cli_enhanced.cmd_simplify(args)

Simplify a diagram.

### ij.cli_enhanced.cmd_stats(args)

Show diagram statistics.

### ij.cli_enhanced.cmd_validate(args)

Validate diagram files.

### ij.cli_enhanced.cmd_watch(args)

Watch files for changes and auto-convert.

### ij.cli_enhanced.detect_format(filename)

Detect format from file extension (mermaid when the extension is unknown).

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### ij.cli_enhanced.detect_output_format(filename)

Detect the format to write `filename` in: its extension’s format if there is a
renderer for it, else `DEFAULT_OUTPUT_FORMAT` (e.g. `.txt`, read as plain text
but written as mermaid).

```pycon
>>> detect_output_format("out.d2"), detect_output_format("out.txt")
('d2', 'mermaid')
```

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### ij.cli_enhanced.get_parser_for_format(format_name)

Get parser instance for a format.

### ij.cli_enhanced.get_renderer_for_format(format_name, \*\*kwargs)

Get renderer instance for a format.

### ij.cli_enhanced.main()

Enhanced CLI entry point.

### ij.cli_enhanced.resolve_output_format(format_name=None, `*`, output=None, input_format=None)

The format a command writes in. Every rendering command uses this one rule.

In order: the explicit `format_name`; else the `output` file’s format, if its
extension is known and has a renderer; else `input_format`, if it has a renderer
(`simplify` and `extract` keep the input’s format); else
`DEFAULT_OUTPUT_FORMAT`. So a `.txt` file (read as plain text, no renderer) is
never asked to be rendered as `text`.

```pycon
>>> resolve_output_format(output="out.d2"), resolve_output_format(output="out.txt")
('d2', 'mermaid')
>>> resolve_output_format(output="out.txt", input_format="d2")
'd2'
>>> resolve_output_format(input_format="text")
'mermaid'
```

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)


# _autosummary/ij.converters.html.md

# ij.converters

Converters between different representations.

### Classes

| [`SimpleTextConverter`](_autosummary/ij.converters.html.md#ij.converters.SimpleTextConverter)()                            | Simple rule-based text to diagram converter.              |
|---------------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| [`EnhancedTextConverter`](_autosummary/ij.converters.html.md#ij.converters.EnhancedTextConverter)()                          | Enhanced text-to-diagram converter with NLP capabilities. |
| [`LLMConverter`](_autosummary/ij.converters.html.md#ij.converters.LLMConverter)([api_key, model, temperature, ...]) | AI-powered text to diagram converter using LLMs.          |

### *class* ij.converters.EnhancedTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Enhanced text-to-diagram converter with NLP capabilities.

Supports:

- Conditional branches (if/else)
- Parallel flows (parallel keyword)
- Loops (while, repeat)
- Better keyword detection
- Multiple sentence formats

#### convert(text, title=None)

Convert enhanced text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Examples

```pycon
>>> converter = EnhancedTextConverter()
>>> # Conditional
>>> diagram = converter.convert("Start -> Check user. If authenticated: Show dashboard, else: Show login")
>>> # Parallel
>>> diagram = converter.convert("Start -> [parallel: Process A, Process B] -> End")
```

### *class* ij.converters.LLMConverter(api_key=None, model='gpt-4o-mini', temperature=0.3, `*`, max_retries=0)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

AI-powered text to diagram converter using LLMs.

Uses OpenAI API with carefully crafted prompts to generate diagrams
from natural language descriptions. Supports iterative refinement.

#### convert(text, title=None, direction='TD')

Convert natural language to DiagramIR using LLM.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
  * **direction** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram direction (TD, LR, etc.)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> converter = LLMConverter()
>>> diagram = converter.convert(
...     "A user logs into the system. If authentication succeeds, "
...     "they see the dashboard. Otherwise, they see an error message."
... )
```

#### convert_with_examples(text, examples, title=None)

Convert with few-shot examples for better quality.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **examples** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – List of {“description”: “…”, “mermaid”: “…”} examples
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

#### refine(diagram, feedback, current_mermaid)

Refine an existing diagram based on feedback.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Current diagram
  * **feedback** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – User feedback/instructions
  * **current_mermaid** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Current Mermaid representation
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Refined DiagramIR

### Example

```pycon
>>> diagram = converter.convert("User login process")
>>> from ij.renderers import MermaidRenderer
>>> mermaid = MermaidRenderer().render(diagram)
>>> refined = converter.refine(
...     diagram,
...     "Add a step for password reset if login fails",
...     mermaid
... )
```

### *class* ij.converters.SimpleTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Simple rule-based text to diagram converter.

Parses structured text like:

- “Start -> Process A -> Decision B”
- “If condition: Process C, else: Process D”

#### convert(text, title=None)

Convert structured text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Modules

| [`enhanced_text`](_autosummary/ij.converters.enhanced_text.html.md#module-ij.converters.enhanced_text)   | Enhanced text to DiagramIR converter with better NLP.   |
|-----------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| [`llm_converter`](_autosummary/ij.converters.llm_converter.html.md#module-ij.converters.llm_converter)   | AI/LLM-based text to diagram converter.                 |
| [`text_to_ir`](_autosummary/ij.converters.text_to_ir.html.md#module-ij.converters.text_to_ir)         | Text to DiagramIR converters.                           |


# _autosummary/ij.converters.enhanced_text.html.md

# ij.converters.enhanced_text

Enhanced text to DiagramIR converter with better NLP.

Provides more sophisticated text parsing with support for:

- Conditional branches
- Parallel flows
- Loop detection
- Better natural language understanding

### Classes

| [`EnhancedTextConverter`](_autosummary/ij.converters.enhanced_text.html.md#ij.converters.enhanced_text.EnhancedTextConverter)()   | Enhanced text-to-diagram converter with NLP capabilities.   |
|----------------------------------------------------------------------------|-------------------------------------------------------------|

### *class* ij.converters.enhanced_text.EnhancedTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Enhanced text-to-diagram converter with NLP capabilities.

Supports:

- Conditional branches (if/else)
- Parallel flows (parallel keyword)
- Loops (while, repeat)
- Better keyword detection
- Multiple sentence formats

#### convert(text, title=None)

Convert enhanced text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Examples

```pycon
>>> converter = EnhancedTextConverter()
>>> # Conditional
>>> diagram = converter.convert("Start -> Check user. If authenticated: Show dashboard, else: Show login")
>>> # Parallel
>>> diagram = converter.convert("Start -> [parallel: Process A, Process B] -> End")
```


# _autosummary/ij.converters.llm_converter.html.md

# ij.converters.llm_converter

AI/LLM-based text to diagram converter.

Uses OpenAI API for intelligent natural language understanding and
diagram generation. Follows research recommendations for AI-powered
diagram generation (10-20x faster initial drafts).

### Classes

| [`LLMConverter`](_autosummary/ij.converters.llm_converter.html.md#ij.converters.llm_converter.LLMConverter)([api_key, model, temperature, ...])   | AI-powered text to diagram converter using LLMs.   |
|-----------------------------------------------------------------------------------------------------|----------------------------------------------------|

### Exceptions

| [`UnusableDiagramError`](_autosummary/ij.converters.llm_converter.html.md#ij.converters.llm_converter.UnusableDiagramError)(message, \*, raw, ...)   | Model output that holds no usable diagram.   |
|------------------------------------------------------------------------------------------------|----------------------------------------------|

### *class* ij.converters.llm_converter.LLMConverter(api_key=None, model='gpt-4o-mini', temperature=0.3, `*`, max_retries=0)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

AI-powered text to diagram converter using LLMs.

Uses OpenAI API with carefully crafted prompts to generate diagrams
from natural language descriptions. Supports iterative refinement.

#### convert(text, title=None, direction='TD')

Convert natural language to DiagramIR using LLM.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
  * **direction** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram direction (TD, LR, etc.)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
>>> converter = LLMConverter()
>>> diagram = converter.convert(
...     "A user logs into the system. If authentication succeeds, "
...     "they see the dashboard. Otherwise, they see an error message."
... )
```

#### convert_with_examples(text, examples, title=None)

Convert with few-shot examples for better quality.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description
  * **examples** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – List of {“description”: “…”, “mermaid”: “…”} examples
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

#### refine(diagram, feedback, current_mermaid)

Refine an existing diagram based on feedback.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Current diagram
  * **feedback** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – User feedback/instructions
  * **current_mermaid** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Current Mermaid representation
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Refined DiagramIR

### Example

```pycon
>>> diagram = converter.convert("User login process")
>>> from ij.renderers import MermaidRenderer
>>> mermaid = MermaidRenderer().render(diagram)
>>> refined = converter.refine(
...     diagram,
...     "Add a step for password reset if login fails",
...     mermaid
... )
```

### *exception* ij.converters.llm_converter.UnusableDiagramError(message, `*`, raw, unparsed_lines)

Bases: [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)

Model output that holds no usable diagram.

#### raw

The model’s output, as returned

#### unparsed_lines

The lines of it the Mermaid parser could not read


# _autosummary/ij.converters.text_to_ir.html.md

# ij.converters.text_to_ir

Text to DiagramIR converters.

This module provides simple rule-based conversion from structured text
to DiagramIR. Future versions can integrate AI/LLM-based conversion.

### Classes

| [`SimpleTextConverter`](_autosummary/ij.converters.text_to_ir.html.md#ij.converters.text_to_ir.SimpleTextConverter)()     | Simple rule-based text to diagram converter.                 |
|----------------------------------------------------------------------------|--------------------------------------------------------------|
| [`StructuredTextConverter`](_autosummary/ij.converters.text_to_ir.html.md#ij.converters.text_to_ir.StructuredTextConverter)() | More advanced converter supporting branching and conditions. |

### *class* ij.converters.text_to_ir.SimpleTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Simple rule-based text to diagram converter.

Parses structured text like:

- “Start -> Process A -> Decision B”
- “If condition: Process C, else: Process D”

#### convert(text, title=None)

Convert structured text to DiagramIR.

* **Parameters:**
  * **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Input text describing a process/flow
  * **title** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Optional diagram title
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### *class* ij.converters.text_to_ir.StructuredTextConverter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

More advanced converter supporting branching and conditions.

Planned for future implementation to handle:

- Conditional branches
- Parallel flows
- Subprocesses
- Loops


# _autosummary/ij.core.html.md

# ij.core

Core data structures for Idea Junction.

This module provides the intermediate representation (IR) for diagrams,
following the recommendation from research to use AST-like structures
for bidirectional conversion between text, diagrams, and code.

### Classes

| [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)([nodes, edges, metadata])           | Intermediate Representation for diagrams.   |
|------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)(source, target[, label, edge_type, ...]) | Represents an edge in the diagram IR.       |
| [`EdgeType`](_autosummary/ij.core.html.md#ij.core.EdgeType)(\*values)                            | Types of edges connecting nodes.            |
| [`Node`](_autosummary/ij.core.html.md#ij.core.Node)(id, label[, node_type, metadata])        | Represents a node in the diagram IR.        |
| [`NodeType`](_autosummary/ij.core.html.md#ij.core.NodeType)(\*values)                            | Types of nodes in a diagram.                |

### *class* ij.core.DiagramIR(nodes=list(), edges=list(), metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Intermediate Representation for diagrams.

This serves as the central data structure that can be:

- Generated from natural language
- Converted to various diagram formats (Mermaid, PlantUML, D2)
- Manipulated programmatically
- Parsed back from diagram syntax

#### nodes

List of nodes in the diagram

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### edges

List of edges connecting nodes

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)]

#### metadata

Diagram-level properties (title, description, etc.)

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

#### add_edge(edge)

Add an edge to the diagram.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### add_node(node)

Add a node to the diagram.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### get_node(node_id)

Get a node by ID.

* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### validate()

Validate the diagram structure.

* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if the diagram is valid, False otherwise

### *class* ij.core.Edge(source, target, label=None, edge_type=EdgeType.DIRECT, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents an edge in the diagram IR.

#### source

Source node ID

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### target

Target node ID

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### label

Optional edge label

* **Type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### edge_type

Type of edge

* **Type:**
  [`EdgeType`](_autosummary/ij.core.html.md#ij.core.EdgeType)

#### metadata

Additional properties for extensibility

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *class* ij.core.EdgeType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of edges connecting nodes.

#### UNDIRECTED *= 'undirected'*

one edge,
never two opposite ones; `source`/`target` keep the written order.

* **Type:**
  A link with no direction (Mermaid’s open link `a --- b`)

### *class* ij.core.Node(id, label, node_type=NodeType.PROCESS, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Represents a node in the diagram IR.

#### id

Unique identifier for the node

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### label

Display label/text

* **Type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### node_type

Type of node (process, decision, etc.)

* **Type:**
  [`NodeType`](_autosummary/ij.core.html.md#ij.core.NodeType)

#### metadata

Additional properties for extensibility

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]

### *class* ij.core.NodeType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Types of nodes in a diagram.


# _autosummary/ij.diagrams.html.md

# ij.diagrams

Advanced diagram types.

### Classes

| [`ERDiagram`](_autosummary/ij.diagrams.html.md#ij.diagrams.ERDiagram)([title])                                | Entity-Relationship Diagram.                    |
|----------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`Entity`](_autosummary/ij.diagrams.html.md#ij.diagrams.Entity)(name[, fields, metadata])                  | An entity in an ERD.                            |
| [`Field`](_autosummary/ij.diagrams.html.md#ij.diagrams.Field)(name, type[, primary_key, ...])             | A field in an entity.                           |
| [`Relationship`](_autosummary/ij.diagrams.html.md#ij.diagrams.Relationship)(from_entity, to_entity, cardinality) | A relationship between entities.                |
| [`Cardinality`](_autosummary/ij.diagrams.html.md#ij.diagrams.Cardinality)(\*values)                             | Relationship cardinality.                       |
| [`ERDBuilder`](_autosummary/ij.diagrams.html.md#ij.diagrams.ERDBuilder)()                                      | Builder for creating ERDs from various sources. |
| [`StateMachine`](_autosummary/ij.diagrams.html.md#ij.diagrams.StateMachine)([name, initial_state])               | Finite State Machine diagram.                   |
| [`State`](_autosummary/ij.diagrams.html.md#ij.diagrams.State)(name[, state_type, on_enter, on_exit, ...]) | A state in a state machine.                     |
| [`Transition`](_autosummary/ij.diagrams.html.md#ij.diagrams.Transition)(from_state, to_state, trigger[, ...])  | A transition between states.                    |

### *class* ij.diagrams.Cardinality(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Relationship cardinality.

### *class* ij.diagrams.ERDBuilder

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Builder for creating ERDs from various sources.

#### *static* from_dict(schema)

Create ERD from dictionary schema.

* **Parameters:**
  **schema** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)) – Dictionary describing entities and relationships
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram instance

### Example

```pycon
>>> schema = {
...     "entities": {
...         "User": ["id:int:PK", "name:string", "email:string:unique"],
...         "Post": ["id:int:PK", "user_id:int:FK->User", "title:string"]
...     },
...     "relationships": [
...         {"from": "User", "to": "Post", "cardinality": "1:N"}
...     ]
... }
>>> erd = ERDBuilder.from_dict(schema)
```

#### *static* from_sql_ddl(ddl)

Create ERD from SQL DDL statements (basic support).

* **Parameters:**
  **ddl** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – SQL CREATE TABLE statements
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram instance

### *class* ij.diagrams.ERDiagram(title=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Entity-Relationship Diagram.

#### add_entity(entity)

Add an entity to the diagram.

#### add_relationship(from_entity, to_entity, cardinality, label=None)

Add a relationship between entities.

#### to_d2()

Render ERD as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render ERD as Mermaid ER diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid ER diagram syntax

#### to_plantuml()

Render ERD as PlantUML class diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

### *class* ij.diagrams.Entity(name, fields=list(), metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An entity in an ERD.

#### add_field(name, field_type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Add a field to the entity.

### *class* ij.diagrams.Field(name, type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A field in an entity.

### *class* ij.diagrams.Relationship(from_entity, to_entity, cardinality, label=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A relationship between entities.

### *class* ij.diagrams.State(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A state in a state machine.

### *class* ij.diagrams.StateMachine(name='StateMachine', initial_state=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Finite State Machine diagram.

#### add_state(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None)

Add a state to the machine.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
  * **state_type** ([`StateType`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateType)) – Type of state (NORMAL, INITIAL, FINAL)
  * **on_enter** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on entering state
  * **on_exit** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on exiting state

#### add_transition(from_state, trigger, to_state, condition=None, action=None)

Add a transition between states.

* **Parameters:**
  * **from_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Source state name
  * **trigger** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event that triggers the transition
  * **to_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Target state name
  * **condition** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional condition guard
  * **action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional action to perform during transition

#### get_triggers_from_state(state_name)

Get all possible triggers from a given state.

* **Parameters:**
  **state_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of trigger names

#### simulate(initial_state, events)

Simulate state machine execution.

* **Parameters:**
  * **initial_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Starting state
  * **events** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – List of trigger events
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of states visited (including initial)

#### to_d2()

Render state machine as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render state machine as Mermaid state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid state diagram syntax

#### to_plantuml()

Render state machine as PlantUML state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

#### validate()

Validate state machine for common issues.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of validation issues (empty if valid)

### *class* ij.diagrams.Transition(from_state, to_state, trigger, condition=None, action=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A transition between states.

### Modules

| [`erd`](_autosummary/ij.diagrams.erd.html.md#module-ij.diagrams.erd)                     | Entity-Relationship Diagram support.   |
|-------------------------------------------------------------------------------------------------|----------------------------------------|
| [`state_machine`](_autosummary/ij.diagrams.state_machine.html.md#module-ij.diagrams.state_machine) | State Machine diagram support.         |


# _autosummary/ij.diagrams.erd.html.md

# ij.diagrams.erd

Entity-Relationship Diagram support.

Provides tools for creating and rendering ERDs.

### Classes

| [`Cardinality`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.Cardinality)(\*values)                             | Relationship cardinality.                       |
|----------------------------------------------------------------------------------------------------|-------------------------------------------------|
| [`ERDBuilder`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDBuilder)()                                      | Builder for creating ERDs from various sources. |
| [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)([title])                                | Entity-Relationship Diagram.                    |
| [`Entity`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.Entity)(name[, fields, metadata])                  | An entity in an ERD.                            |
| [`Field`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.Field)(name, type[, primary_key, ...])             | A field in an entity.                           |
| [`Relationship`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.Relationship)(from_entity, to_entity, cardinality) | A relationship between entities.                |

### *class* ij.diagrams.erd.Cardinality(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Relationship cardinality.

### *class* ij.diagrams.erd.ERDBuilder

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Builder for creating ERDs from various sources.

#### *static* from_dict(schema)

Create ERD from dictionary schema.

* **Parameters:**
  **schema** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)) – Dictionary describing entities and relationships
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram instance

### Example

```pycon
>>> schema = {
...     "entities": {
...         "User": ["id:int:PK", "name:string", "email:string:unique"],
...         "Post": ["id:int:PK", "user_id:int:FK->User", "title:string"]
...     },
...     "relationships": [
...         {"from": "User", "to": "Post", "cardinality": "1:N"}
...     ]
... }
>>> erd = ERDBuilder.from_dict(schema)
```

#### *static* from_sql_ddl(ddl)

Create ERD from SQL DDL statements (basic support).

* **Parameters:**
  **ddl** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – SQL CREATE TABLE statements
* **Return type:**
  [`ERDiagram`](_autosummary/ij.diagrams.erd.html.md#ij.diagrams.erd.ERDiagram)
* **Returns:**
  ERDiagram instance

### *class* ij.diagrams.erd.ERDiagram(title=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Entity-Relationship Diagram.

#### add_entity(entity)

Add an entity to the diagram.

#### add_relationship(from_entity, to_entity, cardinality, label=None)

Add a relationship between entities.

#### to_d2()

Render ERD as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render ERD as Mermaid ER diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid ER diagram syntax

#### to_plantuml()

Render ERD as PlantUML class diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

### *class* ij.diagrams.erd.Entity(name, fields=list(), metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

An entity in an ERD.

#### add_field(name, field_type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Add a field to the entity.

### *class* ij.diagrams.erd.Field(name, type, primary_key=False, foreign_key=None, nullable=True, unique=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A field in an entity.

### *class* ij.diagrams.erd.Relationship(from_entity, to_entity, cardinality, label=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A relationship between entities.


# _autosummary/ij.diagrams.state_machine.html.md

# ij.diagrams.state_machine

State Machine diagram support.

Provides tools for creating and rendering finite state machines.

### Classes

| [`State`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.State)(name[, state_type, on_enter, on_exit, ...])   | A state in a state machine.                               |
|------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| [`StateMachine`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateMachine)([name, initial_state])                 | Finite State Machine diagram.                             |
| [`StateMachineBuilder`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateMachineBuilder)()                               | Builder for creating state machines from various sources. |
| [`StateType`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateType)(\*values)                                 | Type of state.                                            |
| [`Transition`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.Transition)(from_state, to_state, trigger[, ...])    | A transition between states.                              |

### *class* ij.diagrams.state_machine.State(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A state in a state machine.

### *class* ij.diagrams.state_machine.StateMachine(name='StateMachine', initial_state=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Finite State Machine diagram.

#### add_state(name, state_type=StateType.NORMAL, on_enter=None, on_exit=None)

Add a state to the machine.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
  * **state_type** ([`StateType`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateType)) – Type of state (NORMAL, INITIAL, FINAL)
  * **on_enter** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on entering state
  * **on_exit** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Action to perform on exiting state

#### add_transition(from_state, trigger, to_state, condition=None, action=None)

Add a transition between states.

* **Parameters:**
  * **from_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Source state name
  * **trigger** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event that triggers the transition
  * **to_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Target state name
  * **condition** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional condition guard
  * **action** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional action to perform during transition

#### get_triggers_from_state(state_name)

Get all possible triggers from a given state.

* **Parameters:**
  **state_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State name
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of trigger names

#### simulate(initial_state, events)

Simulate state machine execution.

* **Parameters:**
  * **initial_state** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Starting state
  * **events** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – List of trigger events
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of states visited (including initial)

#### to_d2()

Render state machine as D2 diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax

#### to_mermaid()

Render state machine as Mermaid state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid state diagram syntax

#### to_plantuml()

Render state machine as PlantUML state diagram.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax

#### validate()

Validate state machine for common issues.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  List of validation issues (empty if valid)

### *class* ij.diagrams.state_machine.StateMachineBuilder

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Builder for creating state machines from various sources.

#### *static* from_code(code)

Extract state machine from simple DSL.

* **Parameters:**
  **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – State machine DSL code
* **Return type:**
  [`StateMachine`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateMachine)
* **Returns:**
  StateMachine instance

### Example

```pycon
>>> code = '''
... INITIAL locked
... STATE unlocked
... STATE error FINAL
...
... locked --unlock--> unlocked
... unlocked --lock--> locked
... '''
>>> sm = StateMachineBuilder.from_code(code)
```

#### *static* from_dict(spec)

Create state machine from dictionary specification.

* **Parameters:**
  **spec** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)) – Dictionary describing states and transitions
* **Return type:**
  [`StateMachine`](_autosummary/ij.diagrams.state_machine.html.md#ij.diagrams.state_machine.StateMachine)
* **Returns:**
  StateMachine instance

### Example

```pycon
>>> spec = {
...     "name": "DoorLock",
...     "initial": "locked",
...     "states": {
...         "locked": {"type": "initial"},
...         "unlocked": {},
...         "error": {"type": "final"}
...     },
...     "transitions": [
...         {"from": "locked", "trigger": "unlock", "to": "unlocked"},
...         {"from": "unlocked", "trigger": "lock", "to": "locked"}
...     ]
... }
>>> sm = StateMachineBuilder.from_dict(spec)
```

### *class* ij.diagrams.state_machine.StateType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Type of state.

### *class* ij.diagrams.state_machine.Transition(from_state, to_state, trigger, condition=None, action=None, metadata=dict())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A transition between states.


# _autosummary/ij.export.html.md

# ij.export

Export functionality.

### Functions

| [`quick_export`](_autosummary/ij.export.html.md#ij.export.quick_export)(diagram, output_path[, format, ...])   | Quick export diagram to image.   |
|------------------------------------------------------------------------------------------------------|----------------------------------|

### Classes

| [`ImageExporter`](_autosummary/ij.export.html.md#ij.export.ImageExporter)([format, engine])   | Export diagrams to image formats.   |
|------------------------------------------------------------------------------------|-------------------------------------|

### *class* ij.export.ImageExporter(format='svg', engine='mermaid-cli')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Export diagrams to image formats.

#### check_dependencies()

Check which rendering engines are available.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  Dictionary of engine availability

### Example

```pycon
>>> exporter = ImageExporter()
>>> available = exporter.check_dependencies()
>>> if available['graphviz']:
...     print("Graphviz is installed")
```

#### render(diagram, output_path, width=None, height=None, background='white', theme='default')

Render diagram to image file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **width** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image width in pixels (optional)
  * **height** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image height in pixels (optional)
  * **background** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Background color
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram theme (‘default’, ‘dark’, ‘forest’, ‘neutral’)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful, False otherwise

### Example

```pycon
>>> exporter = ImageExporter(format='png', engine='mermaid-cli')
>>> success = exporter.render(diagram, 'output.png', width=800)
```

### ij.export.quick_export(diagram, output_path, format='svg', engine=None)

Quick export diagram to image.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to export
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Image format (‘svg’, ‘png’, ‘pdf’)
  * **engine** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Rendering engine (auto-detected if None)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> quick_export(diagram, 'diagram.png', format='png')
```

### Modules

| [`image`](_autosummary/ij.export.image.html.md#module-ij.export.image)   | Image export functionality for diagrams.   |
|---------------------------------------------------------------------------------|--------------------------------------------|


# _autosummary/ij.export.image.html.md

# ij.export.image

Image export functionality for diagrams.

Supports exporting diagrams to SVG and PNG formats.

### Functions

| [`quick_export`](_autosummary/ij.export.image.html.md#ij.export.image.quick_export)(diagram, output_path[, format, ...])   | Quick export diagram to image.   |
|------------------------------------------------------------------------------------------------------|----------------------------------|

### Classes

| [`ImageExporter`](_autosummary/ij.export.image.html.md#ij.export.image.ImageExporter)([format, engine])   | Export diagrams to image formats.   |
|------------------------------------------------------------------------------------|-------------------------------------|

### *class* ij.export.image.ImageExporter(format='svg', engine='mermaid-cli')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Export diagrams to image formats.

#### check_dependencies()

Check which rendering engines are available.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  Dictionary of engine availability

### Example

```pycon
>>> exporter = ImageExporter()
>>> available = exporter.check_dependencies()
>>> if available['graphviz']:
...     print("Graphviz is installed")
```

#### render(diagram, output_path, width=None, height=None, background='white', theme='default')

Render diagram to image file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **width** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image width in pixels (optional)
  * **height** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Image height in pixels (optional)
  * **background** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Background color
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Diagram theme (‘default’, ‘dark’, ‘forest’, ‘neutral’)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful, False otherwise

### Example

```pycon
>>> exporter = ImageExporter(format='png', engine='mermaid-cli')
>>> success = exporter.render(diagram, 'output.png', width=800)
```

### ij.export.image.quick_export(diagram, output_path, format='svg', engine=None)

Quick export diagram to image.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to export
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output file path
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Image format (‘svg’, ‘png’, ‘pdf’)
  * **engine** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Rendering engine (auto-detected if None)
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if successful

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> quick_export(diagram, 'diagram.png', format='png')
```


# _autosummary/ij.git_integration.html.md

# ij.git_integration

Git integration for diagram version control and diffing.

Provides tools for comparing diagrams, merging changes, and tracking history.

### Classes

| [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)([added_nodes, removed_nodes, ...])   | Changes between two diagrams.                |
|------------------------------------------------------------------------------------------------------|----------------------------------------------|
| [`DiagramDiff`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramDiff)()                                       | Compare and diff diagrams.                   |
| [`DiagramHistory`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramHistory)()                                    | Track diagram history and changes over time. |

### *class* ij.git_integration.DiagramChanges(added_nodes=list(), removed_nodes=list(), modified_nodes=list(), added_edges=list(), removed_edges=list(), modified_edges=list())

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Changes between two diagrams.

#### *property* has_changes *: [bool](https://docs.python.org/3/builtins/functions.html#bool)*

Check if there are any changes.

#### *property* total_changes *: [int](https://docs.python.org/3/builtins/functions.html#int)*

Count total number of changes.

### *class* ij.git_integration.DiagramDiff

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Compare and diff diagrams.

#### compare(diagram1, diagram2)

Compare two diagrams.

* **Parameters:**
  * **diagram1** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Original diagram
  * **diagram2** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Modified diagram
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges describing differences

### Example

```pycon
>>> differ = DiagramDiff()
>>> changes = differ.compare(old_diagram, new_diagram)
>>> print(f"Added: {len(changes.added_nodes)} nodes")
```

#### compare_files(file1, file2)

Compare two diagram files.

* **Parameters:**
  * **file1** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to first diagram
  * **file2** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to second diagram
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges describing differences

#### generate_diff_report(changes)

Generate human-readable diff report.

* **Parameters:**
  **changes** ([`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)) – DiagramChanges to report
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Formatted diff report string

#### merge(base, branch1, branch2, strategy='union')

Merge two diagram versions with a common base.

* **Parameters:**
  * **base** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Common ancestor diagram
  * **branch1** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – First modified version
  * **branch2** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Second modified version
  * **strategy** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Merge strategy (‘union’, ‘intersection’, ‘ours’, ‘theirs’)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Merged DiagramIR

### Example

```pycon
>>> differ = DiagramDiff()
>>> merged = differ.merge(base, branch1, branch2, strategy='union')
```

### *class* ij.git_integration.DiagramHistory

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Track diagram history and changes over time.

#### add_version(name, diagram)

Add a version to history.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Version name/identifier
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR snapshot

#### compare_versions(name1, name2)

Compare two versions.

* **Parameters:**
  * **name1** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – First version name
  * **name2** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Second version name
* **Return type:**
  [`DiagramChanges`](_autosummary/ij.git_integration.html.md#ij.git_integration.DiagramChanges)
* **Returns:**
  DiagramChanges between versions

#### get_changelog()

Generate changelog across all versions.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Formatted changelog string

#### get_version(name)

Get a specific version.

* **Parameters:**
  **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Version name
* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)]
* **Returns:**
  DiagramIR if found, None otherwise

#### list_versions()

List all version names.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]


# _autosummary/ij.graph_ops.html.md

# ij.graph_ops

Graph operations using NetworkX.

Provides graph manipulation, analysis, and transformation capabilities
following the research recommendation to use NetworkX as the foundation
for graph-based operations.

### Classes

| [`GraphOperations`](_autosummary/ij.graph_ops.html.md#ij.graph_ops.GraphOperations)()   | Graph manipulation and analysis using NetworkX.   |
|----------------------------------------------------------------------|---------------------------------------------------|

### *class* ij.graph_ops.GraphOperations

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Graph manipulation and analysis using NetworkX.

#### *static* find_critical_nodes(diagram)

Find nodes whose removal would disconnect the graph.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`Set`](https://docs.python.org/3/library/typing.html#typing.Set)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]
* **Returns:**
  Set of critical node IDs

#### *static* find_cycles(diagram)

Find all cycles in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of cycles (each cycle is a list of node IDs)

#### *static* find_paths(diagram, source, target)

Find all paths between two nodes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
  * **source** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Source node ID
  * **target** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Target node ID
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of paths (each path is a list of node IDs)

#### *static* from_networkx(G)

Convert NetworkX graph to DiagramIR.

* **Parameters:**
  **G** (`DiGraph`) – NetworkX directed graph
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

#### *static* simplify_diagram(diagram, remove_redundant=True)

Simplify diagram by removing redundant edges and nodes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to simplify
  * **remove_redundant** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, remove transitive edges
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Simplified DiagramIR

#### *static* to_networkx(diagram)

Convert DiagramIR to NetworkX directed graph.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to convert
* **Return type:**
  `DiGraph`
* **Returns:**
  NetworkX DiGraph

#### *static* topological_sort(diagram)

Get topological ordering of nodes (for DAGs).

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to sort
* **Return type:**
  [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of node IDs in topological order, or None if graph has cycles


# _autosummary/ij.layout.html.md

# ij.layout

Layout algorithms for diagram positioning.

### Classes

| [`LayoutEngine`](_autosummary/ij.layout.html.md#ij.layout.LayoutEngine)([algorithm])              | Apply layout algorithms to diagrams.                        |
|-----------------------------------------------------------------------------------------|-------------------------------------------------------------|
| [`ForceDirectedLayout`](_autosummary/ij.layout.html.md#ij.layout.ForceDirectedLayout)([iterations, ...]) | Force-directed layout using Fruchterman-Reingold algorithm. |
| [`HierarchicalLayout`](_autosummary/ij.layout.html.md#ij.layout.HierarchicalLayout)([direction, ...])   | Hierarchical layout using Sugiyama algorithm.               |

### *class* ij.layout.ForceDirectedLayout(iterations=100, optimal_distance=100, repulsion_strength=5000, attraction_strength=0.1, cooling_factor=0.95)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Force-directed layout using Fruchterman-Reingold algorithm.

#### compute(diagram)

Compute node positions using force-directed layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### *class* ij.layout.HierarchicalLayout(direction='TB', layer_spacing=100, node_spacing=150)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Hierarchical layout using Sugiyama algorithm.

#### compute(diagram)

Compute node positions using hierarchical layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### *class* ij.layout.LayoutEngine(algorithm='hierarchical', \*\*kwargs)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Apply layout algorithms to diagrams.

#### apply(diagram)

Apply layout algorithm to diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### Example

```pycon
>>> engine = LayoutEngine(algorithm='force-directed')
>>> positions = engine.apply(diagram)
>>> print(positions['node1'])  # (x, y)
(150.0, 200.0)
```

### Modules

| [`force_directed`](_autosummary/ij.layout.force_directed.html.md#module-ij.layout.force_directed)   | Force-directed graph layout algorithm.         |
|---------------------------------------------------------------------------------------------------|------------------------------------------------|
| [`hierarchical`](_autosummary/ij.layout.hierarchical.html.md#module-ij.layout.hierarchical)       | Hierarchical (layered) graph layout algorithm. |
| [`layout_engine`](_autosummary/ij.layout.layout_engine.html.md#module-ij.layout.layout_engine)     | Layout engine for positioning diagram nodes.   |


# _autosummary/ij.layout.force_directed.html.md

# ij.layout.force_directed

Force-directed graph layout algorithm.

### Classes

| [`ForceDirectedLayout`](_autosummary/ij.layout.force_directed.html.md#ij.layout.force_directed.ForceDirectedLayout)([iterations, ...])   | Force-directed layout using Fruchterman-Reingold algorithm.   |
|-------------------------------------------------------------------------------------------|---------------------------------------------------------------|

### *class* ij.layout.force_directed.ForceDirectedLayout(iterations=100, optimal_distance=100, repulsion_strength=5000, attraction_strength=0.1, cooling_factor=0.95)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Force-directed layout using Fruchterman-Reingold algorithm.

#### compute(diagram)

Compute node positions using force-directed layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions


# _autosummary/ij.layout.hierarchical.html.md

# ij.layout.hierarchical

Hierarchical (layered) graph layout algorithm.

### Classes

| [`HierarchicalLayout`](_autosummary/ij.layout.hierarchical.html.md#ij.layout.hierarchical.HierarchicalLayout)([direction, ...])   | Hierarchical layout using Sugiyama algorithm.   |
|-----------------------------------------------------------------------------------------|-------------------------------------------------|

### *class* ij.layout.hierarchical.HierarchicalLayout(direction='TB', layer_spacing=100, node_spacing=150)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Hierarchical layout using Sugiyama algorithm.

#### compute(diagram)

Compute node positions using hierarchical layout.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions


# _autosummary/ij.layout.layout_engine.html.md

# ij.layout.layout_engine

Layout engine for positioning diagram nodes.

### Classes

| [`LayoutEngine`](_autosummary/ij.layout.layout_engine.html.md#ij.layout.layout_engine.LayoutEngine)([algorithm])   | Apply layout algorithms to diagrams.   |
|------------------------------------------------------------------------------|----------------------------------------|

### *class* ij.layout.layout_engine.LayoutEngine(algorithm='hierarchical', \*\*kwargs)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Apply layout algorithms to diagrams.

#### apply(diagram)

Apply layout algorithm to diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to layout
* **Return type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Tuple`](https://docs.python.org/3/library/typing.html#typing.Tuple)[[`float`](https://docs.python.org/3/builtins/functions.html#float), [`float`](https://docs.python.org/3/builtins/functions.html#float)]]
* **Returns:**
  Dictionary mapping node IDs to (x, y) positions

### Example

```pycon
>>> engine = LayoutEngine(algorithm='force-directed')
>>> positions = engine.apply(diagram)
>>> print(positions['node1'])  # (x, y)
(150.0, 200.0)
```


# _autosummary/ij.parsers.html.md

# ij.parsers

Diagram parsers for various formats.

### Classes

| [`MermaidParser`](_autosummary/ij.parsers.html.md#ij.parsers.MermaidParser)(\*[, strict])   | Parses Mermaid flowchart syntax to DiagramIR.   |
|--------------------------------------------------------------------------------|-------------------------------------------------|
| [`D2Parser`](_autosummary/ij.parsers.html.md#ij.parsers.D2Parser)()                    | Parse D2 syntax to DiagramIR.                   |

### Exceptions

| [`MermaidParseWarning`](_autosummary/ij.parsers.html.md#ij.parsers.MermaidParseWarning)   | Warns that a Mermaid line could not be interpreted and was skipped.   |
|------------------------------------------------------------------------|-----------------------------------------------------------------------|

### *class* ij.parsers.D2Parser

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parse D2 syntax to DiagramIR.

Supports basic D2 syntax including:

- Node definitions with shapes and labels
- Edge connections with labels
- Direction metadata

#### parse(d2_text)

Parse D2 syntax to DiagramIR.

* **Parameters:**
  **d2_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – D2 diagram source
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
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
```

#### parse_file(filename)

Parse D2 file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to D2 file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### *exception* ij.parsers.MermaidParseWarning

Bases: [`UserWarning`](https://docs.python.org/3/builtins/exceptions.html#UserWarning)

Warns that a Mermaid line could not be interpreted and was skipped.

### *class* ij.parsers.MermaidParser(`*`, strict=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parses Mermaid flowchart syntax to DiagramIR.

Supports basic flowchart syntax including:

- Node definitions with various shapes, standalone or inline on an edge line,
  before or after the first use of the node (the last label and shape win)
- Edge connections with labels, including chained edges
- Title metadata

A line matching none of the above is reported instead of being dropped:
see `unparsed_lines` and the `strict` argument.

#### strict

Whether an unparseable line raises instead of warning

#### nodes

Nodes found by the last parse, keyed by node id

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### edges

Edges found by the last parse

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)]

#### metadata

Diagram-level metadata (title, direction) from the last parse

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)

#### unparsed_lines

Lines the last parse could not interpret

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### parse(mermaid_text)

Parse Mermaid syntax to DiagramIR.

* **Parameters:**
  **mermaid_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid flowchart syntax
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If `strict` is set and a line cannot be parsed

### Example

```pycon
>>> parser = MermaidParser()
>>> diagram = parser.parse('''flowchart TD
...     start([Start]) --> check{Ok?}
...     check --|Yes|--> done([Done])''')
```

```pycon
>>> [(node.id, node.node_type.value) for node in diagram.nodes]
[('start', 'start'), ('check', 'decision'), ('done', 'end')]
>>> [(edge.source, edge.target, edge.label) for edge in diagram.edges]
[('start', 'check', None), ('check', 'done', 'Yes')]
```

#### parse_file(filename)

Parse Mermaid file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to Mermaid file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Modules

| [`d2`](_autosummary/ij.parsers.d2.html.md#module-ij.parsers.d2)           | D2 diagram parser.      |
|------------------------------------------------------------------------------------|-------------------------|
| [`mermaid`](_autosummary/ij.parsers.mermaid.html.md#module-ij.parsers.mermaid) | Mermaid diagram parser. |


# _autosummary/ij.parsers.d2.html.md

# ij.parsers.d2

D2 diagram parser.

Parses D2 (Terrastruct) syntax to DiagramIR, completing bidirectional
support for the modern D2 format.

### Classes

| [`D2Parser`](_autosummary/ij.parsers.d2.html.md#ij.parsers.d2.D2Parser)()   | Parse D2 syntax to DiagramIR.   |
|---------------------------------------------------------------|---------------------------------|

### Exceptions

| [`D2ParseWarning`](_autosummary/ij.parsers.d2.html.md#ij.parsers.d2.D2ParseWarning)   | Warns that part of a D2 line could not be interpreted and was dropped.   |
|-------------------------------------------------------------------|--------------------------------------------------------------------------|

### *exception* ij.parsers.d2.D2ParseWarning

Bases: [`UserWarning`](https://docs.python.org/3/builtins/exceptions.html#UserWarning)

Warns that part of a D2 line could not be interpreted and was dropped.

### *class* ij.parsers.d2.D2Parser

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parse D2 syntax to DiagramIR.

Supports basic D2 syntax including:

- Node definitions with shapes and labels
- Edge connections with labels
- Direction metadata

#### parse(d2_text)

Parse D2 syntax to DiagramIR.

* **Parameters:**
  **d2_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – D2 diagram source
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation

### Example

```pycon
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
```

#### parse_file(filename)

Parse D2 file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to D2 file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation


# _autosummary/ij.parsers.mermaid.html.md

# ij.parsers.mermaid

Mermaid diagram parser.

Converts Mermaid syntax back to DiagramIR, enabling bidirectional conversion.

Lines the parser cannot interpret are *reported* rather than dropped: each one
is recorded in `MermaidParser.unparsed_lines` and raised as a
`MermaidParseWarning` (or, with `strict=True`, a `ValueError`). Silently
discarding them used to turn generator drift into a silently wrong diagram –
e.g. an LLM emitting `check_user --|Yes|--> show_dashboard` instead of
`check_user -->|Yes| show_dashboard` cost both the edge and the
`check_user{...}` decision node it referenced, with no signal at all.

### Classes

| [`MermaidParser`](_autosummary/ij.parsers.mermaid.html.md#ij.parsers.mermaid.MermaidParser)(\*[, strict])   | Parses Mermaid flowchart syntax to DiagramIR.   |
|--------------------------------------------------------------------------------|-------------------------------------------------|

### Exceptions

| [`MermaidParseWarning`](_autosummary/ij.parsers.mermaid.html.md#ij.parsers.mermaid.MermaidParseWarning)   | Warns that a Mermaid line could not be interpreted and was skipped.   |
|------------------------------------------------------------------------|-----------------------------------------------------------------------|

### *exception* ij.parsers.mermaid.MermaidParseWarning

Bases: [`UserWarning`](https://docs.python.org/3/builtins/exceptions.html#UserWarning)

Warns that a Mermaid line could not be interpreted and was skipped.

### *class* ij.parsers.mermaid.MermaidParser(`*`, strict=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Parses Mermaid flowchart syntax to DiagramIR.

Supports basic flowchart syntax including:

- Node definitions with various shapes, standalone or inline on an edge line,
  before or after the first use of the node (the last label and shape win)
- Edge connections with labels, including chained edges
- Title metadata

A line matching none of the above is reported instead of being dropped:
see `unparsed_lines` and the `strict` argument.

#### strict

Whether an unparseable line raises instead of warning

#### nodes

Nodes found by the last parse, keyed by node id

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Node`](_autosummary/ij.core.html.md#ij.core.Node)]

#### edges

Edges found by the last parse

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Edge`](_autosummary/ij.core.html.md#ij.core.Edge)]

#### metadata

Diagram-level metadata (title, direction) from the last parse

* **Type:**
  [`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)

#### unparsed_lines

Lines the last parse could not interpret

* **Type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### parse(mermaid_text)

Parse Mermaid syntax to DiagramIR.

* **Parameters:**
  **mermaid_text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid flowchart syntax
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation
* **Raises:**
  [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError) – If `strict` is set and a line cannot be parsed

### Example

```pycon
>>> parser = MermaidParser()
>>> diagram = parser.parse('''flowchart TD
...     start([Start]) --> check{Ok?}
...     check --|Yes|--> done([Done])''')
```

```pycon
>>> [(node.id, node.node_type.value) for node in diagram.nodes]
[('start', 'start'), ('check', 'decision'), ('done', 'end')]
>>> [(edge.source, edge.target, edge.label) for edge in diagram.edges]
[('start', 'check', None), ('check', 'done', 'Yes')]
```

#### parse_file(filename)

Parse Mermaid file to DiagramIR.

* **Parameters:**
  **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to Mermaid file
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representation


# _autosummary/ij.plugins.html.md

# ij.plugins

Plugin system for extensibility.

### Functions

| [`register_plugin`](_autosummary/ij.plugins.html.md#ij.plugins.register_plugin)(plugin)   | Register plugin with global manager.        |
|----------------------------------------------------------------------------|---------------------------------------------|
| [`register_transform`](_autosummary/ij.plugins.html.md#ij.plugins.register_transform)(name)  | Decorator to register a transform function. |

### Classes

| [`PluginManager`](_autosummary/ij.plugins.html.md#ij.plugins.PluginManager)()   | Manage and execute plugins.   |
|--------------------------------------------------------------------|-------------------------------|

### *class* ij.plugins.PluginManager

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Manage and execute plugins.

#### apply_transform(transform_name, diagram, \*\*kwargs)

Apply a registered transform.

* **Parameters:**
  * **transform_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of transform
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to transform
  * **\*\*kwargs** – Transform arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### execute_plugin(plugin_name, diagram, \*\*kwargs)

Execute a plugin on a diagram.

* **Parameters:**
  * **plugin_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of plugin to execute
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to process
  * **\*\*kwargs** – Plugin-specific arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### list_plugins()

List all registered plugins.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of plugin information dictionaries

#### list_transforms()

List all registered transforms.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### load_plugin_file(file_path)

Load plugin from a Python file.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to plugin file

### Example

```pycon
>>> manager.load_plugin_file('plugins/my_plugin.py')
```

#### load_plugins_directory(directory)

Load all plugins from a directory.

* **Parameters:**
  **directory** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Directory containing plugin files

### Example

```pycon
>>> manager.load_plugins_directory('~/.ij/plugins')
```

#### register_hook(event, func)

Register a hook for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name (‘pre_render’, ‘post_parse’, etc.)
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Hook function

### Example

```pycon
>>> def on_render(diagram):
...     print(f"Rendering {len(diagram.nodes)} nodes")
>>> manager.register_hook('pre_render', on_render)
```

#### register_plugin(plugin)

Register a plugin.

* **Parameters:**
  **plugin** ([`Plugin`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.Plugin)) – Plugin instance to register

### Example

```pycon
>>> class MyPlugin(Plugin):
...     name = "my_plugin"
...     def process(self, diagram, **kwargs):
...         # Transform diagram
...         return diagram
>>> manager = PluginManager()
>>> manager.register_plugin(MyPlugin())
```

#### register_transform(name, func)

Register a transform function.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Transform name
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Transform function (diagram, \*\*kwargs) -> diagram

### Example

```pycon
>>> def highlight_critical(diagram, start, end):
...     # Highlight path from start to end
...     return diagram
>>> manager.register_transform('highlight-critical', highlight_critical)
```

#### trigger_hooks(event, \*args, \*\*kwargs)

Trigger all hooks for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name
  * **\*args** – Event arguments
  * **\*\*kwargs** – Event keyword arguments

### ij.plugins.register_plugin(plugin)

Register plugin with global manager.

### ij.plugins.register_transform(name)

Decorator to register a transform function.

### Example

```pycon
>>> @register_transform('my-transform')
... def my_transform(diagram, **kwargs):
...     return diagram
```

### Modules

| [`plugin_manager`](_autosummary/ij.plugins.plugin_manager.html.md#module-ij.plugins.plugin_manager)   | Plugin manager for extensible functionality.   |
|----------------------------------------------------------------------------------------------------|------------------------------------------------|


# _autosummary/ij.plugins.plugin_manager.html.md

# ij.plugins.plugin_manager

Plugin manager for extensible functionality.

### Functions

| [`get_global_manager`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.get_global_manager)()     | Get the global plugin manager.              |
|---------------------------------------------------------------------------|---------------------------------------------|
| [`register_plugin`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.register_plugin)(plugin)  | Register plugin with global manager.        |
| [`register_transform`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.register_transform)(name) | Decorator to register a transform function. |

### Classes

| [`Plugin`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.Plugin)()        | Base class for plugins.     |
|------------------------------------------------------------------|-----------------------------|
| [`PluginManager`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.PluginManager)() | Manage and execute plugins. |

### *class* ij.plugins.plugin_manager.Plugin

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Base class for plugins.

#### initialize()

Initialize plugin (called once when loaded).

#### process(diagram, \*\*kwargs)

Process diagram (override in subclass).

* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)

### *class* ij.plugins.plugin_manager.PluginManager

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Manage and execute plugins.

#### apply_transform(transform_name, diagram, \*\*kwargs)

Apply a registered transform.

* **Parameters:**
  * **transform_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of transform
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to transform
  * **\*\*kwargs** – Transform arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### execute_plugin(plugin_name, diagram, \*\*kwargs)

Execute a plugin on a diagram.

* **Parameters:**
  * **plugin_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Name of plugin to execute
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to process
  * **\*\*kwargs** – Plugin-specific arguments
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Transformed DiagramIR

#### list_plugins()

List all registered plugins.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of plugin information dictionaries

#### list_transforms()

List all registered transforms.

* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

#### load_plugin_file(file_path)

Load plugin from a Python file.

* **Parameters:**
  **file_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to plugin file

### Example

```pycon
>>> manager.load_plugin_file('plugins/my_plugin.py')
```

#### load_plugins_directory(directory)

Load all plugins from a directory.

* **Parameters:**
  **directory** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Directory containing plugin files

### Example

```pycon
>>> manager.load_plugins_directory('~/.ij/plugins')
```

#### register_hook(event, func)

Register a hook for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name (‘pre_render’, ‘post_parse’, etc.)
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Hook function

### Example

```pycon
>>> def on_render(diagram):
...     print(f"Rendering {len(diagram.nodes)} nodes")
>>> manager.register_hook('pre_render', on_render)
```

#### register_plugin(plugin)

Register a plugin.

* **Parameters:**
  **plugin** ([`Plugin`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.Plugin)) – Plugin instance to register

### Example

```pycon
>>> class MyPlugin(Plugin):
...     name = "my_plugin"
...     def process(self, diagram, **kwargs):
...         # Transform diagram
...         return diagram
>>> manager = PluginManager()
>>> manager.register_plugin(MyPlugin())
```

#### register_transform(name, func)

Register a transform function.

* **Parameters:**
  * **name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Transform name
  * **func** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)) – Transform function (diagram, \*\*kwargs) -> diagram

### Example

```pycon
>>> def highlight_critical(diagram, start, end):
...     # Highlight path from start to end
...     return diagram
>>> manager.register_transform('highlight-critical', highlight_critical)
```

#### trigger_hooks(event, \*args, \*\*kwargs)

Trigger all hooks for an event.

* **Parameters:**
  * **event** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Event name
  * **\*args** – Event arguments
  * **\*\*kwargs** – Event keyword arguments

### ij.plugins.plugin_manager.get_global_manager()

Get the global plugin manager.

* **Return type:**
  [`PluginManager`](_autosummary/ij.plugins.plugin_manager.html.md#ij.plugins.plugin_manager.PluginManager)

### ij.plugins.plugin_manager.register_plugin(plugin)

Register plugin with global manager.

### ij.plugins.plugin_manager.register_transform(name)

Decorator to register a transform function.

### Example

```pycon
>>> @register_transform('my-transform')
... def my_transform(diagram, **kwargs):
...     return diagram
```


# _autosummary/ij.renderers.html.md

# ij.renderers

Diagram renderers for various formats.

### Classes

| [`MermaidRenderer`](_autosummary/ij.renderers.html.md#ij.renderers.MermaidRenderer)([direction])           | Renders DiagramIR to Mermaid syntax.                                               |
|-----------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [`PlantUMLRenderer`](_autosummary/ij.renderers.html.md#ij.renderers.PlantUMLRenderer)([use_skinparam])      | Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows. |
| [`D2Renderer`](_autosummary/ij.renderers.html.md#ij.renderers.D2Renderer)([layout])                   | Renders DiagramIR to D2 syntax.                                                    |
| [`GraphvizRenderer`](_autosummary/ij.renderers.html.md#ij.renderers.GraphvizRenderer)([layout, graph_type]) | Renders DiagramIR to Graphviz DOT syntax.                                          |
| [`SequenceDiagramRenderer`](_autosummary/ij.renderers.html.md#ij.renderers.SequenceDiagramRenderer)()              | Render DiagramIR as Mermaid sequence diagram.                                      |
| [`InteractionAnalyzer`](_autosummary/ij.renderers.html.md#ij.renderers.InteractionAnalyzer)()                  | Analyze code or text to identify interaction patterns for sequence diagrams.       |

### *class* ij.renderers.D2Renderer(layout='dagre')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to D2 syntax.

D2 is a modern diagram language with clean syntax, multiple layout engines,
and PowerPoint export capabilities.

#### render(diagram)

Render a DiagramIR to D2 syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.renderers.GraphvizRenderer(layout='dot', graph_type='digraph')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Graphviz DOT syntax.

Graphviz is the 30-year-old foundation that underpins PlantUML,
Structurizr, and many other tools.

#### render(diagram)

Render a DiagramIR to DOT syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  DOT syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### render_to_image(diagram, filename, format='png')

Render diagram directly to image using graphviz library.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file (without extension)
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output format (png, svg, pdf, etc.)
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.renderers.InteractionAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze code or text to identify interaction patterns for sequence diagrams.

#### analyze_function_calls(caller, code)

Analyze function calls to create a sequence diagram.

* **Parameters:**
  * **caller** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The calling function/component name
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python code to analyze
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the call sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> code = '''
... api.authenticate(user)
... db.query(user_id)
... cache.store(result)
... '''
>>> diagram = analyzer.analyze_function_calls("client", code)
```

#### from_text_description(text)

Create sequence diagram from text description.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description of interactions
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the interaction sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> text = "User sends request to API. API queries Database. Database returns data to API. API responds to User."
>>> diagram = analyzer.from_text_description(text)
```

### *class* ij.renderers.MermaidRenderer(direction=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Mermaid syntax.

Supports flowchart diagrams with various node shapes and edge types.

#### render(diagram)

Render a DiagramIR to Mermaid syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.renderers.PlantUMLRenderer(use_skinparam=True)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.

PlantUML is the enterprise standard for comprehensive UML diagrams
with support for 25+ diagram types.

```pycon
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
```

#### render(diagram)

Render a DiagramIR to PlantUML syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

### *class* ij.renderers.SequenceDiagramRenderer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Render DiagramIR as Mermaid sequence diagram.

Maps DiagramIR concepts to sequence diagrams:

- Nodes -> Participants
- Edges -> Messages between participants
- Edge labels -> Message content
- EdgeType.DIRECT -> Solid arrows (synchronous)
- EdgeType.CONDITIONAL -> Dashed arrows (asynchronous/return)
- EdgeType.BIDIRECTIONAL -> Bidirectional arrows
- EdgeType.UNDIRECTED -> Solid line, no arrowhead

#### render(diagram)

Render DiagramIR as Mermaid sequence diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram syntax

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> diagram.add_node(Node(id="user", label="User"))
>>> diagram.add_node(Node(id="api", label="API"))
>>> diagram.add_edge(Edge(source="user", target="api", label="Request"))
>>> renderer = SequenceDiagramRenderer()
>>> print(renderer.render(diagram))
sequenceDiagram
    participant user as User
    participant api as API
    user->>api: Request
```

#### render_with_activations(diagram, activations)

Render sequence diagram with participant activations.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **activations** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – List of (participant_id, “activate”/”deactivate”) tuples
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with activations

### Example

```pycon
>>> activations = [("api", "activate"), ("api", "deactivate")]
>>> renderer.render_with_activations(diagram, activations)
```

#### render_with_notes(diagram, notes)

Render sequence diagram with notes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **notes** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – Dict mapping participant IDs to list of notes
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with notes

### Example

```pycon
>>> notes = {"user": ["Note about user"], "api": ["API note"]}
>>> renderer.render_with_notes(diagram, notes)
```

### Modules

| [`d2`](_autosummary/ij.renderers.d2.html.md#module-ij.renderers.d2)             | D2 diagram renderer.                          |
|----------------------------------------------------------------------------------------|-----------------------------------------------|
| [`graphviz`](_autosummary/ij.renderers.graphviz.html.md#module-ij.renderers.graphviz) | Graphviz/DOT diagram renderer.                |
| [`mermaid`](_autosummary/ij.renderers.mermaid.html.md#module-ij.renderers.mermaid)   | Mermaid diagram renderer.                     |
| [`plantuml`](_autosummary/ij.renderers.plantuml.html.md#module-ij.renderers.plantuml) | PlantUML diagram renderer.                    |
| [`sequence`](_autosummary/ij.renderers.sequence.html.md#module-ij.renderers.sequence) | Sequence diagram renderer for Mermaid format. |


# _autosummary/ij.renderers.d2.html.md

# ij.renderers.d2

D2 diagram renderer.

Converts DiagramIR to D2 (Terrastruct) syntax, a modern diagram-as-code
language with excellent aesthetics and bidirectional editing support.

### Classes

| [`D2Renderer`](_autosummary/ij.renderers.d2.html.md#ij.renderers.d2.D2Renderer)([layout])   | Renders DiagramIR to D2 syntax.   |
|-------------------------------------------------------------------------|-----------------------------------|

### *class* ij.renderers.d2.D2Renderer(layout='dagre')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to D2 syntax.

D2 is a modern diagram language with clean syntax, multiple layout engines,
and PowerPoint export capabilities.

#### render(diagram)

Render a DiagramIR to D2 syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  D2 syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/ij.renderers.graphviz.html.md

# ij.renderers.graphviz

Graphviz/DOT diagram renderer.

Converts DiagramIR to DOT (Graphviz) syntax, the foundational graph
visualization language.

### Classes

| [`GraphvizRenderer`](_autosummary/ij.renderers.graphviz.html.md#ij.renderers.graphviz.GraphvizRenderer)([layout, graph_type])   | Renders DiagramIR to Graphviz DOT syntax.   |
|-------------------------------------------------------------------------------------------|---------------------------------------------|

### *class* ij.renderers.graphviz.GraphvizRenderer(layout='dot', graph_type='digraph')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Graphviz DOT syntax.

Graphviz is the 30-year-old foundation that underpins PlantUML,
Structurizr, and many other tools.

#### render(diagram)

Render a DiagramIR to DOT syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  DOT syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### render_to_image(diagram, filename, format='png')

Render diagram directly to image using graphviz library.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file (without extension)
  * **format** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output format (png, svg, pdf, etc.)
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/ij.renderers.mermaid.html.md

# ij.renderers.mermaid

Mermaid diagram renderer.

Converts DiagramIR to Mermaid syntax, following the research recommendation
to use Mermaid for its GitHub integration and simplicity.

### Classes

| [`MermaidRenderer`](_autosummary/ij.renderers.mermaid.html.md#ij.renderers.mermaid.MermaidRenderer)([direction])   | Renders DiagramIR to Mermaid syntax.   |
|---------------------------------------------------------------------------------|----------------------------------------|

### *class* ij.renderers.mermaid.MermaidRenderer(direction=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to Mermaid syntax.

Supports flowchart diagrams with various node shapes and edge types.

#### render(diagram)

Render a DiagramIR to Mermaid syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/ij.renderers.plantuml.html.md

# ij.renderers.plantuml

PlantUML diagram renderer.

A plain sequence of steps is written as an activity diagram (`start`, `:step;`,
`stop`). That syntax has no free edges, so any other diagram (branches, labels on the
edges, cycles, several starts) is written with elements and arrows (`a --> b : yes`),
which hold every node and edge.

### Classes

| [`PlantUMLRenderer`](_autosummary/ij.renderers.plantuml.html.md#ij.renderers.plantuml.PlantUMLRenderer)([use_skinparam])   | Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.   |
|--------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|

### *class* ij.renderers.plantuml.PlantUMLRenderer(use_skinparam=True)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.

PlantUML is the enterprise standard for comprehensive UML diagrams
with support for 25+ diagram types.

```pycon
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
```

#### render(diagram)

Render a DiagramIR to PlantUML syntax.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)


# _autosummary/ij.renderers.sequence.html.md

# ij.renderers.sequence

Sequence diagram renderer for Mermaid format.

Renders DiagramIR as Mermaid sequence diagrams for showing interactions
and message flows between participants over time.

### Classes

| [`InteractionAnalyzer`](_autosummary/ij.renderers.sequence.html.md#ij.renderers.sequence.InteractionAnalyzer)()     | Analyze code or text to identify interaction patterns for sequence diagrams.   |
|----------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`SequenceDiagramRenderer`](_autosummary/ij.renderers.sequence.html.md#ij.renderers.sequence.SequenceDiagramRenderer)() | Render DiagramIR as Mermaid sequence diagram.                                  |

### *class* ij.renderers.sequence.InteractionAnalyzer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Analyze code or text to identify interaction patterns for sequence diagrams.

#### analyze_function_calls(caller, code)

Analyze function calls to create a sequence diagram.

* **Parameters:**
  * **caller** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The calling function/component name
  * **code** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Python code to analyze
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the call sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> code = '''
... api.authenticate(user)
... db.query(user_id)
... cache.store(result)
... '''
>>> diagram = analyzer.analyze_function_calls("client", code)
```

#### from_text_description(text)

Create sequence diagram from text description.

* **Parameters:**
  **text** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Natural language description of interactions
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR representing the interaction sequence

### Example

```pycon
>>> analyzer = InteractionAnalyzer()
>>> text = "User sends request to API. API queries Database. Database returns data to API. API responds to User."
>>> diagram = analyzer.from_text_description(text)
```

### *class* ij.renderers.sequence.SequenceDiagramRenderer

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Render DiagramIR as Mermaid sequence diagram.

Maps DiagramIR concepts to sequence diagrams:

- Nodes -> Participants
- Edges -> Messages between participants
- Edge labels -> Message content
- EdgeType.DIRECT -> Solid arrows (synchronous)
- EdgeType.CONDITIONAL -> Dashed arrows (asynchronous/return)
- EdgeType.BIDIRECTIONAL -> Bidirectional arrows
- EdgeType.UNDIRECTED -> Solid line, no arrowhead

#### render(diagram)

Render DiagramIR as Mermaid sequence diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram syntax

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> diagram.add_node(Node(id="user", label="User"))
>>> diagram.add_node(Node(id="api", label="API"))
>>> diagram.add_edge(Edge(source="user", target="api", label="Request"))
>>> renderer = SequenceDiagramRenderer()
>>> print(renderer.render(diagram))
sequenceDiagram
    participant user as User
    participant api as API
    user->>api: Request
```

#### render_with_activations(diagram, activations)

Render sequence diagram with participant activations.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **activations** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]) – List of (participant_id, “activate”/”deactivate”) tuples
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with activations

### Example

```pycon
>>> activations = [("api", "activate"), ("api", "deactivate")]
>>> renderer.render_with_activations(diagram, activations)
```

#### render_with_notes(diagram, notes)

Render sequence diagram with notes.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to render
  * **notes** ([`Dict`](https://docs.python.org/3/library/typing.html#typing.Dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – Dict mapping participant IDs to list of notes
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Mermaid sequence diagram with notes

### Example

```pycon
>>> notes = {"user": ["Note about user"], "api": ["API note"]}
>>> renderer.render_with_notes(diagram, notes)
```


# _autosummary/ij.transforms.html.md

# ij.transforms

Diagram transformation and optimization utilities.

Provides operations for manipulating, simplifying, and optimizing diagrams.

### Classes

| [`DiagramTransforms`](_autosummary/ij.transforms.html.md#ij.transforms.DiagramTransforms)()   | Transform and optimize diagram structures.   |
|------------------------------------------------------------------------|----------------------------------------------|

### *class* ij.transforms.DiagramTransforms

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Transform and optimize diagram structures.

#### *static* apply_node_filter(diagram, predicate)

Filter nodes using a custom predicate function.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to filter
  * **predicate** ([`Callable`](https://docs.python.org/3/library/typing.html#typing.Callable)[[[`Node`](_autosummary/ij.core.html.md#ij.core.Node)], [`bool`](https://docs.python.org/3/builtins/functions.html#bool)]) – Function that returns True for nodes to keep
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Filtered DiagramIR

### Example

```pycon
>>> # Keep only nodes with labels containing "error"
>>> filtered = DiagramTransforms.apply_node_filter(
...     diagram, lambda n: "error" in n.label.lower()
... )
```

#### *static* extract_subgraph(diagram, root_node_id, max_depth=None)

Extract subgraph starting from a root node.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – Source DiagramIR
  * **root_node_id** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – ID of root node
  * **max_depth** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]) – Maximum depth to traverse (None = unlimited)
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR containing subgraph

### Example

```pycon
>>> # Extract subgraph from node 'start' with depth 2
>>> subgraph = DiagramTransforms.extract_subgraph(diagram, "start", max_depth=2)
```

#### *static* filter_by_node_type(diagram, node_types, keep=True)

Filter diagram by node types.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to filter
  * **node_types** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`NodeType`](_autosummary/ij.core.html.md#ij.core.NodeType)]) – List of NodeTypes to filter
  * **keep** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep only these types; if False, remove these types
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Filtered DiagramIR

### Example

```pycon
>>> # Keep only PROCESS nodes
>>> filtered = DiagramTransforms.filter_by_node_type(
...     diagram, [NodeType.PROCESS], keep=True
... )
```

#### *static* find_cycles(diagram)

Find all cycles in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]
* **Returns:**
  List of cycles, where each cycle is a list of node IDs

### Example

```pycon
>>> cycles = DiagramTransforms.find_cycles(diagram)
>>> if cycles:
...     print(f"Found {len(cycles)} cycles")
```

#### *static* get_statistics(diagram)

Get statistics about the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to analyze
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  Dictionary containing diagram statistics

### Example

```pycon
>>> stats = DiagramTransforms.get_statistics(diagram)
>>> print(f"Nodes: {stats['node_count']}, Edges: {stats['edge_count']}")
```

#### *static* merge_diagrams(diagrams, title=None)

Merge multiple diagrams into one.

* **Parameters:**
  * **diagrams** ([`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)]) – List of DiagramIR to merge
  * **title** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – Optional title for merged diagram
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Merged DiagramIR

### Example

```pycon
>>> diagram1 = DiagramIR()
>>> diagram2 = DiagramIR()
>>> merged = DiagramTransforms.merge_diagrams([diagram1, diagram2])
```

#### *static* merge_sequential_nodes(diagram, separator=' → ')

Merge sequential nodes into single nodes.

Combines nodes that form a linear sequence with no branching.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to transform
  * **separator** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – String to join labels
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR with merged nodes

#### *static* reverse_edges(diagram)

Reverse all edge directions in the diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to reverse
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  DiagramIR with reversed edges

### Example

```pycon
>>> reversed_diagram = DiagramTransforms.reverse_edges(diagram)
```

#### *static* simplify(diagram, remove_isolated=True)

Simplify diagram by removing redundant nodes and edges.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to simplify
  * **remove_isolated** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Remove nodes with no connections
* **Return type:**
  [`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)
* **Returns:**
  Simplified DiagramIR

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> diagram.add_node(Node(id="a", label="A"))
>>> diagram.add_node(Node(id="isolated", label="Isolated"))
>>> diagram.add_edge(Edge(source="a", target="b"))
>>> simplified = DiagramTransforms.simplify(diagram)
>>> len(simplified.nodes)  # isolated node removed; "b" was never added as a Node
1
```


# _autosummary/ij.validation.html.md

# ij.validation

Diagram validation and linting.

Provides rules and validators to ensure diagram quality and consistency.

### Classes

| [`DiagramLinter`](_autosummary/ij.validation.html.md#ij.validation.DiagramLinter)()                           | Lint diagrams for style and best practices.   |
|--------------------------------------------------------------------------------------------|-----------------------------------------------|
| [`DiagramValidator`](_autosummary/ij.validation.html.md#ij.validation.DiagramValidator)()                        | Validate diagrams against various rules.      |
| [`Severity`](_autosummary/ij.validation.html.md#ij.validation.Severity)(\*values)                        | Issue severity levels.                        |
| [`ValidationIssue`](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)(severity, message[, ...]) | A validation issue found in a diagram.        |
| [`ValidationResult`](_autosummary/ij.validation.html.md#ij.validation.ValidationResult)(is_valid, issues)        | Result of diagram validation.                 |

### *class* ij.validation.DiagramLinter

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Lint diagrams for style and best practices.

#### lint(diagram)

Lint diagram for style issues.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to lint
* **Return type:**
  [`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`ValidationIssue`](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]
* **Returns:**
  List of linting issues

### Example

```pycon
>>> linter = DiagramLinter()
>>> issues = linter.lint(diagram)
>>> for issue in issues:
...     print(f"{issue.severity.value.upper()}: {issue.message}")
```

### *class* ij.validation.DiagramValidator

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Validate diagrams against various rules.

#### validate(diagram, rules=None)

Validate diagram against rules.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to validate
  * **rules** ([`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`List`](https://docs.python.org/3/library/typing.html#typing.List)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]) – List of rule names to check (None = all rules)
* **Return type:**
  [`ValidationResult`](_autosummary/ij.validation.html.md#ij.validation.ValidationResult)
* **Returns:**
  ValidationResult with issues found

### Example

```pycon
>>> validator = DiagramValidator()
>>> result = validator.validate(diagram, rules=['no-cycles', 'no-orphaned-nodes'])
>>> if not result.is_valid:
...     for issue in result.errors:
...         print(f"ERROR: {issue.message}")
```

### *class* ij.validation.Severity(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

Issue severity levels.

### *class* ij.validation.ValidationIssue(severity, message, location=None, rule=None)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

A validation issue found in a diagram.

### *class* ij.validation.ValidationResult(is_valid, issues)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Result of diagram validation.

#### *property* errors *: [List](https://docs.python.org/3/library/typing.html#typing.List)[[ValidationIssue](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]*

Get only error-level issues.

#### *property* warnings *: [List](https://docs.python.org/3/library/typing.html#typing.List)[[ValidationIssue](_autosummary/ij.validation.html.md#ij.validation.ValidationIssue)]*

Get only warning-level issues.


# _autosummary/ij.viewer.html.md

# ij.viewer

Interactive web viewer for diagrams.

### Functions

| [`serve_diagram`](_autosummary/ij.viewer.html.md#ij.viewer.serve_diagram)(diagram[, port, theme, ...])   | Quickly serve a diagram in browser.   |
|-----------------------------------------------------------------------------------------------|---------------------------------------|

### Classes

| [`ViewerServer`](_autosummary/ij.viewer.html.md#ij.viewer.ViewerServer)([port, theme])   | Interactive web server for diagram viewing.   |
|--------------------------------------------------------------------------------|-----------------------------------------------|

### *class* ij.viewer.ViewerServer(port=8080, theme='default')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Interactive web server for diagram viewing.

#### start(diagram, open_browser=True)

Start the viewer server.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser automatically

### Example

```pycon
>>> server = ViewerServer(port=8080)
>>> server.start(diagram)
Server running at http://localhost:8080
Press Ctrl+C to stop
```

#### stop()

Stop the server.

#### update_diagram(diagram)

Update the displayed diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – New DiagramIR to display

### ij.viewer.serve_diagram(diagram, port=8080, theme='default', open_browser=True)

Quickly serve a diagram in browser.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **port** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Port number
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid theme
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> serve_diagram(diagram)
```

### Modules

| [`server`](_autosummary/ij.viewer.server.html.md#module-ij.viewer.server)   | Web server for interactive diagram viewing.   |
|-----------------------------------------------------------------------------------|-----------------------------------------------|


# _autosummary/ij.viewer.server.html.md

# ij.viewer.server

Web server for interactive diagram viewing.

### Functions

| [`serve_diagram`](_autosummary/ij.viewer.server.html.md#ij.viewer.server.serve_diagram)(diagram[, port, theme, ...])   | Quickly serve a diagram in browser.   |
|-----------------------------------------------------------------------------------------------|---------------------------------------|

### Classes

| [`ViewerHandler`](_autosummary/ij.viewer.server.html.md#ij.viewer.server.ViewerHandler)(request, client_address, server)   | HTTP request handler for viewer.            |
|---------------------------------------------------------------------------------------------------|---------------------------------------------|
| [`ViewerServer`](_autosummary/ij.viewer.server.html.md#ij.viewer.server.ViewerServer)([port, theme])                      | Interactive web server for diagram viewing. |

### *class* ij.viewer.server.ViewerHandler(request, client_address, server)

Bases: [`BaseHTTPRequestHandler`](https://docs.python.org/3/library/http.server.html#http.server.BaseHTTPRequestHandler)

HTTP request handler for viewer.

#### do_GET()

Handle GET requests.

#### get_viewer_html()

Generate viewer HTML.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

#### log_message(format, \*args)

Suppress default logging.

#### serve_api()

Serve API endpoints.

#### serve_diagram()

Serve diagram data.

#### serve_html()

Serve the main HTML page.

### *class* ij.viewer.server.ViewerServer(port=8080, theme='default')

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Interactive web server for diagram viewing.

#### start(diagram, open_browser=True)

Start the viewer server.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser automatically

### Example

```pycon
>>> server = ViewerServer(port=8080)
>>> server.start(diagram)
Server running at http://localhost:8080
Press Ctrl+C to stop
```

#### stop()

Stop the server.

#### update_diagram(diagram)

Update the displayed diagram.

* **Parameters:**
  **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – New DiagramIR to display

### ij.viewer.server.serve_diagram(diagram, port=8080, theme='default', open_browser=True)

Quickly serve a diagram in browser.

* **Parameters:**
  * **diagram** ([`DiagramIR`](_autosummary/ij.core.html.md#ij.core.DiagramIR)) – DiagramIR to display
  * **port** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Port number
  * **theme** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Mermaid theme
  * **open_browser** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether to open browser

### Example

```pycon
>>> from ij import DiagramIR, Node, Edge
>>> diagram = DiagramIR()
>>> # ... build diagram ...
>>> serve_diagram(diagram)
```


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-28 10:28 UTC** from commit f479f92 on branch master, for **ij 0.1.24** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | f479f9209b56c95488208cb31cbf904e83552818 |
| Branch              | master                                   |
| Tags at this commit | 0.1.24                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/ij             |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/ij                                                                     |
| Run          | 52275724147                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 69383b77573d9bc332baf5ee9cfd8e0bb99a9a35 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                           |
|---------------|---------------------------|
| theme         | auto (Sphinx theme furo)  |
| accent        | #675900                   |
| api_generator | autosummary               |
| ignore        | tests/, scrap/, examples/ |
| agent_outputs | true                      |
| aggregates    | md                        |
| ai_artifacts  | true                      |

## Package on PyPI

Latest release: 0.1.24, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/ij && cd ij
git checkout f479f9209b56c95488208cb31cbf904e83552818
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


