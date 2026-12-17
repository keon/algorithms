# ===============================================================================
# Validate Binary Search Tree
"""
To check if the given binary tree is a valid binary search
tree (BST), we need to ensure that:
    1. The left subtree of a node contains only nodes with
       keys less than the node's key.
    2. The right subtree of a node contains only nodes with
       keys greater than the node's key.
    3. Both the left and right subtrees must also be binary
       search trees.

Visiting n nodes takes O(n) time and O(h) call stack space for height h.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> validate_bst(tree)
(True, 1, 3)
"""
# ===============================================================================

from algorithms.data_structures.tree import BinaryNode, TreeInput, TreeNode, tree_root


def validate_bst(node: TreeInput) -> tuple[bool, int | None, int | None]:
    """Return strict BST validity and the actual extrema, even for invalid trees."""
    return _validate(tree_root(node))


def _validate(node: BinaryNode | None) -> tuple[bool, int | None, int | None]:
    if node is None:
        return True, None, None

    left_ok, left_min, left_max = _validate(node.left)
    right_ok, right_min, right_max = _validate(node.right)
    valid = (
        left_ok
        and right_ok
        and (left_max is None or left_max < node.val)
        and (right_min is None or node.val < right_min)
    )
    low = min(v for v in (node.val, left_min, right_min) if v is not None)
    high = max(v for v in (node.val, left_max, right_max) if v is not None)
    return valid, low, high


# Example usage
if __name__ == "__main__":
    # Constructing a simple binary tree
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)

    """
          10
         /  \
        5    15
            /  \
           12   20
    """

    # Validate if the constructed tree is a BST
    is_bst, _, _ = validate_bst(root)
    print(f"The tree is a valid BST: {is_bst}")
