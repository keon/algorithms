"""Cross-check FIFO, double-ended and priority storage in removal order."""

from collections import deque
from itertools import count, islice
from random import Random

import pytest

from algorithms.data_structures import (
    ArrayQueue,
    DequeLike,
    HeapPriorityQueue,
    LinkedListQueue,
    PriorityQueue,
    QueueLike,
    queue_values,
)
from algorithms.heap import max_sliding_window as heap_window
from algorithms.queue import (
    MovingAverage,
    ZigZagIterator,
    max_sliding_window,
    reconstruct_queue,
)


class CustomQueue:
    def __init__(self):
        self.values = deque()

    def enqueue(self, item):
        self.values.append(item)

    def dequeue(self):
        return self.values.popleft()

    def peek(self):
        return self.values[0]

    def __iter__(self):
        return iter(self.values)

    def __len__(self):
        return len(self.values)


FIFO = (deque, ArrayQueue, LinkedListQueue, CustomQueue)
SOURCES = (
    list,
    tuple,
    deque,
    ArrayQueue,
    LinkedListQueue,
    CustomQueue,
    PriorityQueue,
    HeapPriorityQueue,
    iter,
)


def build(kind, values):
    if kind in (ArrayQueue, LinkedListQueue, CustomQueue):
        queue = kind()
        for value in values:
            queue.enqueue(value)
        return queue
    if kind in (PriorityQueue, HeapPriorityQueue):
        return kind(values, range(len(values)))
    return kind(values)


@pytest.mark.parametrize("kind", SOURCES)
def test_order_and_conversion(kind):
    data = [0, None, -1, None]
    for target in (ArrayQueue, LinkedListQueue):
        source = build(kind, data)
        queue = target.from_queue(source)
        assert isinstance(queue, QueueLike) and isinstance(queue, DequeLike)
        assert queue_values(queue) == data
        assert [queue.dequeue() for _ in range(4)] == data
        if kind is not iter:
            assert list(source) == data


@pytest.mark.parametrize("kind", SOURCES)
@pytest.mark.parametrize("storage", (deque, ArrayQueue, LinkedListQueue))
def test_sliding_window_one_pass(kind, storage):
    data = [1, 3, -1, -3, 5, 3, 6, 7, 7, 0]
    for k in (1, 3, len(data), len(data) + 1):
        expected = [max(data[i : i + k]) for i in range(len(data) - k + 1)]
        for window in (max_sliding_window, heap_window):
            source = build(kind, data)
            assert window(source, k, queue_factory=storage) == expected
            if kind is not iter:
                assert list(source) == data


