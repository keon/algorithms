"""Clone nodes and their next and random pointers by identity in O(n) space."""

from __future__ import annotations

from collections import deque
from typing import TypeVar

from algorithms.data_structures.linked_list import LinkedListNodeLike
from algorithms.data_structures.linked_list import RandomListNode as RandomListNode

T = TypeVar("T")


def _random(node: LinkedListNodeLike[T]) -> LinkedListNodeLike[T] | None:
    """Plain nodes have no random pointer."""
    target: LinkedListNodeLike[T] | None = getattr(node, "random", None)
    return target


def copy_random_pointer_v1(
    head: LinkedListNodeLike[T] | None,
) -> RandomListNode[T] | None:
    """Allocate all reachable nodes before connecting the copied links.

    >>> node = RandomListNode(1)
    >>> node.random = node
    >>> copied = copy_random_pointer_v1(node)
    >>> copied.label == 1 and copied.random is copied
    True
    """
    if head is None:
        return None
    # Dataclass nodes may be unhashable and equal-valued nodes can be distinct.
    copies: dict[int, RandomListNode[T]] = {}
    originals = []
    pending = [head]
    while pending:
        node = pending.pop()
        if id(node) in copies:
            continue
        copies[id(node)] = RandomListNode(node.val)
        originals.append(node)
        for target in (node.next, _random(node)):
            if target is not None:
                pending.append(target)
    for node in originals:
        clone = copies[id(node)]
        clone.next = copies.get(id(node.next))
        clone.random = copies.get(id(_random(node)))
    return copies[id(head)]


def copy_random_pointer_v2(
    head: LinkedListNodeLike[T] | None,
) -> RandomListNode[T] | None:
    """Build links as targets are discovered in breadth-first order.

    >>> node = RandomListNode(1)
    >>> node.random = node
    >>> copied = copy_random_pointer_v2(node)
    >>> copied.label == 1 and copied.random is copied
    True
    """
    copies: dict[int, RandomListNode[T]] = {}
    queue: deque[LinkedListNodeLike[T]] = deque()

    def discover(node: LinkedListNodeLike[T] | None) -> RandomListNode[T] | None:
        if node is None:
            return None
        if id(node) not in copies:
            copies[id(node)] = RandomListNode(node.val)
            queue.append(node)
        return copies[id(node)]

    result = discover(head)
    while queue:
        node = queue.popleft()
        clone = copies[id(node)]
        clone.next = discover(node.next)
        clone.random = discover(_random(node))
    return result
