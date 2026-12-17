# Stack and queue inputs

Use `algorithms.data_structures` to choose storage. Operations live in
`algorithms.stack` and `algorithms.queue`. The original container imports
from those packages still work.

## Stacks

A list or `collections.deque` holds the **top on the right**. An
`ArrayStack`, `LinkedListStack` or `OrderedStack` iterates **top first**.
Use `stack_values` for a bottom-to-top list regardless of storage. Both
`ArrayStack.from_stack` and `LinkedListStack.from_stack` preserve pop order
and copy the container without cloning its values.

```python
from algorithms.data_structures import ArrayStack, LinkedListStack, stack_values
from algorithms.stack import first_switch_pairs, is_sorted

source = ArrayStack.from_stack([1, 2, 3])
copy = LinkedListStack.from_stack(source)
assert list(source) == [3, 2, 1]
assert is_sorted(source)
assert first_switch_pairs(copy) is copy
assert stack_values(copy) == [2, 1, 3]
assert stack_values(source) == [1, 2, 3]
```

Custom `StackLike` containers implement `push`, `pop`, `peek`, `len` and
non-consuming top-first iteration. Use an ordinary last-in, first-out stack
when the push order matters. The two priority queues use different removal
rules and cannot serve as stacks.

| Operation | Order and mutation |
|---|---|
| `is_sorted` | Check nondecreasing order from bottom to top. Both true and false results leave the input untouched. |
| `first_is_consecutive`, `second_is_consecutive` | Each value must increase by one from bottom to top. Both work on read-only sequences too. |
| `remove_min` | Remove every copy of the minimum in place. The remaining values keep their order. |
| `first_stutter`, `second_stutter` | Duplicate each value in place. A bounded deque without enough room raises `ValueError` before any values are removed. |
| `first_switch_pairs`, `second_switch_pairs` | Swap adjacent pairs from the bottom. An odd top item stays put. Ordinary stacks change in place. An `OrderedStack` yields an independent `ArrayStack` because a swap can break sorted order. |
| `OrderedStack` | Keep the largest integer on top. `size()` and `len` agree. The constructor accepts a `stack_factory` for its backing storage. |
| `is_valid` | Accept properly nested bracket strings. Unexpected characters fail validation. |
| `simplify_path` | Resolve an absolute Unix-style path, keeping the original order of surviving components. |
| `length_longest_path` | Track parent directory lengths. Only leading tabs set depth. |

For the three string functions and `OrderedStack`, pass `stack_factory=list`,
`deque`, `ArrayStack`, `LinkedListStack` or another callable returning a fresh,
empty, unbounded LIFO stack. The default is `list`.

## Queues

`ArrayQueue` uses a resizable circular array. `LinkedListQueue` uses doubly
linked nodes. Both accept `enqueue`, `dequeue` and `peek`, plus
`enqueue_front`, `dequeue_back` and `peek_back`. Removing or peeking an empty
queue raises `IndexError`. Initial array capacity can be zero.

`queue_values` reads front to back. `ArrayQueue.from_queue` and
`LinkedListQueue.from_queue` copy any iterable in that order. Reading a
reusable queue preserves its contents. A one-shot iterator advances normally.

```python
from algorithms.data_structures import ArrayQueue, LinkedListQueue, queue_values
from algorithms.queue import MovingAverage, max_sliding_window

source = ArrayQueue.from_queue([4, 1, 6, 3])
assert max_sliding_window(source, 2, queue_factory=LinkedListQueue) == [4, 6, 6]
average = MovingAverage(2, queue_factory=ArrayQueue)
assert average.extend(source) == [4.0, 2.5, 3.5, 4.5]
assert queue_values(source) == [4, 1, 6, 3]
```

| Operation | Order and mutation |
|---|---|
| `max_sliding_window` in `queue` and `heap` | Read the input once, keeping at most `k` candidates. A nonpositive window raises `ValueError`. A window larger than the input produces an empty list. |
| `MovingAverage` | `next` updates the running total in amortized O(1) time. `extend` returns each average as a list and continues from the existing window. The window must be positive. |
| `reconstruct_queue` | Read height and count pairs from any iterable, returning fresh rows. Invalid positions raise `ValueError`. |
| `ZigZagIterator` | Alternate two iterables with one pending value per input. Sources are read lazily, so avoid changing them during iteration. On exhaustion, Python's `next(it)` raises `StopIteration` and the legacy `it.next()` raises `IndexError`. |

`queue_factory` chooses working storage independently of the input. The
default is `collections.deque`. `MovingAverage` and `ZigZagIterator` accept
an empty `QueueLike` with FIFO removal. Sliding windows need both ends,
so use a `DequeLike`. Both repository queues support all three algorithms.

## Priority queues

`PriorityQueue` uses a sorted array with O(n) insertion and O(1) removal.
`HeapPriorityQueue` uses a binary heap with O(log n) insertion and removal.
Both pop the smallest priority first. **Equal priorities now leave in insertion
order**. Passing item and priority iterables of unequal lengths raises
`ValueError`. An omitted priority defaults to the item itself.

Both implementations support `push`, `pop`, `peek`, `size`, `is_empty`,
`len` and non-consuming iteration in removal order. Iterating the heap sorts
a copy in O(n log n) time. Queue algorithms can read priority queues as
sources in that order. Use FIFO storage for the working window or iterator.
