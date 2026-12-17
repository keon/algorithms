"""Binary trees with children addressed by array position or integer ID.

Construction uses O(n) time and space for n supplied positions or vertices. Each
child lookup takes O(1) time on average.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field

from .conversions import to_level_order
from .protocols import BinaryNode, TreeInput, tree_root


@dataclass(frozen=True, eq=False, slots=True)
class _IndexedNode:
    """Keep one stable handle per vertex, even when values repeat."""

    val: int
    _nodes: Sequence[_IndexedNode | None] | Mapping[int, _IndexedNode] = field(
        repr=False
    )
    _left: int | None
    _right: int | None

    @property
    def left(self) -> _IndexedNode | None:
        return None if self._left is None else self._nodes[self._left]

    @property
    def right(self) -> _IndexedNode | None:
        return None if self._right is None else self._nodes[self._right]


class ArrayTree:
    """A compact level-order array. Only present parents consume child slots.

    >>> tree = ArrayTree([0, None, 2, 1])
    >>> tree.root.right.left is tree.node(3)
    True
    """

    def __init__(
        self, values: Iterable[int | None] = (), *, heap_indexed: bool = False
    ) -> None:
        """Use heap_indexed for children at 2*i+1 and 2*i+2, including gaps."""
        slots = list(values)
        self._nodes: list[_IndexedNode | None] = []
        child = 1
        for i, value in enumerate(slots):
            if value is None:
                self._nodes.append(None)
                continue
            if heap_indexed:
                if i and slots[(i - 1) // 2] is None:
                    raise ValueError("A heap-indexed value has no parent")
                child = 2 * i + 1
            elif i >= child:
                raise ValueError("A level-order value has no parent")
            left = child if child < len(slots) else None
            right = child + 1 if child + 1 < len(slots) else None
            self._nodes.append(_IndexedNode(value, self._nodes, left, right))
            child += 2

    @property
    def root(self) -> BinaryNode | None:
        return self._nodes[0] if self._nodes else None

    def node(self, index: int) -> BinaryNode | None:
        """Look up a slot in the supplied array, including gaps."""
        return self._nodes[index]

    @classmethod
    def from_tree(cls, tree: TreeInput) -> ArrayTree:
        return cls(to_level_order(tree))


class AdjacencyTree:
    """Map integer IDs to (value, left ID, right ID). None marks a missing child.

    >>> tree = AdjacencyTree(10, {10: (0, None, 8), 8: (0, None, None)})
    >>> tree.root.right is tree.node(8)
    True
    """

    def __init__(
        self,
        root_id: int | None,
        nodes: Mapping[int, tuple[int, int | None, int | None]],
    ) -> None:
        self._nodes: dict[int, _IndexedNode] = {}
        self._root_id = root_id
        pending = [] if root_id is None else [root_id]
        while pending:
            key = pending.pop()
            if key in self._nodes:
                raise ValueError("Cycle or shared child in binary tree")
            if key not in nodes:
                raise ValueError(f"Unknown node ID {key}")
            value, left, right = nodes[key]
            self._nodes[key] = _IndexedNode(value, self._nodes, left, right)
            if left is not None:
                pending.append(left)
            if right is not None:
                pending.append(right)
        if len(self._nodes) != len(nodes):
            raise ValueError("Unreachable nodes in binary tree")

    @property
    def root(self) -> BinaryNode | None:
        return None if self._root_id is None else self.node(self._root_id)

    def node(self, key: int) -> BinaryNode:
        """Look up a node by ID, independent of its stored value."""
        return self._nodes[key]

    @classmethod
    def from_tree(cls, tree: TreeInput) -> AdjacencyTree:
        """Assign consecutive IDs in breadth-first order, starting at zero."""
        root = tree_root(tree)
        if root is None:
            return cls(None, {})
        nodes: dict[int, tuple[int, int | None, int | None]] = {}
        queue = deque([root])
        next_id = 1
        while queue:
            node = queue.popleft()
            left = right = None
            if node.left is not None:
                left = next_id
                next_id += 1
                queue.append(node.left)
            if node.right is not None:
                right = next_id
                next_id += 1
                queue.append(node.right)
            nodes[len(nodes)] = (node.val, left, right)
        return cls(0, nodes)
