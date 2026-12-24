"""Check heap ordering, shape, conversions and payload identity."""

from bisect import insort
from collections import deque
from random import Random

import pytest

from algorithms.compression.huffman_coding import HuffmanCoding
from algorithms.data_structures import (
    BinaryHeap,
    DoublyLinkedListNode,
    EdgeList,
    HeapLike,
    HeapPriorityQueue,
    LinkedHeap,
    ListNode,
    PriorityQueue,
    from_values,
    iter_nodes,
    to_level_order,
)
from algorithms.graph import a_star, dijkstra, prims_minimum_spanning
from algorithms.heap import BinaryHeap as LegacyHeap
from algorithms.heap import get_skyline, k_closest, max_sliding_window, merge_k_lists
from algorithms.matrix.sort_matrix_diagonally import sort_diagonally
from algorithms.sorting import max_heap_sort, min_heap_sort


class CustomHeap:
    """Exercise the minimum-first interface without any native storage fields."""

    def __init__(self):
        self.items = []

    def insert(self, value):
        insort(self.items, value)

    def remove_min(self):
        return self.items.pop(0)

    def peek(self):
        return self.items[0]

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return reversed(self.items)


FACTORIES = (list, BinaryHeap, LinkedHeap, HeapPriorityQueue, PriorityQueue, CustomHeap)


