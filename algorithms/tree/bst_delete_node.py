"""
Given a root node reference of a BST and a key, delete the node
with the given key in the BST. Return the root node reference
(possibly updated) of the BST.

Basically, the deletion can be divided into two stages:

Search for a node to remove.
If the node is found, delete the node.
Note: Time complexity should be O(height of tree).

Example:

root = [5,3,6,2,4,null,7]
key = 3

    5
   / \
  3   6
 / \\   \
2   4   7

Given key to delete is 3. So we find the node with value 3 and delete it.

One valid answer is [5,4,6,2,null,null,7], shown in the following BST.

    5
   / \
  4   6
 /     \
2       7

Another valid answer is [5,2,6,null,4,null,7].

    5
   / \
  2   6
   \\   \
    4   7
"""

from algorithms.data_structures import BST, AvlTree, RBTree
from algorithms.data_structures.tree import (
    BinaryNode,
    TreeInput,
    TreeNode,
    to_tree_node,
)


class Solution:
    def delete_node(self, root: TreeInput, key: int) -> BinaryNode | None:
        """Delete one key and return the resulting root.

        Pass a search tree container to update its root and maintain its
        invariants. Bare TreeNodes are edited in place. Other representations
        yield a linked copy without modifying their source.
        """
        if isinstance(root, BST):
            root.root = _delete(root.root, key)
            return root.root
        if isinstance(root, AvlTree):
            root.delete(key)
            return root.root
        if isinstance(root, RBTree):
            node = root.root
            while node is not None and node.val != key:
                node = node.left if key < node.val else node.right
            if node is not None:
                root.delete(node)
            return root.root
        if isinstance(root, TreeNode) or root is None:
            return _delete(root, key)
        return _delete(to_tree_node(root), key)


def _delete(root: TreeNode | None, key: int) -> TreeNode | None:
    """Promote the left subtree, grafting the right subtree at its maximum."""
    if root is None:
        return None
    if key < root.val:
        root.left = _delete(root.left, key)
    elif key > root.val:
        root.right = _delete(root.right, key)
    elif root.left is None:
        return root.right
    else:
        last = root.left
        while last.right is not None:
            last = last.right
        last.right = root.right
        return root.left
    return root
