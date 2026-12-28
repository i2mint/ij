# ij.renderers.plantuml

PlantUML diagram renderer.

A plain sequence of steps is written as an activity diagram (`start`, `:step;`,
`stop`). That syntax has no free edges, so any other diagram (branches, labels on the
edges, cycles, several starts) is written with elements and arrows (`a --> b : yes`),
which hold every node and edge.

### Classes

| [`PlantUMLRenderer`](#ij.renderers.plantuml.PlantUMLRenderer)([use_skinparam])   | Renders DiagramIR to PlantUML syntax: an activity diagram, or elements and arrows.   |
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
  **diagram** ([`DiagramIR`](ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  PlantUML syntax as a string

#### render_to_file(diagram, filename)

Render diagram and save to file.

* **Parameters:**
  * **diagram** ([`DiagramIR`](ij.core.html.md#ij.core.DiagramIR)) – The diagram to render
  * **filename** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path to output file
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)
