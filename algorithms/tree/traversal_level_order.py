"""
Given a binary tree, return the level order traversal of
its nodes' values. (ie, from left to right, level by level).

For example:
Given binary tree [3,9,20,null,null,15,7],
    3
   / \
  9  20
    /  \
   15   7
return its level order traversal as:
[
  [3],
  [9,20],
  [15,7]
]

Visiting n nodes takes O(n) time and O(n) result space. The pending level uses
O(w) space for maximum width w.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> level_order(tree)
[[2], [1, 3]]
"""

from collections.abc import Iterator

from algorithms.data_structures.tree import TreeInput, tree_root


def level_order(root: TreeInput) -> list[list[int]]:
    return list(_levels(root))


def _levels(root: TreeInput) -> Iterator[list[int]]:
    """Yield each level left to right without storing the entire traversal."""
    root = tree_root(root)
    if root is None:
        return
    level = [root]
    while level:
        current = []
        new_level = []
        for node in level:
            current.append(node.val)
            if node.left is not None:
                new_level.append(node.left)
            if node.right is not None:
                new_level.append(node.right)
        level = new_level
        yield current
