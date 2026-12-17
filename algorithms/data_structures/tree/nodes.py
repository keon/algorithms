"""Linked binary tree nodes.

Each node uses O(1) space and provides O(1) access to either child.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TreeNode:
    """A node in a binary tree.

    Attributes:
        val: The value stored in this node.
        left: Reference to the left child.
        right: Reference to the right child.

    Examples:
        >>> root = TreeNode(1, TreeNode(2), TreeNode(3))
        >>> root.left.val
        2
        >>> root.right.val
        3
    """

    val: int = 0
    left: TreeNode | None = None
    right: TreeNode | None = None

    @property
    def data(self) -> int:
        """Alias used by the binary search tree."""
        return self.val

    @data.setter
    def data(self, value: int) -> None:
        self.val = value


class Node(TreeNode):
    """Legacy traversal nodes compare by identity and can be used as keys."""

    def __eq__(self, other: object) -> bool:
        return self is other

    __hash__ = object.__hash__
