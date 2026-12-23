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
from collections.abc import Callable, Sequence
from typing import Literal, Protocol, TypeAlias, TypeVar, cast, overload

from algorithms.data_structures._ordering import Comparable

T = TypeVar("T", bound=Comparable)
C = TypeVar("C", contravariant=True)
A = TypeVar("A", bound="_Addable")
N = TypeVar("N", bound="_Number")
M = TypeVar("M", bound="_Number")
S = TypeVar("S")
U = TypeVar("U")


class _ComparableTo(Protocol[C]):
    def __lt__(self, other: C, /) -> bool: ...
    def __gt__(self, other: C, /) -> bool: ...


class _Addable(Comparable, Protocol):
    def __add__(self: A, other: A, /) -> A: ...


class _Number(_Addable, Protocol):
    def __sub__(self: N, other: N, /) -> N: ...


_Sum: TypeAlias = Callable[[T, T], S]
_Compare: TypeAlias = Callable[[S, U], int]
_Same: TypeAlias = Callable[[T, T], bool]


def _sort_in_place(nums: Sequence[T]) -> None:
    if not isinstance(nums, list):
        raise TypeError("n_sum sorts a list in place")
    nums.sort()


def _compare(a: _ComparableTo[U], b: U) -> int:
    return -1 if a < b else 1 if a > b else 0


# Recursive sums need subtraction to reduce the target.
@overload
def n_sum(
    n: int,
    nums: list[N],
    target: N,
    *,
    sum_closure: _Sum[N, S],
    compare_closure: _Compare[S, N],
    same_closure: _Same[N] = ...,
) -> list[list[N]]: ...


@overload
def n_sum(
    n: int,
    nums: list[N],
    target: M,
    *,
    sum_closure: _Sum[N, M],
    same_closure: _Same[N] = ...,
) -> list[list[N]]: ...


@overload
def n_sum(
    n: int,
    nums: list[N],
    target: N,
    *,
    compare_closure: _Compare[N, N] = ...,
    same_closure: _Same[N] = ...,
) -> list[list[N]]: ...


# Two-sum needs only an ordered pair sum or a custom comparison.
@overload
def n_sum(
    n: Literal[2],
    nums: list[T],
    target: U,
    *,
    sum_closure: _Sum[T, _ComparableTo[U]],
    same_closure: _Same[T] = ...,
) -> list[list[T]]: ...


@overload
def n_sum(
    n: Literal[2],
    nums: list[T],
    target: U,
    *,
    sum_closure: _Sum[T, S],
    compare_closure: _Compare[S, U],
    same_closure: _Same[T] = ...,
) -> list[list[T]]: ...


@overload
def n_sum(
    n: Literal[2],
    nums: list[A],
    target: A,
    *,
    compare_closure: _Compare[A, A] = ...,
    same_closure: _Same[A] = ...,
) -> list[list[A]]: ...


def n_sum(
    n: int,
    nums: Sequence[T],
    target: U,
    *,
    sum_closure: _Sum[T, S] | None = None,
    compare_closure: _Compare[S, U] | None = None,
    same_closure: _Same[T] = operator.eq,
) -> list[list[T]]:
    """Find all unique n-tuples in nums that sum to target.

    Args:
        n: Size of each tuple to find, at least two.
        nums: Elements to search, sorted in place.
        target: Desired sum. For n > 2, it must support subtracting an element.
        sum_closure: Combine a pair. Supply compare_closure if the result
            cannot be compared directly with the target.
        compare_closure: Return a negative value, zero or a positive value.
        same_closure: Test whether two elements are equal.

    Returns:
        Sorted list of unique n-tuples (as lists) that sum to target.

    Examples:
        >>> n_sum(3, [-1, 0, 1, 2, -1, -4], 0)
        [[-1, -1, 2], [-1, 0, 1]]
        >>> n_sum(2, [[1], [2]], 3, sum_closure=lambda a, b: a[0] + b[0])
        [[[1], [2]]]
    """

    # The overloads check which operations can use their defaults.
    if sum_closure is None:
        sum_closure = cast(_Sum[T, S], operator.add)
    if compare_closure is None:
        compare_closure = cast(_Compare[S, U], _compare)
    subtract = cast(Callable[[U, T], U], operator.sub)

    _sort_in_place(nums)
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
            comparison = compare_closure(sum_closure(a, b), remaining)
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
