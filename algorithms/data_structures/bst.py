"""Binary Search Tree implementation.

A BST is a node-based binary tree where each node's left subtree contains
only nodes with data less than the node's data, and the right subtree
contains only nodes with data greater than the node's data.

Operations and complexities (n = number of nodes):
    - insert:    O(log n) average, O(n) worst case
    - search:    O(log n) average, O(n) worst case
    - size:      O(n)
    - preorder:  O(n)
    - inorder:   O(n)
    - postorder: O(n)

>>> tree = BST()
>>> tree.insert(4)
True
>>> tree.search(4), tree.search(3)
(True, False)
"""

from __future__ import annotations

from algorithms.data_structures.tree import BinaryNode, TreeInput, TreeNode, tree_root
from algorithms.data_structures.tree import Node as LegacyTreeNode


class Node(LegacyTreeNode):
    """Keep the original BST constructor and node identity semantics."""

    def __init__(self, data: int) -> None:
        super().__init__(data)


class BST:
    def __init__(self) -> None:
        self.root: TreeNode | None = None

    def get_root(self) -> TreeNode | None:
        return self.root

    def size(self) -> int:
        """Return the number of nodes in the tree. Complexity: O(n)."""
        return self._recur_size(self.root)

    def _recur_size(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        return 1 + self._recur_size(root.left) + self._recur_size(root.right)

    def search(self, data: int) -> bool:
        """Return True if data exists in the tree. Complexity: O(log n) average."""
        return self._recur_search(self.root, data)

    def _recur_search(self, root: TreeNode | None, data: int) -> bool:
        if root is None:
            return False
        if root.data == data:
            return True
        elif data > root.data:
            return self._recur_search(root.right, data)
        else:
            return self._recur_search(root.left, data)

    def insert(self, data: int) -> bool:
        """Insert data into the tree.

        Return False if data already exists.
        Complexity: O(log n) average.
        """
        if self.root:
            return self._recur_insert(self.root, data)
        else:
            self.root = Node(data)
            return True

    def _recur_insert(self, root: TreeNode, data: int) -> bool:
        if root.data == data:
            return False
        elif data < root.data:
            if root.left:
                return self._recur_insert(root.left, data)
            else:
                root.left = Node(data)
                return True
        else:
            if root.right:
                return self._recur_insert(root.right, data)
            else:
                root.right = Node(data)
                return True

    def preorder(self, root: TreeInput) -> list[int]:
        """Return list of node values in preorder (root, left, right)."""
        return self._traverse(tree_root(root), "pre")

    def inorder(self, root: TreeInput) -> list[int]:
        """Return list of node values in inorder (left, root, right)."""
        return self._traverse(tree_root(root), "in")

    def postorder(self, root: TreeInput) -> list[int]:
        """Return list of node values in postorder (left, right, root)."""
        return self._traverse(tree_root(root), "post")

    @staticmethod
    def _traverse(root: BinaryNode | None, order: str) -> list[int]:
        result: list[int] = []

        def visit(node: BinaryNode | None) -> None:
            if node is None:
                return
            if order == "pre":
                result.append(node.val)
            visit(node.left)
            if order == "in":
                result.append(node.val)
            visit(node.right)
            if order == "post":
                result.append(node.val)

        visit(root)
        return result
