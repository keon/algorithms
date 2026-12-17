"""
Merge K Sorted Linked Lists

Merge k sorted linked lists into one sorted linked list using a heap
for efficient minimum extraction.

Reference: https://leetcode.com/problems/merge-k-sorted-lists/

Complexity:
    Time:  O(n log k) where n is total elements and k is number of lists
    Space: O(k) for disjoint chains, O(n + k) for rings or shared tails
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable

from algorithms.data_structures.heap import HeapFactory, heap_pop, heap_push, new_heap
from algorithms.data_structures.linked_list import LegacyListNode
from algorithms.data_structures.linked_list import ListNode as SharedNode
from algorithms.linked_list._links import finish, tail_of


class ListNode(LegacyListNode[int]):
    """Preserve the heap module's identity-based node constructor."""


def merge_k_lists(
    lists: Iterable[SharedNode[int] | None],
    *,
    heap_factory: HeapFactory[tuple[int, int, SharedNode[int]]] = list,
) -> SharedNode[int] | None:
    """Merge k sorted linked lists into a single sorted linked list.

    Args:
        lists: An iterable of sorted linked list heads. Nodes are reused.
        heap_factory: Create empty minimum-first storage for the active heads.

    Returns:
        Head of the merged sorted linked list, or None if all are empty.

    Examples:
        >>> n1 = ListNode(1)
        >>> n2 = ListNode(2)
        >>> result = merge_k_lists([n1, n2])
        >>> result.val
        1
    """
    heap = new_heap(heap_factory)
    heads = list(lists)
    tails = [tail_of(head) for head in heads]
    ends = [tail for tail in tails if tail is not None]
    circular = any(tail.next is not None for tail in ends)
    # Linear chains intersect exactly when their last nodes are identical.
    overlapping = circular or len({id(node) for node in ends}) != len(ends)
    arrivals: Counter[int] = Counter()
    inputs = []
    for index, (head, tail) in enumerate(zip(heads, tails, strict=True)):
        if head is None or tail is None:
            continue
        if tail.next is not None and id(head) in arrivals:
            continue  # Another input already traverses this whole ring.
        inputs.append((index, head))
        if overlapping:
            # Count incoming paths only up to their first shared node.
            # Its outgoing link contributes just once to the next node.
            current = head
            while True:
                arrivals[id(current)] += 1
                if arrivals[id(current)] > 1 or current is tail:
                    break
                assert current.next is not None
                current = current.next

    def enqueue(node: SharedNode[int] | None, index: int) -> None:
        if node is None:
            return
        if overlapping:
            arrivals[id(node)] -= 1
            if arrivals[id(node)]:
                return
        heap_push(heap, (node.val, index, node))

    for index, head in inputs:
        enqueue(head, index)
    sentinel = current = SharedNode(0)
    while heap:
        _, index, node = heap_pop(heap)
        if node is not tails[index]:
            enqueue(node.next, index)
        current.next = node
        current = node
    current.next = None
    return finish(sentinel.next, circular)
