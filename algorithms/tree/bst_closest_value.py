"""Find the closest value on a binary search path."""

from algorithms.data_structures.tree import TreeInput, tree_root


def closest_value(root: TreeInput, target: float) -> int:
    """Keep the first value on a tie. An empty tree has no closest value."""
    node = tree_root(root)
    if node is None:
        raise ValueError("Cannot find a closest value in an empty tree")
    closest = node.val
    while node is not None:
        if abs(node.val - target) < abs(closest - target):
            closest = node.val
        node = node.left if target < node.val else node.right
    return closest
