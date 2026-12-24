"""The rightmost value of a sequence is the first value popped from a stack."""

from collections import deque
from random import Random

import pytest

from algorithms.data_structures import (
    ArrayStack,
    LinkedListStack,
    OrderedStack,
    StackLike,
    stack_values,
)
from algorithms.stack import (
    first_is_consecutive,
    first_stutter,
    first_switch_pairs,
    is_sorted,
    is_valid,
    length_longest_path,
    remove_min,
    second_is_consecutive,
    second_stutter,
    second_switch_pairs,
    simplify_path,
)
from algorithms.stack.ordered_stack import OrderedStack as LegacyOrderedStack


class CustomStack:
    """An independent stack with the same public operations."""

    def __init__(self):
        self.values = deque()

    def __len__(self):
        return len(self.values)

    def __iter__(self):
        return iter(self.values)

    def peek(self):
        return self.values[0]

    def push(self, item):
        self.values.appendleft(item)

    def pop(self):
        return self.values.popleft()


BACKENDS = (list, deque, ArrayStack, LinkedListStack, CustomStack)


def build(kind, values):
    if kind in (list, deque, tuple):
        return kind(values)
    stack = kind()
    for value in values:
        stack.push(value)
    return stack


def drain(stack):
    return [stack.pop() for _ in range(len(stack))]


@pytest.mark.parametrize("kind", (*BACKENDS, tuple))
@pytest.mark.parametrize(
    "values", [[], [0], [1, 2, 3], [-1, -1, 3], [3, 1, 2], [3, 2, 1]]
)
def test_queries_never_consume_the_source(kind, values):
    stack = build(kind, values)
    original = list(stack)
    first_node = getattr(stack, "head", None)
    assert stack_values(stack) == values
    for check in (first_is_consecutive, second_is_consecutive):
        assert check(stack) == all(
            b == a + 1 for a, b in zip(values, values[1:], strict=False)
        )
        assert list(stack) == original
    assert is_sorted(stack) == (values == sorted(values))
    assert list(stack) == original
    assert getattr(stack, "head", None) is first_node
    for target in (ArrayStack, LinkedListStack):
        converted = target.from_stack(stack)
        assert isinstance(converted, StackLike)
        assert drain(converted) == values[::-1]
        assert list(stack) == original


@pytest.mark.parametrize("kind", BACKENDS)
@pytest.mark.parametrize("values", [[], [0], [-2, 4, -2, 0], [1, 0, 2, 2, 5]])
def test_edits_keep_the_container_and_pop_order(kind, values):
    paired = values.copy()
    for i in range(1, len(values), 2):
        paired[i - 1], paired[i] = paired[i], paired[i - 1]
    doubled = [x for item in values for x in (item, item)]
    for operation, expected in [
        (first_stutter, doubled),
        (second_stutter, doubled),
        (first_switch_pairs, paired),
        (second_switch_pairs, paired),
        (remove_min, [x for x in values if x != min(values)]),
    ]:
        stack = build(kind, values)
        assert operation(stack) is stack
        assert drain(stack) == expected[::-1]


@pytest.mark.parametrize("kind", BACKENDS)
def test_specialized_string_algorithms(kind):
    assert is_valid("({[]})", stack_factory=kind)
    assert is_valid("", stack_factory=kind)
    for invalid in ("x", "([)]", "]", "(((", "(word)"):
        assert not is_valid(invalid, stack_factory=kind)
    assert simplify_path("//a/../b/c/./d/../", stack_factory=kind) == "/b/c"
    assert simplify_path("/../../", stack_factory=kind) == "/"
    tree = "dir\n\ta\n\t\tx.txt\n\tb\n\t\tlong.md\nd\n\tz.py"
    assert length_longest_path(tree, stack_factory=kind) == len("dir/b/long.md")
    assert length_longest_path("dir\n\tother", stack_factory=kind) == 0
    assert length_longest_path("name\tpart.log", stack_factory=kind) == len(
        "name\tpart.log"
    )


@pytest.mark.parametrize("kind", BACKENDS)
def test_ordered_stack_preserves_its_invariant(kind):
    assert OrderedStack is LegacyOrderedStack
    stack = OrderedStack(stack_factory=kind)
    for value in [3, 1, 4, 2, 1]:
        stack.push(value)
    assert len(stack) == stack.size() == 5
    assert stack.peek() == 4
    assert list(stack) == [4, 3, 2, 1, 1]
    assert is_sorted(stack) and not first_is_consecutive(stack)
    assert remove_min(stack) is stack
    assert first_is_consecutive(stack) and second_is_consecutive(stack)
    for switch in (first_switch_pairs, second_switch_pairs):
        result = switch(stack)
        assert isinstance(result, ArrayStack)
        assert stack_values(result) == [3, 2, 4]
        assert stack_values(stack) == [2, 3, 4]
    for stutter in (first_stutter, second_stutter):
        assert stutter(stack) is stack
        assert is_sorted(stack)
    assert drain(stack) == [4] * 4 + [3] * 4 + [2] * 4
    for method in (stack.pop, stack.peek):
        with pytest.raises(IndexError):
            method()


def test_incompatible_storage_fails_before_mutation():
    with pytest.raises(ValueError):
        ArrayStack(-1)
    for double in (first_stutter, second_stutter):
        stack = deque([1, 2], maxlen=3)
        with pytest.raises(ValueError):
            double(stack)
        assert list(stack) == [1, 2]
        stack = deque([1, 2], maxlen=4)
        assert list(double(stack)) == [1, 1, 2, 2]
    occupied = ["old"]
    with pytest.raises(ValueError):
        simplify_path("/abc", stack_factory=lambda: occupied)
    assert occupied == ["old"]
    with pytest.raises(TypeError):
        is_valid("[]", stack_factory=OrderedStack)


@pytest.mark.parametrize("kind", (ArrayStack, LinkedListStack))
def test_random_stack_edits_with_empty_slots(kind):
    rng = Random(11)
    stack = ArrayStack(0) if kind is ArrayStack else kind()
    expected = []
    for _ in range(500):
        if not expected or rng.randrange(3):
            value = rng.choice([None, 0, -5, ""])
            stack.push(value)
            expected.append(value)
        else:
            assert stack.pop() == expected.pop()
        assert list(stack) == expected[::-1]
        assert len(stack) == len(expected)
        if expected:
            assert stack.peek() == expected[-1]
    assert drain(stack) == expected[::-1]
    assert stack.is_empty()
    for method in (stack.pop, stack.peek):
        with pytest.raises(IndexError):
            method()


def test_priority_order_is_not_lifo():
    from algorithms.data_structures import HeapPriorityQueue, PriorityQueue

    for kind in (HeapPriorityQueue, PriorityQueue):
        with pytest.raises(TypeError):
            is_valid("([])", stack_factory=kind)
        for edit in (
            first_switch_pairs,
            second_switch_pairs,
            first_stutter,
            second_stutter,
            remove_min,
        ):
            queue = kind([3, 1, 2])
            with pytest.raises(TypeError):
                edit(queue)
            assert list(queue) == [1, 2, 3]
