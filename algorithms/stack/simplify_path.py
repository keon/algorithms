"""
Simplify Path

Given an absolute Unix-style file path, simplify it by resolving '.'
(current directory), '..' (parent directory), and multiple slashes.

Reference: https://leetcode.com/problems/simplify-path/

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from algorithms.data_structures.ordered_stack import new_lifo
from algorithms.data_structures.stack import StackFactory, push, stack_values


def simplify_path(path: str, *, stack_factory: StackFactory[str] = list) -> str:
    """Simplify a Unix-style absolute path.

    Args:
        stack_factory: Construct empty LIFO storage for this call.
        path: An absolute file path string.

    Returns:
        The simplified canonical path.

    Examples:
        >>> simplify_path("/home/")
        '/home'
        >>> simplify_path("/a/./b/../../c/")
        '/c'
    """
    skip = {"..", ".", ""}
    stack = new_lifo(stack_factory)
    tokens = path.split("/")
    for token in tokens:
        if token == "..":
            if stack:
                stack.pop()
        elif token not in skip:
            push(stack, token)
    return "/" + "/".join(stack_values(stack))
