"""Guessing the type of a node from the words of its label."""

import re
from functools import lru_cache
from typing import Iterable

_LETTER = r"[^\W\d_]"


@lru_cache(maxsize=None)
def _word_pattern(word: str) -> "re.Pattern[str]":
    """Matches ``word`` and its regular verb and plural forms, as whole words."""
    stem, last = re.escape(word[:-1]), re.escape(word[-1])
    if last == "e":  # save, saves, saved, saving
        ending = "(?:e|es|ed|ing)"
    elif last == "y":  # verify, verifies, verified, verifying
        ending = "(?:y|ies|ied|ying)"
    else:  # stop, stops, stopped, stopping; finishes
        ending = f"{last}(?:e?s|{last}?(?:ed|ing))?"
    return re.compile(rf"(?<!{_LETTER}){stem}{ending}(?!{_LETTER})", re.IGNORECASE)


def mentions(text: str, words: Iterable[str]) -> bool:
    """Whether ``text`` has one of the ``words``, whole: "Send" does not mention "end".

    Regular forms of a word count ("validates", "saving"), as do words joined as in
    code ("check_user", "checkUser", "HTTPCheck").

    >>> mentions("Send email", ["end"]), mentions("The end", ["end"])
    (False, True)
    >>> mentions("Validating input", ["validate"]), mentions("checkUser", ["check"])
    (True, True)
    """
    text = re.sub(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", text)
    return any(_word_pattern(word).search(text) for word in words)