@pytest.mark.parametrize("kind", (BinaryHeap, LinkedHeap))
def test_heap_operations_against_sorted_values(kind):
    rng = Random(730)
    heap = kind()
    assert isinstance(heap, HeapLike)
    expected = []
    for _ in range(400):
        if not expected or rng.randrange(5) < 3:
            value = rng.randrange(-9, 10)
            heap.insert(value)
            insort(expected, value)
        else:
            assert heap.remove_min() == expected.pop(0)
        assert len(heap) == heap.current_size == len(expected)
        assert heap.is_empty() == (not expected)
        if heap:
            assert heap.peek() == expected[0]
        levels = list(heap)
        assert sorted(levels) == expected
        assert all(levels[(i - 1) // 2] <= levels[i] for i in range(1, len(heap)))
        if kind is LinkedHeap:
            assert to_level_order(heap) == levels
        else:
            assert heap.heap == [0, *levels]

    assert [heap.remove_min() for _ in range(len(heap))] == expected
    for method in heap.peek, heap.remove_min:
        with pytest.raises(IndexError):
            method()
    heap.insert(1)
    assert heap.peek() == 1


def test_binary_heap_index_boundaries_and_conversions():
    assert LegacyHeap is BinaryHeap
    data = ["c", "a", "d", "b", "b", "z"]
    array = BinaryHeap(iter(data))
    linked = LinkedHeap(array)
    copied = BinaryHeap(linked)
    assert len(array) == len(linked) == len(copied) == len(data)
    assert array.min_child(3) == 6
    for bad in (-1, 0, 7):
        for method in array.perc_up, array.perc_down, array.min_child:
            with pytest.raises(IndexError):
                method(bad)
    with pytest.raises(IndexError):
        array.min_child(4)
    for heap in copied, linked, array:
        assert [heap.remove_min() for _ in data] == sorted(data)


@pytest.mark.parametrize("kind", FACTORIES)
def test_priority_queue_preserves_payloads_and_fifo_ties(kind):
    a, b, c = object(), object(), object()
    queue = HeapPriorityQueue(iter([a, b, c]), [2, 1, 2], heap_factory=kind)
    assert list(queue) == [b, a, c]
    assert queue.peek() is b
    assert queue.pop() is b
    queue.push(b, 2)
    assert [queue.pop() for _ in range(3)] == [a, c, b]
    assert queue.is_empty()


@pytest.mark.parametrize("kind", FACTORIES)
def test_k_closest_one_pass_and_distance_ties(kind):
    first = [1, 3]
    points = [(2, 2), (1, 1), first, (1, 3), (-1, 2), (9, 9)]
    keys = dict(origin=(1, 2), heap_factory=kind)
    result = k_closest(iter(points), 2, **keys)
    assert sorted(map(tuple, result)) == [(1, 3), (2, 2)]
    assert any(p is first for p in result)
    assert sorted(map(id, k_closest(iter(points), 9, **keys))) == sorted(
        map(id, points)
    )
    source = iter(points)
    assert k_closest(source, 0, **keys) == []
    assert next(source) is points[0]
    assert k_closest([], 4, **keys) == []
    assert k_closest([(0, 0)], 10**30, **keys) == [(0, 0)]
    with pytest.raises(ValueError):
        k_closest(points, -1, **keys)


@pytest.mark.parametrize("kind", FACTORIES)
def test_merge_reuses_shared_nodes_and_handles_rings(kind):
    common = ListNode(2, ListNode(5))
    a = ListNode(1, common)
    b = ListNode(2, common)
    result = merge_k_lists(iter([a, None, b, common]), heap_factory=kind)
    nodes = list(iter_nodes(result))
    assert [n.val for n in nodes] == [1, 2, 2, 5]
    assert nodes[0] is a and nodes[1] is b and nodes[2] is common
    ring = from_values([1, 2, 3], DoublyLinkedListNode, circular=True)
    other = from_values([1, 2], DoublyLinkedListNode)
    merged = merge_k_lists([ring, ring, other], heap_factory=kind)
    nodes = list(iter_nodes(merged))
    assert [n.val for n in nodes] == [1, 1, 2, 2, 3]
    assert nodes[-1].next is merged
    assert all(node.prev is nodes[i - 1] for i, node in enumerate(nodes))
    assert merge_k_lists([None], heap_factory=kind) is None


@pytest.mark.parametrize("kind", FACTORIES)
def test_skyline_groups_and_expires_events(kind):
    buildings = [(5, 8, 3), (1, 6, 4), (3, 6, 5), (6, 9, 5), (12, 15, 2)]
    data = buildings + [(5, 5, 12), (9, 12, 0), (1, 6, 4), (2, 3, 1)]
    assert get_skyline(iter(data), heap_factory=kind) == [
        [1, 4],
        [3, 5],
        [9, 0],
        [12, 2],
        [15, 0],
    ]
    assert get_skyline([(-5, -3, 4), (-3, -1, 1)], heap_factory=kind) == [
        [-5, 4],
        [-3, 1],
        [-1, 0],
    ]
    assert get_skyline([], heap_factory=kind) == []
    for invalid in [(4, 2, 1), (2, 4, -1)]:
        with pytest.raises(ValueError):
            get_skyline([invalid], heap_factory=kind)


@pytest.mark.parametrize("kind", FACTORIES)
def test_sliding_window_reclaims_buried_entries(kind):
    values = [*range(80), *range(80, -10, -1), -3, -3, -5, 9]
    for k in (1, 4, 23, len(values), len(values) + 1):
        storage = []

        def factory(storage=storage):
            storage.append(kind())
            return storage[-1]

        expected = [max(values[i : i + k]) for i in range(len(values) - k + 1)]
        assert max_sliding_window(iter(values), k, heap_factory=factory) == expected
        assert all(len(heap) <= 2 * k for heap in storage)
    with pytest.raises(ValueError):
        max_sliding_window([], 0, heap_factory=kind)
    with pytest.raises(ValueError):
        max_sliding_window([2], 1, queue_factory=deque, heap_factory=kind)


def test_invalid_storage_rejected_before_rewiring():
    source = ListNode(1, ListNode(4))
    occupied = BinaryHeap([9])
    with pytest.raises(ValueError):
        merge_k_lists([source, ListNode(2)], heap_factory=lambda: occupied)
    assert list(occupied) == [9] and source.next.val == 4
    with pytest.raises(TypeError):
        get_skyline([(1, 2, 3)], heap_factory=deque)


@pytest.mark.parametrize("kind", (None, *FACTORIES))
@pytest.mark.parametrize("sort", (min_heap_sort, max_heap_sort))
def test_heap_sort_mutation_and_streams(kind, sort):
    for data in ([], [2], [-5, 3, 0, -5, -4], list(range(99, -1, -1))):
        expected = sorted(data)
        source = LinkedHeap(data)
        before = list(source)
        assert sort(iter(data), heap_factory=kind) == expected
        assert sort(source, heap_factory=kind) == expected
        assert list(source) == before
        assert sort(data, heap_factory=kind) is data
        assert data == expected


@pytest.mark.parametrize("sort", (min_heap_sort, max_heap_sort))
def test_heap_sort_builds_once(sort):
    class Counted(int):
        comparisons = 0

        def __lt__(self, other):
            Counted.comparisons += 1
            return super().__lt__(other)

        def __gt__(self, other):
            Counted.comparisons += 1
            return super().__gt__(other)

    n = 512
    assert sort(list(map(Counted, range(n)))) == list(range(n))
    assert Counted.comparisons <= 3 * n * n.bit_length()


@pytest.mark.parametrize("kind", FACTORIES)
def test_sort_all_matrix_diagonals(kind):
    for m, n in [(0, 0), (1, 4), (4, 0), (5, 2), (2, 5), (4, 4)]:
        matrix = [[-i * n - j for j in range(n)] for i in range(m)]
        before = [row.copy() for row in matrix]
        assert sort_diagonally(matrix, heap_factory=kind) is matrix
        for offset in range(1 - m, n):
            indices = [(i, i + offset) for i in range(m) if 0 <= i + offset < n]
            assert [matrix[i][j] for i, j in indices] == sorted(
                before[i][j] for i, j in indices
            )
    ragged = [[2, 7], [1], [0, 1]]
    with pytest.raises(ValueError):
        sort_diagonally(ragged, heap_factory=kind)
    assert ragged == [[2, 7], [1], [0, 1]]


@pytest.mark.parametrize("kind", FACTORIES)
def test_graph_search_with_equal_costs_and_incomparable_labels(kind):
    edges = EdgeList(
        [("s", 1, 1), ("s", "a", 1), ("s", "t", 8), (1, "t", 2), ("a", "t", 5)],
        directed=False,
    )
    for graph in edges, edges.to_adjacency_list(), edges.to_adjacency_matrix():
        assert dijkstra(graph, "s", "t", heap_factory=kind) == (3, ["s", 1, "t"])
        assert a_star(graph, "s", "t", lambda _: 0, heap_factory=kind) == (
            ["s", 1, "t"],
            3,
        )
        assert prims_minimum_spanning(graph, heap_factory=kind) == 4

    edges.add_vertex("isolated")
    assert dijkstra(edges, "s", "isolated", heap_factory=kind) == (float("inf"), [])
    with pytest.raises(ValueError, match="connected"):
        prims_minimum_spanning(edges, heap_factory=kind)


@pytest.mark.parametrize("data", [b"", b"a" * 15, b"ababcc", bytes(range(256))])
def test_huffman_same_codes_across_storage(tmp_path, data):
    source, encoded, restored = (tmp_path / name for name in ("in", "encoded", "out"))
    source.write_bytes(data)
    outputs = set()
    for kind in FACTORIES:
        HuffmanCoding.encode_file(source, encoded, heap_factory=kind)
        outputs.add(encoded.read_bytes())
        HuffmanCoding.decode_file(encoded, restored)
        assert restored.read_bytes() == data
    assert len(outputs) == 1


def test_huffman_invalid_storage_leaves_output_untouched(tmp_path):
    source, encoded = tmp_path / "raw", tmp_path / "out"
    source.write_bytes(b"content")
    encoded.write_bytes(b"saved")
    with pytest.raises(ValueError):
        HuffmanCoding.encode_file(source, encoded, heap_factory=lambda: [2])
    assert encoded.read_bytes() == b"saved"
