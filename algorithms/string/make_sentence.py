"""
Make Sentence

For a given string and dictionary, count how many sentences can be formed
from the string such that all words are contained in the dictionary.

Reference: https://en.wikipedia.org/wiki/Word_break_problem

Complexity:
    Time:  O(n * L) for total dictionary length L
    Space: O(n + d) for n characters and d distinct words
"""

from __future__ import annotations

count = 0


def make_sentence(text_piece: str, dictionaries: list[str]) -> bool:
    """Check if a string can be segmented into dictionary words and count ways.

    Updates the global ``count`` variable with the number of valid segmentations.

    Args:
        text_piece: The string to segment.
        dictionaries: A list of valid dictionary words.

    Returns:
        True if any segmentation is possible.

    Examples:
        >>> make_sentence("applet", ["", "app", "let", "t", "apple", "applet"])
        True
    """
    global count
    words = set(dictionaries) - {""}
    ways = [0] * (len(text_piece) + 1)
    ways[0] = 1
    for start in range(len(text_piece)):
        if ways[start]:
            for word in words:
                if text_piece.startswith(word, start):
                    ways[start + len(word)] += ways[start]
    count = ways[-1]
    return count > 0
