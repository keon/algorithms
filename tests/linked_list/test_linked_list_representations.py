"""Check values, node identity and both directions after every operation."""

from dataclasses import dataclass

import pytest

from algorithms import ListNode
from algorithms.data_structures import (
    DoublyLinkedListNode,
    LinkedListNodeLike,
    QueueNode,
    RandomListNode,
    SinglyLinkedListNode,
    StackNode,
    from_values,
    iter_nodes,
    to_doubly_linked,
    to_singly_linked,
    to_values,
)
from algorithms.heap import ListNode as HeapNode
from algorithms.heap import merge_k_lists
from algorithms.linked_list import (
    add_two_numbers,
    convert_to_list,
    convert_to_str,
    copy_random_pointer_v1,
    copy_random_pointer_v2,
    delete_node,
    first_cyclic_node,
    intersection,
    is_cyclic,
    is_palindrome,
    is_palindrome_dict,
    is_palindrome_stack,
    is_sorted,
    kth_to_last,
    kth_to_last_dict,
    kth_to_last_eval,
    merge_two_list,
    merge_two_list_recur,
    partition,
    remove_dups,
    remove_dups_without_set,
    remove_dups_wothout_set,
    remove_range,
    reverse_list,
    reverse_list_recursive,
    rotate_right,
    swap_pairs,
)
from algorithms.linked_list.intersection import Node as OptionalNode
from algorithms.linked_list.merge_two_list import Node as LegacyNode
from algorithms.linked_list.partition import Node as PartitionNode


@dataclass
class ForeignNode:
    val: int
    next: "ForeignNode | None" = None
    prev: "ForeignNode | None" = None

    def __bool__(self):
        return False


KINDS = (
    ListNode,
    SinglyLinkedListNode,
    DoublyLinkedListNode,
    RandomListNode,
    HeapNode,
    LegacyNode,
    OptionalNode,
    PartitionNode,
    QueueNode,
    StackNode,
    ForeignNode,
)


@pytest.fixture(params=KINDS, ids=lambda kind: f"{kind.__module__}.{kind.__name__}")
def kind(request):
    return request.param


@pytest.fixture(params=[False, True], ids=["chain", "ring"])
def circular(request):
    return request.param


def check_links(head, nodes, circular):
    """Bound the walk by the expected length, independent of package traversal."""
    current = head
    for i, node in enumerate(nodes):
        assert current is node
        if hasattr(node, "prev"):
            expected = nodes[i - 1] if i or circular else None
            assert node.prev is expected
        current = current.next
    assert current is (head if circular else None)
    assert is_cyclic(head) is bool(circular and nodes)
    assert first_cyclic_node(head) is (head if circular else None)


def test_conversions(kind, circular):
    values = [0, 1, 0, -2]
    head = from_values(values, kind, circular=circular)
    nodes = list(iter_nodes(head))
    check_links(head, nodes, circular)
    assert isinstance(head, LinkedListNodeLike)
    assert to_values(head) == values
    for convert, expected in (
        (to_doubly_linked, DoublyLinkedListNode),
        (to_singly_linked, SinglyLinkedListNode),
    ):
        copy = convert(head)
        copied = list(iter_nodes(copy))
        check_links(copy, copied, circular)
        assert all(isinstance(node, expected) for node in copied)
        assert not {id(node) for node in copied}.intersection(map(id, nodes))
        assert to_values(copy) == values
        copy.val = 10
        assert head.val == 0
    check_links(head, nodes, circular)


def test_reordering(kind, circular):
    head = from_values(range(5), kind, circular=circular)
    nodes = list(iter_nodes(head))
    if kind is RandomListNode:
        for node in nodes:
            node.random = nodes[1]
    head = reverse_list(head)
    check_links(head, nodes[::-1], circular)
    head = reverse_list_recursive(head)
    check_links(head, nodes, circular)
    head = rotate_right(head, 12)
    check_links(head, nodes[-2:] + nodes[:-2], circular)
    head = rotate_right(head, 3)
    check_links(head, nodes, circular)
    head = swap_pairs(head)
    check_links(head, [nodes[i] for i in [1, 0, 3, 2, 4]], circular)
    assert [node.val for node in nodes] == list(range(5))
    if kind is RandomListNode:
        assert all(node.random is nodes[1] for node in nodes)


