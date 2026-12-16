"""
Longest Absolute File Path

Given a string representing a file system in a special format, find the
length of the longest absolute path to a file. Directories and files
are separated by newlines; depth is indicated by tab characters.

Reference: https://leetcode.com/problems/longest-absolute-file-path/

Complexity:
    Time:  O(n)
    Space: O(d) where d is the maximum depth
"""

from __future__ import annotations

from algorithms.data_structures.ordered_stack import new_lifo
from algorithms.data_structures.stack import StackFactory, push


def length_longest_path(
    input_str: str, *, stack_factory: StackFactory[int] = list
) -> int:
    """Find the length of the longest absolute path to a file.

    Args:
        stack_factory: Construct empty LIFO storage for this call.
        input_str: A string encoding the file system structure using
            newlines and tabs.

    Returns:
        Length of the longest absolute path to a file, or 0 if no file exists.

    Examples:
        >>> length_longest_path("dir\\n\\tfile.txt")
        12
    """
    current_length = 0
    max_length = 0
    stack = new_lifo(stack_factory)
    for segment in input_str.split("\n"):
        name = segment.lstrip("\t")
        depth = len(segment) - len(name)
        while len(stack) > depth:
            current_length -= stack.pop()
        if "." in name:
            max_length = max(max_length, current_length + len(name))
        elif name:
            directory_length = len(name) + 1
            push(stack, directory_length)
            current_length += directory_length
    return max_length
