"""
Group Anagrams

Given an array of strings, group anagrams together. Anagrams are words that
contain the same letters in a different order.

Reference: https://leetcode.com/problems/group-anagrams/

Complexity:
    Time:  O(n * k log k) where n is the number of strings and k is max length
    Space: O(n * k)
"""

from __future__ import annotations


def group_anagrams(strings: list[str]) -> list[list[str]]:
    """Group a list of strings by anagram equivalence.

    Args:
        strings: A list of strings to group.

    Returns:
        A list of groups, where each group contains strings that are anagrams.

    Examples:
        >>> group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
        [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    """
    groups: dict[str, list[str]] = {}
    for word in strings:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())
