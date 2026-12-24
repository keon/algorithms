"""Delete a key from a binary search tree and return the resulting root.

Deletion in a linked tree or search tree container follows O(h) nodes for
height h. Other representations require an O(n) copy to preserve the source.

>>> from algorithms.data_structures import ArrayTree, to_level_order
>>> tree = ArrayTree([2, 1, 3])
>>> to_level_order(Solution().delete_node(tree, 3))
[2, 1]
>>> to_level_order(tree)
[2, 1, 3]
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
