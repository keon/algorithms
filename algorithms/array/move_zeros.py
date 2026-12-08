"""
Move Zeros

Move all zeros in an array to the end while preserving the relative order
of the non-zero (and non-integer-zero) elements.

Reference: https://leetcode.com/problems/move-zeroes/

Complexity:
    move_zeros:          Time O(n), Space O(n)
    move_zeros_in_place: Time O(n), Space O(1)
"""

from __future__ import annotations

from typing import Any


def move_zeros(array: list[Any]) -> list[Any]:
    """Move all integer zeros to the end, preserving order of other elements.

    Boolean False is not treated as zero.

    Args:
        array: Input list with mixed types.

    Returns:
        New list with all integer 0s moved to the end.

    Examples:
        >>> move_zeros([False, 1, 0, 1, 2, 0, 1, 3, "a"])
        [False, 1, 1, 2, 1, 3, 'a', 0, 0]
        >>> move_zeros([])
        []
        >>> move_zeros([0, 0, 0])
        [0, 0, 0]
        >>> move_zeros([1, 2, 3])
        [1, 2, 3]
    """
    result = []
    zeros = 0

    for element in array:
        if element == 0 and type(element) is not bool:
            zeros += 1
        else:
            result.append(element)

    result.extend([0] * zeros)
    return result


def move_zeros_in_place(array: list[Any]) -> list[Any]:
    """Move all integer zeros to the end in-place using O(1) extra space.

    Boolean False is not treated as zero.

    Args:
        array: Input list to be modified in-place.

    Returns:
        The same list with all integer 0s moved to the end.

    Examples:
        >>> move_zeros_in_place([False, 1, 0, 1, 2, 0, 1, 3, "a"])
        [False, 1, 1, 2, 1, 3, 'a', 0, 0]
        >>> move_zeros_in_place([])
        []
        >>> move_zeros_in_place([0, 0, 1])
        [1, 0, 0]
    """
    insert_pos = 0

    for element in array:
        if not (element == 0 and type(element) is not bool):
            array[insert_pos] = element
            insert_pos += 1

    while insert_pos < len(array):
        array[insert_pos] = 0
        insert_pos += 1

    return array