"""AVL tree with a height and balance factor stored per subtree.

Insertion and deletion take O(log n) time. Traversing all n keys takes O(n) time.

>>> tree = AvlTree()
>>> for value in (3, 1, 2):
...     tree.insert(value)
>>> tree.in_order_traverse()
[1, 2, 3]
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class _AvlNode:
    val: int
    left_tree: AvlTree
    right_tree: AvlTree

    @property
    def left(self) -> _AvlNode | None:
        return self.left_tree.node

    @property
    def right(self) -> _AvlNode | None:
        return self.right_tree.node


class AvlTree:
    """An AVL search tree. Each child subtree tracks its own height."""

    def __init__(self) -> None:
        # Root node of the tree.
        self.node: _AvlNode | None = None
        self.height = -1
        self.balance = 0

    @property
    def root(self) -> _AvlNode | None:
        """Expose the actual node without leaking empty subtree wrappers."""
        return self.node

    def insert(self, key: int) -> None:
        """
        Insert new key into node
        """
        if not self.node:
            self.node = _AvlNode(key, AvlTree(), AvlTree())
        elif key < self.node.val:
            self.node.left_tree.insert(key)
        elif key > self.node.val:
            self.node.right_tree.insert(key)
        self.re_balance()

    def delete(self, key: int) -> None:
        """Remove a key and rebalance each affected subtree on the way up."""
        if self.node is None:
            return
        if key < self.node.val:
            self.node.left_tree.delete(key)
        elif key > self.node.val:
            self.node.right_tree.delete(key)
        elif self.node.left is None:
            self.node = self.node.right
        elif self.node.right is None:
            self.node = self.node.left
        else:
            successor = self.node.right
            while successor.left is not None:
                successor = successor.left
            self.node.val = successor.val
            self.node.right_tree.delete(successor.val)
        self.re_balance()

    def _refresh(self) -> None:
        """Refresh one subtree after its children have been updated."""
        self.update_heights(recursive=False)
        self.update_balances(recursive=False)

    def re_balance(self) -> None:
        """Repair the current subtree after an insertion or deletion."""
        self._refresh()
        if self.node is None:
            return
        if self.balance > 1:
            if self.node.left_tree.balance < 0:
                self.node.left_tree.rotate_left()
            self.rotate_right()
        elif self.balance < -1:
            if self.node.right_tree.balance > 0:
                self.node.right_tree.rotate_right()
            self.rotate_left()

    def update_heights(self, recursive: bool = True) -> None:
        if self.node is None:
            self.height = -1
            return
        if recursive:
            self.node.left_tree.update_heights()
            self.node.right_tree.update_heights()
        self.height = 1 + max(self.node.left_tree.height, self.node.right_tree.height)

    def update_balances(self, recursive: bool = True) -> None:
        if self.node is None:
            self.balance = 0
            return
        if recursive:
            self.node.left_tree.update_balances()
            self.node.right_tree.update_balances()
        self.balance = self.node.left_tree.height - self.node.right_tree.height

    def rotate_right(self) -> None:
        """Promote the left child, reusing its subtree wrapper for the old root."""
        old = self.node
        assert old is not None and old.left is not None
        new = old.left
        branch = old.left_tree
        old.left_tree = new.right_tree
        branch.node = old
        new.right_tree = branch
        self.node = new
        branch._refresh()
        self._refresh()

    def rotate_left(self) -> None:
        """Promote the right child and refresh the two changed heights."""
        old = self.node
        assert old is not None and old.right is not None
        new = old.right
        branch = old.right_tree
        old.right_tree = new.left_tree
        branch.node = old
        new.left_tree = branch
        self.node = new
        branch._refresh()
        self._refresh()

    def in_order_traverse(self) -> list[int]:
        """Collect the keys in ascending order."""
        result: list[int] = []
        stack: list[_AvlNode] = []
        node = self.node
        while node is not None or stack:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append(node.val)
            node = node.right
        return result