@pytest.mark.parametrize("kind", SOURCES)
def test_reconstruct_queue_keeps_input_order(kind):
    data = [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]
    original = [pair.copy() for pair in data]
    source = build(kind, data)
    actual = reconstruct_queue(source)
    assert actual == [[5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    actual[0][0] = -1
    assert data == original
    if kind is not iter:
        assert list(source) == original


@pytest.mark.parametrize("kind", SOURCES)
@pytest.mark.parametrize("storage", FIFO)
def test_moving_average(kind, storage):
    values = [1, 10, 3, 5, -8]
    source = build(kind, values)
    moving = MovingAverage(3, queue_factory=storage)
    assert moving.extend(source) == [1, 5.5, 14 / 3, 6, 0]
    assert moving.next(6) == 1
    assert list(moving.queue) == [5, -8, 6]
    if kind is not iter:
        assert list(source) == values


@pytest.mark.parametrize("kind", SOURCES)
@pytest.mark.parametrize("storage", FIFO)
def test_zigzag_iterator(kind, storage):
    a = build(kind, [None, 1, 0])
    b = build(LinkedListQueue, [4, 5])
    it = ZigZagIterator(a, b, queue_factory=storage)
    assert it.has_next() and it.next() is None
    assert next(it) == 4
    assert list(it) == [1, 5, 0]
    assert not it.has_next()
    with pytest.raises(StopIteration):
        next(it)
    with pytest.raises(IndexError):
        it.next()
    assert list(b) == [4, 5]
    if kind is not iter:
        assert list(a) == [None, 1, 0]
    assert list(ZigZagIterator(iter(()), iter([1]), queue_factory=storage)) == [1]
    assert list(ZigZagIterator(iter(()), iter(()), queue_factory=storage)) == []


def test_zigzag_only_buffers_one_item_per_input():
    it = ZigZagIterator(count(), count(10))
    assert list(islice(it, 6)) == [0, 10, 1, 11, 2, 12]
    assert it.has_next()


@pytest.mark.parametrize("kind", [PriorityQueue, HeapPriorityQueue])
def test_priority_ties_and_bounds(kind):
    payloads = [{"i": i} for i in range(5)]
    queue = kind(iter(payloads), iter([3, 0, 1, 0, -1]))
    assert len(queue) == queue.size() == 5
    assert queue.peek() is payloads[4]
    assert [item["i"] for item in queue] == [4, 1, 3, 2, 0]
    assert queue.pop() is payloads[4]
    queue.push({"i": 5}, priority=0)
    assert [queue.pop()["i"] for _ in range(5)] == [1, 3, 5, 2, 0]
    assert queue.is_empty()
    for method in (queue.pop, queue.peek):
        with pytest.raises(IndexError):
            method()
    for priorities in ([], [1, 2]):
        with pytest.raises(ValueError):
            kind(["one"], priorities)


def test_invalid_sizes_and_storage():
    with pytest.raises(ValueError):
        ArrayQueue(-1)
    for size in (0, -1):
        with pytest.raises(ValueError):
            MovingAverage(size)
        with pytest.raises(ValueError):
            max_sliding_window([], size)
    with pytest.raises(ValueError):
        MovingAverage(3, queue_factory=lambda: deque(maxlen=2))
    for kind in (PriorityQueue, HeapPriorityQueue):
        with pytest.raises(TypeError):
            MovingAverage(3, queue_factory=kind)
    with pytest.raises(TypeError):
        max_sliding_window([1], 1, queue_factory=CustomQueue)
    queue = ArrayQueue.from_queue([1, 2])
    with pytest.raises(ValueError):
        ZigZagIterator([], [], queue_factory=lambda: queue)
    assert list(queue) == [1, 2]
    for people in ([(4, -1)], [(1, 1)], [(4, 0), (4, 0)]):
        with pytest.raises(ValueError):
            reconstruct_queue(people)


@pytest.mark.parametrize(
    "factory", [lambda: ArrayQueue(0), lambda: ArrayQueue(3), LinkedListQueue]
)
def test_random_double_ended_wraparound_and_growth(factory):
    queue = factory()
    expected = deque()
    rng = Random(51)
    for _ in range(1000):
        value = rng.choice([0, 1, None, ""])
        op = rng.randrange(4)
        if op == 0 or not expected:
            queue.enqueue(value)
            expected.append(value)
        elif op == 1:
            queue.enqueue_front(value)
            expected.appendleft(value)
        elif op == 2:
            assert queue.dequeue() == expected.popleft()
        else:
            assert queue.dequeue_back() == expected.pop()
        assert list(queue) == list(expected)
        assert len(queue) == len(expected)
        if expected:
            assert queue.peek() == expected[0]
            assert queue.peek_back() == expected[-1]
    while expected:
        assert queue.dequeue_back() == expected.pop()
    assert queue.is_empty()
    for method in (queue.peek, queue.peek_back, queue.dequeue, queue.dequeue_back):
        with pytest.raises(IndexError):
            method()
    queue.enqueue_front(1)
    assert queue.dequeue() == 1


def test_resume_old_stream_state():
    moving = MovingAverage.__new__(MovingAverage)
    moving.__setstate__({"queue": deque([1, 5, 6], maxlen=3)})
    assert moving.next(4) == 5
    zigzag = ZigZagIterator.__new__(ZigZagIterator)
    zigzag.__setstate__({"queue": deque([deque([4, 5]), deque([2, 3])])})
    assert list(zigzag) == [4, 2, 5, 3]
