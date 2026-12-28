"""Quoting of labels and ids in the diagram languages.

Text that a language reads as it stands is written as it stands; anything else goes into
double quotes, so that a label such as ``save(order)`` or an id such as ``get_/users``
gives valid source.
"""

import re
from itertools import chain, count
from typing import Callable, Iterable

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
    text = re.sub("^`", "#96;", text)  # a backtick at the start opens a Markdown text
    return '"' + (text.replace('"', "#quot;").replace("\n", "<br/>") or " ") + '"'


def mermaid_label(token: str) -> str:
    """The text of a Mermaid label, which may be quoted (see :func:`mermaid_text`).

    >>> print(mermaid_label('"say #quot;hi#quot;"'), mermaid_label("a"))
    say "hi" a
    """
    if len(token) < 2 or not token[0] == token[-1] == '"':
        return token
    text = re.sub("^#96;", "`", token[1:-1].replace("#quot;", '"'))
    return "" if text == " " else text


# Words that Mermaid doesn't take for an id (``End`` and ``Style`` are fine)
_MERMAID_KEYWORDS = frozenset(
    """
    _blank _parent _self _top call class classDef click end flowchart graph href
    interpolate linkStyle style subgraph
    """.split()
)


def mermaid_ids(ids: Iterable[str]) -> dict[str, str]:
    """For each id, the one to write in Mermaid: itself when it is a plain word.

    >>> mermaid_ids(["n1", "a b", "a_b", "end"])
    {'n1': 'n1', 'a b': 'a_b_2', 'a_b': 'a_b', 'end': 'end_'}
    """
    return _word_ids(ids, is_keyword=_MERMAID_KEYWORDS.__contains__)


def _word_ids(
    ids: Iterable[str], *, is_keyword: Callable[[str], bool]
) -> dict[str, str]:
    ids = list(ids)
    is_plain = lambda x: re.fullmatch(r"\w+", x) and not is_keyword(x)
    written = {x: x for x in ids if is_plain(x)}
    taken = set(written)
    for x in ids:
        if x not in written:
            word = re.sub(r"\W+", "_", x)
            word = word if is_plain(word) else word + "_"
            candidates = chain([word], (f"{word}_{n}" for n in count(2)))
            written[x] = next(c for c in candidates if c not in taken)
            taken.add(written[x])
    return {x: written[x] for x in ids}


# Words, in any case, that start a line of their own in PlantUML, so that ``title --> a``
# is no edge
_PLANTUML_KEYWORDS = frozenset(
    "caption footer header legend mainframe sprite title".split()
)

# What PlantUML reads as markup, a function or an escape, rather than as text: these
# characters, doubled ones (``**bold**``), the ``/'`` of a comment, a mark at the start of
# a line (``* item``), and the arrowhead that may end the label of an edge
_PLANTUML_MARKUP = re.compile(
    r"""["\\<~]|[%$](?=\w)|&(?=\#|\w+;)|([^\w\s]|_)\1+|/(?=')|(?m:^\s*)[^\w\s]|>(?=\s*\Z)"""
)


def plantuml_ids(ids: Iterable[str]) -> dict[str, str]:
    """For each id, the one to write in PlantUML: itself when it is a plain word.

    >>> plantuml_ids(["n1", "a b", "Title"])
    {'n1': 'n1', 'a b': 'a_b', 'Title': 'Title_'}
    """
    return _word_ids(ids, is_keyword=lambda x: x.lower() in _PLANTUML_KEYWORDS)


def plantuml_text(text: str) -> str:
    r"""``text`` on one line of PlantUML, which shows it as it stands.

    >>> print(plantuml_text("Is it: ok?"), plantuml_text('say "hi"'), plantuml_text("a\nb"))
    Is it: ok? say <U+0022>hi<U+0022> a\nb
    """
    escape = lambda match: "".join(
        c if c.isspace() else f"<U+{ord(c):04X}>" for c in match.group()
    )
    text = "\n".join(text.splitlines())
    if not text.strip():
        return "<U+0020>"  # no text at all is an error
    return _PLANTUML_MARKUP.sub(escape, text).replace("\n", r"\n")


def plantuml_label(token: str) -> str:
    r"""The text that :func:`plantuml_text` wrote.

    >>> print(plantuml_label("say <U+0022>hi<U+0022>"))
    say "hi"
    """
    text = token.replace(r"\n", "\n")
    text = re.sub(r"<U\+([0-9A-Fa-f]{4,5})>", lambda m: chr(int(m.group(1), 16)), text)
    return text if text.strip() else ""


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

#: Keys that set a property in D2 (``_`` is the parent), so that a node of that name
#: needs quotes
D2_KEYWORDS = frozenset(
    """
    _ 3d animated bold border-radius class classes constraint desc direction double-border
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
