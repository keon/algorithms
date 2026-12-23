"""
Given a binary tree, return the zigzag level order traversal
of its nodes' values.
(ie, from left to right, then right to left
for the next level and alternate between).

For example:
Given binary tree [3,9,20,null,null,15,7],
    3
   / \
  9  20
    /  \
   15   7
return its zigzag level order traversal as:
[
  [3],
  [20,9],
  [15,7]
]

Visiting n nodes takes O(n) time and O(n) result space. The pending level uses
O(w) space for maximum width w.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> zigzag_level(tree)
[[2], [3, 1]]
"""

from algorithms.data_structures.tree import TreeInput

from .traversal_level_order import level_order


def zigzag_level(root: TreeInput) -> list[list[int]]:
    levels = level_order(root)
    for i in range(1, len(levels), 2):
        levels[i].reverse()
    return levels
