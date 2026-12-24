"""Boundaries for algorithms that rewire one finite chain or a whole ring."""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode, iter_nodes, link

T = TypeVar("T")


def measure(head: ListNode[T] | None) -> tuple[int, ListNode[T] | None]:
    """Validate the shape before writing any links, counting one lap at most."""
    length = 0
    tail = None
    for node in iter_nodes(head):
        length += 1
        tail = node
    return length, tail


def tail_of(head: ListNode[T] | None) -> ListNode[T] | None:
    return measure(head)[1]


def open_ring(tail: ListNode[T] | None) -> bool:
    """Cut a validated ring at its tail for a linear algorithm."""
    if tail is None or tail.next is None:
        return False
    tail.next = None
    return True


def finish(head: ListNode[T] | None, circular: bool) -> ListNode[T] | None:
    """Rebuild backward links in the new order and restore the ring if needed."""
    previous = None
    current = head
    while current is not None:
        if hasattr(current, "prev"):
            current.prev = previous
        previous, current = current, current.next
    if circular:
        link(previous, head)
    return head


def detach(node: ListNode[T]) -> None:
    """Clear both list links of a removed node. Random pointers are independent."""
    node.next = None
    link(None, node)
