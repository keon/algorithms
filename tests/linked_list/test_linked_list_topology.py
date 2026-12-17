"""Regressions for shared tails, intersections and irregular cycles."""

from random import Random

import pytest

from algorithms import ListNode
from algorithms.data_structures import (
    DoublyLinkedListNode,
    RandomListNode,
    from_values,
    iter_nodes,
    to_values,
)
from algorithms.heap import merge_k_lists
from algorithms.linked_list import (
    copy_random_pointer_v1,
    copy_random_pointer_v2,
    first_cyclic_node,
    intersection,
    is_cyclic,
    is_palindrome,
    is_palindrome_dict,
    is_palindrome_stack,
    is_sorted,
    kth_to_last,
    merge_two_list,
    merge_two_list_recur,
    partition,
    remove_dups,
    remove_dups_without_set,
    remove_range,
    reverse_list,
    reverse_list_recursive,
    rotate_right,
    swap_pairs,
)


def test_intersection_shared_cycle_and_prefix():
    ring = from_values([1, 1, 1], circular=True)
    left = ListNode(2, ring)
    right = ListNode(2, ring.next)
    assert intersection(left, right) is ring
    assert intersection(right, left) is ring.next
    assert intersection(left, ListNode(1, left)) is left
    assert intersection(left, ListNode(3, ring)) is ring
    assert intersection(ring, ListNode(1)) is None
    assert intersection(ring, from_values([1], circular=True)) is None
    assert first_cyclic_node(left) is ring
    assert is_cyclic(left)


def test_cycle_below_head_rejected_before_rewiring():
    for entry in (1, 2, 4):
        nodes = [ListNode(i) for i in range(5)]
        for i, node in enumerate(nodes):
            node.next = nodes[i + 1] if i < 4 else nodes[entry]
        assert first_cyclic_node(nodes[0]) is nodes[entry]
        for call in (
            to_values,
            is_sorted,
            is_palindrome,
            is_palindrome_stack,
            is_palindrome_dict,
            lambda head: kth_to_last(head, 2),
            reverse_list,
            reverse_list_recursive,
            swap_pairs,
            lambda head: rotate_right(head, 3),
            remove_dups,
            remove_dups_without_set,
            lambda head: partition(head, 3),
            lambda head: remove_range(head, 0, 1),
            lambda head: merge_two_list(ListNode(1), head),
            lambda head: merge_two_list_recur(head, ListNode(2)),
            lambda head: merge_k_lists([ListNode(1), head]),
        ):
            with pytest.raises(ValueError, match="cycle|Cycle"):
                call(nodes[0])
            for i, node in enumerate(nodes):
                assert node.next is (nodes[i + 1] if i < 4 else nodes[entry])
                assert node.val == i


@pytest.mark.parametrize("copy", [copy_random_pointer_v1, copy_random_pointer_v2])
def test_random_link_graph(copy):
    a, b, c, extra = (RandomListNode(label=0) for _ in range(4))
    a.next, b.next, c.next = b, c, b
    a.random, b.random, c.random = c, b, extra
    extra.random = a
    result = copy(a)
    assert result.next.next.next is result.next
    assert result.random is result.next.next
    assert result.next.random is result.next
    assert result.random.random.random is result
    assert (
        len({a, b, c, extra, result, result.next, result.random, result.random.random})
        == 8
    )
    result.random.label = 4
    assert result.random.val == result.random.value == 4
    assert c.label == 0


@pytest.mark.parametrize(
    "merge", [merge_two_list, merge_two_list_recur, lambda a, b: merge_k_lists([a, b])]
)
def test_shared_suffix_with_equal_keys(merge):
    shared = ListNode(2, ListNode(4))
    a = ListNode(1, shared)
    b = ListNode(2, shared)
    assert intersection(a, b) is shared
    expected = [a, b, shared, shared.next]
    head = merge(a, b)
    assert to_values(head) == [1, 2, 2, 4]
    assert [id(node) for node in iter_nodes(head)] == list(map(id, expected))
    assert merge(head, head) is head
    assert not is_cyclic(head)
    ring = from_values([3, 3, 3], circular=True)
    assert merge(ring, ring.next) is ring
    assert to_values(ring) == [3, 3, 3]
    assert first_cyclic_node(ring) is ring


def test_merge_mixed_links():
    a = from_values([1, 3, 7], DoublyLinkedListNode)
    b = from_values([2, 4], circular=True)
    c = from_values([0, 8], RandomListNode)
    c.random = c.next
    head = merge_k_lists([a, None, b, a.next, c])
    assert to_values(head) == [0, 1, 2, 3, 4, 7, 8]
    assert first_cyclic_node(head) is c
    assert a.prev is c and b.next.prev is b
    assert c.random.val == 8 and c.random.next is c


def test_palindrome_restores_links_on_comparison_error():
    class Incomparable:
        def __eq__(self, other):
            raise RuntimeError("incomparable")

    head = from_values(
        [Incomparable() for _ in range(4)], DoublyLinkedListNode, circular=True
    )
    nodes = list(iter_nodes(head))
    with pytest.raises(RuntimeError, match="incomparable"):
        is_palindrome(head)
    for i, node in enumerate(nodes):
        assert node.next is nodes[(i + 1) % len(nodes)]
        assert node.prev is nodes[i - 1]


def test_random_edits_against_python_list():
    rng = Random(182)
    for circular in (False, True):
        for _ in range(30):
            values = [rng.randrange(4) for _ in range(rng.randrange(1, 25))]
            head = from_values(values, DoublyLinkedListNode, circular=circular)
            expected = list(iter_nodes(head))
            for _ in range(25):
                if not expected:
                    break
                op = rng.randrange(4)
                if op == 0:
                    head = reverse_list(head)
                    expected.reverse()
                elif op == 1:
                    head = swap_pairs(head)
                    for i in range(1, len(expected), 2):
                        expected[i - 1], expected[i] = expected[i], expected[i - 1]
                elif op == 2:
                    k = rng.randrange(300)
                    head = rotate_right(head, k)
                    shift = k % len(expected)
                    expected = expected[-shift:] + expected[:-shift]
                else:
                    i = rng.randrange(len(expected) + 1)
                    j = i + rng.randrange(4)
                    head = remove_range(head, i, j)
                    del expected[i : j + 1]
                assert [id(n) for n in iter_nodes(head)] == list(map(id, expected))
                assert is_cyclic(head) == bool(circular and expected)
                for i, node in enumerate(expected):
                    assert node.prev is (expected[i - 1] if i or circular else None)


def test_local_delete_rejects_self_linked_successor():
    from algorithms.linked_list import delete_node

    ring = from_values([1], circular=True)
    head = ListNode(2, ring)
    with pytest.raises(ValueError):
        delete_node(head)
    assert head.val == 2 and head.next is ring and ring.next is ring


def test_unhashable_values_work_with_position_and_runner_methods():
    head = from_values([[1], [2], [1]], DoublyLinkedListNode, circular=True)
    assert is_palindrome_dict(head)
    assert is_palindrome_stack(head)
    assert is_palindrome(head)
    remove_dups_without_set(head)
    assert to_values(head) == [[1], [2]]
    assert head.prev is head.next and head.next.next is head
