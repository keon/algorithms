"""Iterate over a search tree in sorted order with a stack of ancestors."""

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
