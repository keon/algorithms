"""Copy binary trees into linked nodes or compact level-order arrays.

Both conversions take O(n) time and O(n) space including the result.
"""

from collections import deque

from .nodes import TreeNode
from .protocols import TreeInput, tree_root


def to_tree_node(tree: TreeInput) -> TreeNode | None:
    """Make an independent, mutable linked copy without search-tree metadata."""
    root = tree_root(tree)
    if root is None:
        return None
    copy = TreeNode(root.val)
    pending = [(root, copy)]
    while pending:
        node, target = pending.pop()
        if node.left is not None:
            target.left = TreeNode(node.left.val)
            pending.append((node.left, target.left))
        if node.right is not None:
            target.right = TreeNode(node.right.val)
            pending.append((node.right, target.right))
    return copy


def to_level_order(tree: TreeInput) -> list[int | None]:
    """Encode each nonempty parent’s two child slots, trimming trailing gaps.

    >>> from algorithms.data_structures import ArrayTree, to_level_order
    >>> to_level_order(to_tree_node(ArrayTree([1, None, 2, 3])))
    [1, None, 2, 3]
    """
    values: list[int | None] = []
    queue = deque([tree_root(tree)])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
        else:
            values.append(node.val)
            queue.extend((node.left, node.right))
    while values and values[-1] is None:
        values.pop()
    return values
