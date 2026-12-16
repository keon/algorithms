"""Convert a binary tree into an inorder doubly linked list in O(n) time."""

from algorithms.data_structures.tree import TreeInput, TreeNode, to_tree_node


def bin_tree_to_list(root: TreeInput) -> TreeNode | None:
    """Link nodes in inorder, sorted when the input is a BST.

    A bare TreeNode is rewired in place. For a container or read-only node
    the list owns a copy, so the original tree remains usable.

    >>> bin_tree_to_list(None) is None
    True
    """
    node = root if isinstance(root, TreeNode) else to_tree_node(root)
    stack: list[TreeNode] = []
    head = previous = None
    while node is not None or stack:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        node.left = previous
        if previous is None:
            head = node
        else:
            previous.right = node
        previous = node
        node = node.right
    return head
