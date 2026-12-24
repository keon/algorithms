"""Find the smallest key above the target, or return None if none exists.

Walking one path takes O(h) time for height h and O(1) extra space.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> successor(tree, tree.root).val
3
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root


def successor(root: TreeInput, node: BinaryNode) -> BinaryNode | None:
    root = tree_root(root)
    succ = None
    while root is not None:
        if node.val < root.val:
            succ = root
            root = root.left
        else:
            root = root.right
    return succ
