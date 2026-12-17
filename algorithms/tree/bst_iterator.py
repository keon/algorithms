"""Iterate over a search tree in sorted order with a stack of ancestors.

Initialization and storage cost O(h) for height h. Each step takes amortized O(1)
time over the traversal.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> it = BSTIterator(tree)
>>> it.next(), it.next(), it.next(), it.has_next()
(1, 2, 3, False)
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root


class BSTIterator:
    def __init__(self, root: TreeInput) -> None:
        self.stack: list[BinaryNode] = []
        self._push_left(tree_root(root))

    def _push_left(self, node: BinaryNode | None) -> None:
        while node is not None:
            self.stack.append(node)
            node = node.left

    def has_next(self) -> bool:
        return bool(self.stack)

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left(node.right)
        return node.val
