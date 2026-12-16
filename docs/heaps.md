# Heap representations

Use `heap_factory` to choose working storage independently of the input. The
factory takes no arguments and returns an empty min-heap. Each call must
return fresh storage. The algorithms that need the largest value first use
negated numeric priorities. The values returned to the caller keep their
original signs.

| Factory | Storage | Insert | Remove minimum | Iteration |
|---|---|---|---|---|
| `list` | Zero-based Python `heapq` array | O(log n) | O(log n) | Level order |
| `BinaryHeap` | One-based array | O(log n) | O(log n) | Level order, sentinel omitted |
| `LinkedHeap` | Complete tree of `HeapNode` objects | O(log n) | O(log n) | Level order |
| `HeapPriorityQueue` | Binary heap with an insertion counter by default | O(log n) | O(log n) | Removal order |
| `PriorityQueue` | Sorted array | O(n) | O(1) | Removal order |

Every listed representation supports O(1) access to the minimum. Bounds
in the algorithm descriptions assume binary heaps. Choosing `PriorityQueue`
can make a sequence of n insertions quadratic. Iterating `HeapPriorityQueue`
sorts a copy in O(n log n) time.

## Constructing and copying heaps

`BinaryHeap(values)` uses bottom-up heap construction in O(n) time.
`LinkedHeap(values)` inserts one value at a time in O(n log n) time.
Both accept iterables, including other heaps. They preserve duplicates
and share the values while creating independent storage. Iteration visits
parents before their children. Only the root is guaranteed to be minimal.

```python
from algorithms.data_structures import BinaryHeap, LinkedHeap, to_level_order

array = BinaryHeap([7, 2, 4, 2])
linked = LinkedHeap(array)
assert linked.peek() == 2
assert to_level_order(linked) == list(linked)
assert [linked.remove_min() for _ in range(len(linked))] == [2, 2, 4, 7]
assert len(array) == 4
```

Pass the `BinaryHeap` object itself when copying. Its legacy `.heap` field
includes a zero sentinel at index zero. The methods `peek()` and
`remove_min()` raise `IndexError` on empty heaps. Use `len(heap)` or
`heap.is_empty()` to check first. Integer-valued linked heaps also support
read-only binary tree queries. Use heap operations for edits so the shape
and ordering stay valid.

Custom `HeapLike` objects implement `insert(value)`, `remove_min()`, `peek()`,
`len` and non-consuming iteration over all entries. Keep duplicate entries
and compare keys with `<`. A factory returning populated storage raises
`ValueError` before the algorithm inserts anything. When using priority
queues as factories, the complete entry is the priority. To assign a
separate priority to a payload, use the queue's `push(item, priority)`.

## Algorithm guide

```python
from algorithms.data_structures import BinaryHeap, LinkedHeap
from algorithms.heap import get_skyline, max_sliding_window
from algorithms.sorting import min_heap_sort

assert get_skyline([(2, 5, 4), (0, 2, 4)], heap_factory=LinkedHeap) == [
    [0, 4], [5, 0]
]
assert max_sliding_window(iter([3, 1, 6]), 2, heap_factory=BinaryHeap) == [3, 6]
values = [2, -1, 2]
assert min_heap_sort(values, heap_factory=list) is values
assert values == [-1, 2, 2]
```

| Operation | Ordering and input behavior |
|---|---|
| `k_closest` | Read points once and keep at most k. At equal distances, larger (x, y) coordinates win, then earlier copies. The same points are selected across representations. Result order follows heap iteration and can vary. Zero selects nothing, negative k raises `ValueError`. |
| `merge_k_lists` | Read an iterable of sorted heads and reuse the nodes. Source index resolves equal keys. Shared tails appear once. Preserve backward links and close the result if any input is circular. |
| `get_skyline` | Read (left, right, height) triples in any order. Group all changes at each coordinate. Ignore zero area and reject negative dimensions. |
| `algorithms.heap.max_sliding_window` | Default to the O(n) monotonic deque. Choose `heap_factory` for O(n log(k + 1)) binary heap work and O(k) storage. Periodically discard expired entries buried under the root. Pass at most one of `heap_factory` and `queue_factory`. |
| `min_heap_sort` | Extract the smallest value first. Sort lists in place and copy other iterables. Default in-place heap construction uses O(1) auxiliary space. Separate heap storage uses O(n). |
| `max_heap_sort` | Extract the largest value first, filling from the end. The result is ascending and follows the same mutation and space rules as `min_heap_sort`. |
| `sort_diagonally` | Use a fresh heap for each nontrivial diagonal. Update rectangular matrices in place. Empty matrices are valid. Ragged input raises `ValueError` before edits. |
| `dijkstra` | Pop the lowest distance and skip stale entries. Equal costs never require comparing vertex labels. |
| `a_star` | Pop the lowest estimated cost, using insertion order for ties. Preserve the supplied heuristic and graph representation. |
| `prims_minimum_spanning` | Select the cheapest edge to an unvisited vertex. Disconnected graphs raise `ValueError`. |
| `HuffmanCoding.encode_file` | Merge the two lowest frequencies, breaking ties by creation order. Tied frequencies may yield different bytes from earlier versions. The tree is stored in the file, so decoding needs no heap selection. |
| `HeapPriorityQueue` | Choose storage for the queue's own entries. Equal priorities remain FIFO, including when payloads cannot be compared. |

The default factory is `list` except for the two in-place sorts and the
deque-based sliding window. The [queue version](stacks_and_queues.md)
of the sliding window continues to use double-ended storage.
