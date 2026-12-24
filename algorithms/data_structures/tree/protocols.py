"""Read-only binary tree interfaces shared by linked and indexed trees.

Reading the root of a built-in representation takes O(1) time and space.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([3, 1])
>>> tree_root(tree) is tree.node(0)
True
"""

from __future__ import annotations

from typing import Protocol, TypeAlias, runtime_checkable

from .nodes import TreeNode


@runtime_checkable
class BinaryNode(Protocol):
    """Read-only access to one node, with stable child identities."""

    @property
    def val(self) -> int: ...

    @property
    def left(self) -> BinaryNode | None: ...

    @property
    def right(self) -> BinaryNode | None: ...


@runtime_checkable
class BinaryTreeLike(Protocol):
    """A container that exposes a binary root, or None when empty."""

    @property
    def root(self) -> BinaryNode | None: ...


TreeInput: TypeAlias = BinaryNode | BinaryTreeLike | None


def tree_root(tree: TreeInput) -> BinaryNode | None:
    """Read a root in constant time, preserving the original node identity."""
    if tree is None or isinstance(tree, (TreeNode, BinaryNode)):
        return tree
    if not isinstance(tree, BinaryTreeLike):
        raise TypeError("Expected a binary node or tree container")
    node = tree.root
    if node is not None and not isinstance(node, BinaryNode):
        raise TypeError("Expected a binary node with val, left and right")
    return node
