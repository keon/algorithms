"""
Delete Node in a Linked List

Given only access to a node (not the tail) in a singly linked list, delete
that node by copying the next node's value and skipping over it.

Reference: https://leetcode.com/problems/delete-node-in-a-linked-list/

Complexity:
    Time:  O(1)
    Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

from algorithms.data_structures.linked_list import ListNode, link
from algorithms.data_structures.linked_list import Node as Node

from ._links import detach

T = TypeVar("T")


def delete_node(node: ListNode[T] | None) -> None:
    """Delete the given node from a singly linked list in-place.

    The node must not be the tail node. The deletion is performed by copying
    the value from the next node and then skipping the next node.

    Args:
        node: The node to delete (must not be None or the tail).

    Raises:
        ValueError: If there is no distinct successor to remove.

    Examples:
        >>> head = Node(1); head.next = Node(2); head.next.next = Node(3)
        >>> delete_node(head.next)
        >>> head.next.val
        3
    """
    if node is None or node.next is None or node.next is node:
        raise ValueError("Deletion requires a distinct successor")
    removed = node.next
    if removed.next is removed:
        raise ValueError("Cannot detach a self-linked successor")
    node.val = removed.val
    link(node, removed.next)
    detach(removed)
