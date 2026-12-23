"""
Make Sentence

For a given string and dictionary, count how many sentences can be formed
from the string such that all words are contained in the dictionary.

Reference: https://en.wikipedia.org/wiki/Word_break_problem

Complexity for n characters and k dictionary entries of total length L:
    Time:  O(k + L + n * (1 + L)) on average with unit-cost integer addition
    Space: O(n + k) slots for prefix counts and word references

For "a" repeated n times with words "a" and "aa", counts grow like Fibonacci
numbers. The additions then take linear time in the bit length of the counts,
and the prefix table stores a total of Theta(n^2) bits.
"""

from __future__ import annotations

count = 0


def _count_segmentations(text: str, words: set[str]) -> int:
    """Count ways to split text into nonempty words.

    >>> _count_segmentations("aaaa", {"a", "aa"})
    5
    >>> _count_segmentations("catsandog", {"cats", "dog", "sand", "and", "cat"})
    0
    """
    # The empty prefix has one segmentation, with no words.
    ways = [0] * (len(text) + 1)
    ways[0] = 1
    for start in range(len(text)):
        if not ways[start]:
            continue
        for word in words:
            if word and text.startswith(word, start):
                ways[start + len(word)] += ways[start]
    return ways[-1]


def make_sentence(text_piece: str, dictionaries: list[str]) -> bool:
    """Check if a string can be segmented into dictionary words and count ways.

    Set the global ``count`` to the number of segmentations for this call.
    Empty words and duplicate dictionary entries are ignored.

    Args:
        text_piece: The string to segment.
        dictionaries: A list of valid dictionary words.

    Returns:
        True if any segmentation is possible, including for the empty string.

    Examples:
        >>> make_sentence("applet", ["", "app", "let", "t", "apple", "applet"])
        True
        >>> make_sentence("apps", ["", "app"])
        False
        >>> make_sentence("a" * 2000, ["a"])
        True
    """
    global count
    count = _count_segmentations(text_piece, set(dictionaries))
    return count > 0
