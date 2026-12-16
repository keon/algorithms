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
