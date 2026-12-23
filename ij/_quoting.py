"""Quoting of labels and ids in the diagram languages.

Text that a language reads as it stands is written as it stands; anything else goes into
double quotes, so that a label such as ``save(order)`` or an id such as ``get_/users``
gives valid source.
"""

import re

# Letters, digits, spaces and the punctuation Mermaid reads literally. ``end`` is a keyword.
_MERMAID_PLAIN = re.compile(r"(?!.*(?:\bend\b|--))\w[\w .,?!'-]*", re.ASCII)

# A title that YAML (the front matter of a Mermaid diagram) reads as that very text
_YAML_PLAIN = re.compile(r"[^\W\d_](?:[\w .,;?!()/+=*&'\"-]|:(?=\S))*(?<! )")
_YAML_WORDS = {"true", "false", "yes", "no", "on", "off", "null", "y", "n"}


def mermaid_text(text: str) -> str:
    """``text`` as a Mermaid label (of a node or of an edge).

    >>> print(mermaid_text("Is it ready?"), mermaid_text("save(order)"))
    Is it ready? "save(order)"
    >>> print(mermaid_text('say "hi"'))
    "say #quot;hi#quot;"
    """
    if _MERMAID_PLAIN.fullmatch(text):
        return text
    return '"' + text.replace('"', "#quot;").replace("\n", "<br/>") + '"'


def yaml_text(text: str) -> str:
    """``text`` as a YAML value on one line.

    >>> print(yaml_text("My Process"), yaml_text("Control Flow: main"))
    My Process "Control Flow: main"
    """
    text = text.replace("\n", " ")
    if _YAML_PLAIN.fullmatch(text) and text.lower() not in _YAML_WORDS:
        return text
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def quoted(text: str) -> str:
    r"""``text`` as a double-quoted string of D2 or DOT.

    Backslashes are kept as they are (``\n`` breaks the line in both languages), except
    where they would escape a quote.

    >>> print(quoted('say "hi"'), quoted("two\nlines"), quoted("C:\\"))
    "say \"hi\"" "two\nlines" "C:\\"
    """

    def escape(match):
        backslashes, quote = match.groups()
        return backslashes * 2 + ('\\"' if quote else "")

    text = re.sub(r'(\\*)("|\Z)', escape, text)
    return '"' + text.replace("\n", "\\n") + '"'


def unquoted(text: str) -> str:
    r"""The text that :func:`quoted` wrote, given what is between its quotes.

    >>> print(unquoted(r'say \"hi\"'))
    say "hi"
    """
    return re.sub(
        r'(\\+)("|\Z)', lambda m: "\\" * (len(m.group(1)) // 2) + m.group(2), text
    )


DOT_KEYWORDS = frozenset("node edge graph digraph subgraph strict".split())

#: Keys that set a property in D2, so that a node of that name needs quotes
D2_KEYWORDS = frozenset(
    """
    3d animated bold border-radius class classes constraint desc direction double-border
    fill fill-pattern filled font font-color font-size grid-columns grid-gap grid-rows
    height horizontal-gap icon italic label layers left link multiple near opacity
    scenarios shadow shape source-arrowhead steps stroke stroke-dash stroke-width style
    target-arrowhead text-transform tooltip top underline vars vertical-gap width
    """.split()
)


def dot_id(text: str) -> str:
    """``text`` as an id of DOT: as it is when it is a plain word, else quoted.

    >>> print(dot_id("n1"), dot_id("get_/users"), dot_id("Node"))
    n1 "get_/users" "Node"
    """
    return _identifier(text, keywords=DOT_KEYWORDS)


def d2_id(text: str) -> str:
    """``text`` as an id of D2: as it is when it is a plain word, else quoted.

    >>> print(d2_id("n1"), d2_id("a.b"), d2_id("label"))
    n1 "a.b" "label"
    """
    return _identifier(text, keywords=D2_KEYWORDS)


def _identifier(text: str, *, keywords: frozenset) -> str:
    is_plain = re.fullmatch(r"[A-Za-z_]\w*|\d+", text, re.ASCII)
    return text if is_plain and text.lower() not in keywords else quoted(text)
