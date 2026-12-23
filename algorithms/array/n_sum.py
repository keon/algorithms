"""
N-Sum

Given an array of integers, find all unique n-tuples that sum to a target
value. Supports custom sum, comparison, and equality closures for advanced
use cases with non-integer elements.

Reference: https://leetcode.com/problems/4sum/

Complexity:
    Time:  O(n log n + n^(k-1)) for fixed tuple size k
    Space: O(n + k) auxiliary, plus the output
"""

from __future__ import annotations

import operator
from collections.abc import Callable
from typing import Literal, Protocol, TypeVar, cast, overload

from algorithms.data_structures._ordering import Comparable

T = TypeVar("T", bound=Comparable)
T2 = TypeVar("T2", bound=Comparable)
A = TypeVar("A", bound="_Addable")
N = TypeVar("N", bound="_Number")
S = TypeVar("S")
U = TypeVar("U")


class _Addable(Comparable, Protocol):
    def __add__(self: A, other: A, /) -> A: ...


class _Number(_Addable, Protocol):
    def __sub__(self: N, other: N, /) -> N: ...


def _compare(a: T, b: T) -> int:
    return -1 if a < b else 1 if a > b else 0


@overload
def n_sum(
    n: int,
    nums: list[T],
    target: T2,
    *,
    sum_closure: Callable[[T, T], T2],
    same_closure: Callable[[T, T], bool] = ...,
) -> list[list[T]]: ...


@overload
def n_sum(
    n: int,
    nums: list[T],
    target: U,
    *,
    sum_closure: Callable[[T, T], S],
    compare_closure: Callable[[S, U], int],
    same_closure: Callable[[T, T], bool] = ...,
) -> list[list[T]]: ...


@overload
def n_sum(
    n: int,
    nums: list[N],
    target: N,
    *,
    compare_closure: Callable[[N, N], int] = ...,
    same_closure: Callable[[N, N], bool] = ...,
) -> list[list[N]]: ...


@overload
def n_sum(
    n: Literal[2],
    nums: list[A],
    target: A,
    *,
    compare_closure: Callable[[A, A], int] = ...,
    same_closure: Callable[[A, A], bool] = ...,
) -> list[list[A]]: ...


def n_sum(
    n: int,
    nums: list[T],
    target: U,
    *,
    sum_closure: Callable[[T, T], S] | None = None,
    compare_closure: Callable[[S, U], int] | None = None,
    same_closure: Callable[[T, T], bool] = operator.eq,
) -> list[list[T]]:
    """Find all unique n-tuples in nums that sum to target.

    Args:
        n: Size of each tuple to find, at least two.
        nums: Elements to search, sorted in place.
        target: Desired sum. For n > 2, it must support subtracting an element.
        sum_closure: Combine two elements, optionally producing a distinct type.
        compare_closure: Return a negative value, zero or a positive value.
        same_closure: Test whether two elements are equal.

    Returns:
        Sorted list of unique n-tuples (as lists) that sum to target.

    Examples:
        >>> n_sum(3, [-1, 0, 1, 2, -1, -4], 0)
        [[-1, -1, 2], [-1, 0, 1]]
    """

    # The defaults use arithmetic on like types. Custom two-sum callbacks
    # can instead have distinct element, sum and target types.
    add: Callable[[T, T], S] = operator.add if sum_closure is None else sum_closure
    subtract: Callable[[U, T], U] = operator.sub
    compare = (
        compare_closure
        if compare_closure is not None
        else cast(Callable[[S, U], int], _compare)
    )

    nums.sort()
    if n < 2 or n > len(nums):
        return []

    def search(start: int, size: int, remaining: U) -> list[list[T]]:
        results: list[list[T]] = []
        if size > 2:
            # Fix each distinct first element and search only the suffix.
            for i in range(start, len(nums) - size + 1):
                if i > start and same_closure(nums[i - 1], nums[i]):
                    continue
                for tail in search(i + 1, size - 1, subtract(remaining, nums[i])):
                    results.append([nums[i], *tail])
            return results

        left, right = start, len(nums) - 1
        while left < right:
            a, b = nums[left], nums[right]
            comparison = compare(add(a, b), remaining)
            if comparison < 0:
                left += 1
            elif comparison > 0:
                right -= 1
            else:
                results.append([a, b])
                left += 1
                right -= 1
                while left < right and same_closure(a, nums[left]):
                    left += 1
                while left < right and same_closure(nums[right], b):
                    right -= 1
        return results

    return search(0, n, target)
