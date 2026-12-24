"""
Given a binary search tree (BST),
find the lowest common ancestor (LCA) of two given nodes in the BST.

According to the definition of LCA on Wikipedia:
    “The lowest common ancestor is defined between two
    nodes v and w as the lowest node in T that has both v and w
    as descendants (where we allow a node to be a descendant of itself).”

        _______6______
       /              \
    ___2__          ___8__
   /      \\        /      \
   0      _4       7       9
         /  \
         3   5

For example, the lowest common ancestor (LCA) of nodes 2 and 8 is 6.
Another example is LCA of nodes 2 and 4 is 2,
since a node can be a descendant of itself according to the LCA definition.

The split search and two membership checks take O(h) time for height h and O(1)
extra space.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> lowest_common_ancestor(tree, tree.node(1), tree.node(2)) is tree.root
True
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root


def lowest_common_ancestor(
    root: TreeInput, p: BinaryNode, q: BinaryNode
) -> BinaryNode | None:
    root = tree_root(root)
    while root is not None:
        if p.val > root.val < q.val:
            root = root.right
        elif p.val < root.val > q.val:
            root = root.left
        else:
            if _contains(root, p.val) and _contains(root, q.val):
                return root
            return None
    return None


def _contains(node: BinaryNode | None, key: int) -> bool:
    while node is not None:
        if node.val == key:
            return True
        node = node.left if key < node.val else node.right
    return False
