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
