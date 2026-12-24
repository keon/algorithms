"""
Longest Substring Without Repeating Characters

Given a string, find the length of the longest substring without repeating
characters. Multiple algorithm variants are provided.

Reference: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Complexity:
    Time:  O(n) for all variants
    Space: O(min(n, m)) where m is the charset size
"""

from __future__ import annotations


def longest_non_repeat_v1(string: str) -> int:
    """Find the length of the longest substring without repeating characters.

    Args:
        string: Input string to search.

    Returns:
        Length of the longest non-repeating substring.

    Examples:
        >>> longest_non_repeat_v1("abcabcbb")
        3
    """
    return get_longest_non_repeat_v1(string)[0]


def longest_non_repeat_v2(string: str) -> int:
    """Find the length of the longest substring without repeating characters.

    Args:
        string: Input string to search.

    Returns:
        Length of the longest non-repeating substring.

    Examples:
        >>> longest_non_repeat_v2("abcabcbb")
        3
    """
    return get_longest_non_repeat_v2(string)[0]


def get_longest_non_repeat_v1(string: str) -> tuple[int, str]:
    """Find the longest substring without repeating characters.

    Args:
        string: Input string to search.

    Returns:
        A tuple of (length, substring) for the longest non-repeating substring.

    Examples:
        >>> get_longest_non_repeat_v1("abcabcbb")
        (3, 'abc')
    """
    if string is None:
        return 0, ""
    best_start = 0
    char_index: dict[str, int] = {}
    max_length = 0
    start = 0
    for index, char in enumerate(string):
        start = max(start, char_index.get(char, 0))
        char_index[char] = index + 1
        if index - start + 1 > max_length:
            max_length = index - start + 1
            best_start = start
    return max_length, string[best_start : best_start + max_length]


def get_longest_non_repeat_v2(string: str) -> tuple[int, str]:
    """Find the longest substring without repeating characters.

    Args:
        string: Input string to search.

    Returns:
        A tuple of (length, substring) for the longest non-repeating substring.

    Examples:
        >>> get_longest_non_repeat_v2("abcabcbb")
        (3, 'abc')
    """
    if string is None:
        return 0, ""
    best_start = 0
    start, max_length = 0, 0
    used_char: dict[str, int] = {}
    for index, char in enumerate(string):
        if char in used_char and start <= used_char[char]:
            start = used_char[char] + 1
        elif index - start + 1 > max_length:
            max_length = index - start + 1
            best_start = start
        used_char[char] = index
    return max_length, string[best_start : best_start + max_length]


def get_longest_non_repeat_v3(string: str) -> tuple[int, str]:
    """Find the longest substring without repeating characters using sliding window.

    Args:
        string: Input string to search.

    Returns:
        A tuple of (length, substring) for the longest non-repeating substring.

    Examples:
        >>> get_longest_non_repeat_v3("abcabcbb")
        (3, 'abc')
    """
    seen: set[str] = set()
    start = best_start = best_length = 0
    for end, char in enumerate(string, 1):
        while char in seen:
            seen.remove(string[start])
            start += 1
        seen.add(char)
        if end - start > best_length:
            best_start, best_length = start, end - start
    return best_length, string[best_start : best_start + best_length]
