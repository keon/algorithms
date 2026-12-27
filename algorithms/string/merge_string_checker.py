"""
Merge String Checker

Determine if a given string can be formed by interleaving two other strings,
preserving the character order from each part.

Reference: https://leetcode.com/problems/interleaving-string/

Complexity for input parts of lengths m and n:
    Recursive: exponential worst-case time, O(m + n) recursion depth.
    Iterative: O((m + 1) * (n + 1)) time, O(min(m, n) + 1) space.
"""

from __future__ import annotations


def is_merge_recursive(text: str, part1: str, part2: str) -> bool:
    """Check if text is an interleaving of part1 and part2 recursively.

    Args:
        text: The merged string to verify.
        part1: The first source string.
        part2: The second source string.

    Returns:
        True if text is a valid interleaving of part1 and part2.

    Examples:
        >>> is_merge_recursive("codewars", "cdw", "oears")
        True
    """
    if not part1:
        return text == part2
    if not part2:
        return text == part1
    if not text:
        return part1 + part2 == ""
    if text[0] == part1[0] and is_merge_recursive(text[1:], part1[1:], part2):
        return True
    return (text[0] == part2[0]
            and is_merge_recursive(text[1:], part1, part2[1:]))


def is_merge_iterative(text: str, part1: str, part2: str) -> bool:
    """Check if text is an interleaving of part1 and part2 iteratively.

    Args:
        text: The merged string to verify.
        part1: The first source string.
        part2: The second source string.

    Returns:
        True if text is a valid interleaving of part1 and part2.

    Examples:
        >>> is_merge_iterative("codewars", "cdw", "oears")
        True
    """
    if len(text) != len(part1) + len(part2):
        return False

    # After k characters, taking i from part1 implies taking k - i from part2.
    # Different interleavings reaching the same pair have identical suffixes.
    reachable = {0}
    for k, char in enumerate(text):
        next_reachable: set[int] = set()
        for i in reachable:
            j = k - i
            if i < len(part1) and part1[i] == char:
                next_reachable.add(i + 1)
            if j < len(part2) and part2[j] == char:
                next_reachable.add(i)
        if not next_reachable:
            return False
        reachable = next_reachable

    return True
