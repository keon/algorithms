"""
Binary Tree Views

Compute different "views" of a binary tree — the nodes visible when looking
at the tree from a particular direction.

- **Left view**: first node at each level (leftmost).
- **Right view**: last node at each level (rightmost).
- **Top view**: nodes visible when looking from above.
- **Bottom view**: nodes visible when looking from below (last node at each
  horizontal distance).

Reference: https://en.wikipedia.org/wiki/Binary_tree

Complexity (all views):
    Time:  O(n)  — each node is visited once
    Space: O(n)  — queue / dict storage
"""

from __future__ import annotations

from collections import deque

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode

from .traversal_level_order import _levels


def left_view(root: TreeInput) -> list[int]:
    """Return the values visible from the left side of the tree.

    Args:
        root: Root of the binary tree.

    Returns:
        List of node values, one per level, from the left.

    Examples:
        >>> from algorithms.data_structures.tree import TreeNode
        >>> root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        >>> left_view(root)
        [1, 2, 4]
    """
    return [level[0] for level in _levels(root)]


def right_view(root: TreeInput) -> list[int]:
    """Return the values visible from the right side of the tree.

    Args:
        root: Root of the binary tree.

    Returns:
        List of node values, one per level, from the right.

    Examples:
        >>> from algorithms.data_structures.tree import TreeNode
        >>> root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
        >>> right_view(root)
        [1, 3, 4]
    """
    return [level[-1] for level in _levels(root)]


def top_view(root: TreeInput) -> list[int]:
    """Return the values visible when looking at the tree from above.

    Nodes are ordered by horizontal distance from root (left to right).

    Args:
        root: Root of the binary tree.

    Returns:
        List of node values visible from the top.

    Examples:
        >>> from algorithms.data_structures.tree import TreeNode
        >>> root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
        ...                    TreeNode(3, None, TreeNode(6)))
        >>> top_view(root)
        [4, 2, 1, 3, 6]
    """
    return _vertical_view(root, bottom=False)


def bottom_view(root: TreeInput) -> list[int]:
    """Return the values visible when looking at the tree from below.

    Nodes are ordered by horizontal distance from root (left to right).
    When multiple nodes share the same horizontal distance, the last one
    encountered in level-order (bottommost) wins.

    Args:
        root: Root of the binary tree.

    Returns:
        List of node values visible from the bottom.

    Examples:
        >>> from algorithms.data_structures.tree import TreeNode
        >>> root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
        ...                    TreeNode(3, None, TreeNode(6)))
        >>> bottom_view(root)
        [4, 2, 5, 3, 6]
    """
    return _vertical_view(root, bottom=True)


def _vertical_view(root: TreeInput, *, bottom: bool) -> list[int]:
    root = tree_root(root)
    if root is None:
        return []
    hd_map: dict[int, int] = {}
    queue: deque[tuple[BinaryNode, int]] = deque([(root, 0)])
    while queue:
        node, hd = queue.popleft()
        if bottom or hd not in hd_map:
            hd_map[hd] = node.val
        if node.left is not None:
            queue.append((node.left, hd - 1))
        if node.right is not None:
            queue.append((node.right, hd + 1))
    # Each edge moves by one column, so there are no gaps.
    return [hd_map[k] for k in range(min(hd_map), max(hd_map) + 1)]
