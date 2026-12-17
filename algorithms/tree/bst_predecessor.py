"""Find the largest key below the target, or return None if none exists.

Walking one path takes O(h) time for height h and O(1) extra space.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> predecessor(tree, tree.root).val
1
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root


def predecessor(root: TreeInput, node: BinaryNode) -> BinaryNode | None:
    root = tree_root(root)
    pred = None
    while root is not None:
        if node.val > root.val:
            pred = root
            root = root.right
        else:
            root = root.left
    return pred
