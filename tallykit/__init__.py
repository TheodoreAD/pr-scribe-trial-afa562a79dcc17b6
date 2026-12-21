"""Count words."""

import re

__all__ = ["count_words", "longest_word", "top_words"]


def count_words(text):
    """How many words `text` has."""
    return len(re.findall(r"[A-Za-z']+", text))


def top_words(text, n=3):
    """The `n` most common words, most common first."""
    counts = {}
    for word in re.findall(r"[A-Za-z']+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda w: (-counts[w], w))[:n]


def longest_word(text):
    """The longest word in `text`; the first one wins a tie."""
    words = re.findall(r"[A-Za-z']+", text)
    return sorted(words, key=len)[0] if words else ""