def test_in_place_edits(kind, circular):
    head = from_values([3, 5, 1, 4, 2], kind, circular=circular)
    nodes = list(iter_nodes(head))
    assert partition(head, 3) is None
    assert sorted(to_values(head)[:2]) == [1, 2]
    assert sorted(to_values(head)[2:]) == [3, 4, 5]
    check_links(head, nodes, circular)
    old_values = to_values(head)
    delete_node(nodes[1])
    assert to_values(head) == old_values[:1] + old_values[2:]
    check_links(head, [nodes[i] for i in (0, 1, 3, 4)], circular)
    assert nodes[2].next is None and getattr(nodes[2], "prev", None) is None
    head = remove_range(head, 1, 2)
    check_links(head, [nodes[0], nodes[4]], circular)
    head = remove_range(head, 0, 0)
    check_links(head, [nodes[4]], circular)
    assert remove_range(head, 0, 10**10) is None


def test_duplicate_removal(kind, circular):
    assert remove_dups_wothout_set is remove_dups_without_set
    for remove in (remove_dups, remove_dups_without_set):
        head = from_values([0, 0, 1, 2, 0, 1], kind, circular=circular)
        nodes = list(iter_nodes(head))
        remove(head)
        check_links(head, [nodes[i] for i in [0, 2, 3]], circular)
        for i in (1, 4, 5):
            assert nodes[i].next is None and getattr(nodes[i], "prev", None) is None


def test_read_queries_preserve_identity(kind, circular):
    for values in ([0], [1, 2, 3], [0, 1, 0], [2, 2, 2, 2], [3, 2, 2, 1]):
        head = from_values(values, kind, circular=circular)
        nodes = list(iter_nodes(head))
        assert is_sorted(head) == (values == sorted(values))
        for check in (is_palindrome, is_palindrome_dict, is_palindrome_stack):
            assert check(head) == (values == values[::-1])
            check_links(head, nodes, circular)
        for kth in (kth_to_last, kth_to_last_dict, kth_to_last_eval):
            for i in range(1, len(values) + 1):
                assert kth(head, i) is nodes[-i]
            assert kth(head, 0) is False
        check_links(head, nodes, circular)


def test_sorted_merges(kind, circular):
    for merge in (
        merge_two_list,
        merge_two_list_recur,
        lambda a, b: merge_k_lists([a, None, b]),
    ):
        a = from_values([0, 2, 3], kind, circular=circular)
        b = from_values([1, 2, 4], kind, circular=circular)
        left, right = list(iter_nodes(a)), list(iter_nodes(b))
        expected = sorted(left + right, key=lambda n: n.val)
        head = merge(a, b)
        check_links(head, expected, circular)
        assert to_values(head) == [0, 1, 2, 2, 3, 4]


def test_addition_and_copying(kind, circular):
    a = from_values([9, 9], kind, circular=circular)
    b = from_values([1], kind, circular=circular)
    assert convert_to_str(add_two_numbers(a, b)) == "001"
    assert convert_to_str(a) == "99"
    assert is_cyclic(a) is circular
    for copy in (copy_random_pointer_v1, copy_random_pointer_v2):
        result = copy(a)
        assert to_values(result) == [9, 9]
        assert result is not a and result.next is not a.next
        assert result.random is result.next.random is None
        assert is_cyclic(result) is circular


def test_single_node(kind, circular):
    head = from_values([0], kind, circular=circular)
    for op in (
        reverse_list,
        reverse_list_recursive,
        swap_pairs,
        remove_dups,
        remove_dups_without_set,
    ):
        op(head)
        check_links(head, [head], circular)
    with pytest.raises(ValueError):
        delete_node(head)
    check_links(head, [head], circular)


def test_empty_and_bounds():
    assert from_values([], circular=True) is None
    assert to_singly_linked(None) is to_doubly_linked(None) is None
    assert to_values(None) == []
    assert convert_to_str(add_two_numbers(None, None)) == "0"
    assert convert_to_str(convert_to_list(0)) == "0"
    assert convert_to_list(-1) is None
    assert copy_random_pointer_v1(None) is copy_random_pointer_v2(None) is None
    assert merge_k_lists([]) is merge_two_list(None, None) is None
    assert first_cyclic_node(None) is intersection(None, None) is None
    with pytest.raises(ValueError):
        add_two_numbers(ListNode(10), None)
    for bounds in [(-1, 0), (3, 2)]:
        with pytest.raises(ValueError):
            remove_range(ListNode(1), *bounds)
    with pytest.raises(IndexError):
        kth_to_last(ListNode(1), 2)
    for kth in (kth_to_last_eval, kth_to_last_dict):
        assert kth(ListNode(1), 2) is False
