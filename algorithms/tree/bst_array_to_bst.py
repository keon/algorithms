"""
Given an array where elements are sorted in ascending order,
convert it to a height balanced BST.

For an array with O(1) indexing, construction takes O(n) time, O(n) output space
and O(log n) call stack space.

>>> from algorithms.data_structures import to_level_order
>>> to_level_order(array_to_bst([1, 2, 3]))
[2, 1, 3]
"""

from collections.abc import Sequence

from algorithms.data_structures.tree import TreeNode


def array_to_bst(nums: Sequence[int]) -> TreeNode | None:
    """Construct a balanced linked tree in linear time without slicing."""

    def build(start: int, end: int) -> TreeNode | None:
        if start == end:
            return None
        mid = (start + end) // 2
        return TreeNode(nums[mid], build(start, mid), build(mid + 1, end))

    return build(0, len(nums))
