"""
N-Sum

Sort the list in place and fix one value at a time, subtracting it from
the target. For the final pair, move two pointers inward. A negative
compare_pair result advances the left pointer, a positive result moves
the right pointer back and zero records a match. Skip duplicate values
to return each combination once.

Reference: https://leetcode.com/problems/4sum/

Complexity:
    Time:  O(m log m + m^(n-1)) for m items and fixed combination size n
    Space: O(m + n) auxiliary, plus the output
"""

from __future__ import annotations

import operator
from collections.abc import Callable, Sequence
from typing import Literal, Protocol, TypeAlias, TypeVar, cast, overload

from algorithms.data_structures._ordering import Comparable

T = TypeVar("T", bound=Comparable)
A = TypeVar("A", bound="_Addable")
N = TypeVar("N", bound="_Number")
U = TypeVar("U")


class _Addable(Comparable, Protocol):
    def __add__(self: A, other: A, /) -> A: ...


class _Number(_Addable, Protocol):
    def __sub__(self: N, other: N, /) -> N: ...


class _Target(Protocol[T]):
    """Subtracting a list item must yield another value of the item type."""

    def __sub__(self, other: T, /) -> T: ...


_ComparePair: TypeAlias = Callable[[T, T, U], int]
_Same: TypeAlias = Callable[[T, T], bool]


def _sort_in_place(nums: Sequence[T]) -> None:
    if not isinstance(nums, list):
        raise TypeError("n_sum sorts a list in place")
    nums.sort()


def _compare_pair(a: A, b: A, target: A) -> int:
    total = a + b
    return -1 if total < target else 1 if target < total else 0


@overload
def n_sum(
    n: int,
    nums: list[N],
    target: _Target[N],
    *,
    compare_pair: _ComparePair[N, N] = ...,
    same_closure: _Same[N] = ...,
) -> list[list[N]]: ...


@overload
def n_sum(
    n: Literal[2],
    nums: list[A],
    target: A,
    *,
    same_closure: _Same[A] = ...,
) -> list[list[A]]: ...


@overload
def n_sum(
    n: Literal[2],
    nums: list[T],
    target: U,
    *,
    compare_pair: _ComparePair[T, U],
    same_closure: _Same[T] = ...,
) -> list[list[T]]: ...


def n_sum(
    n: int,
    nums: Sequence[T],
    target: U | _Target[T],
    *,
    compare_pair: _ComparePair[T, U] | None = None,
    same_closure: _Same[T] = operator.eq,
) -> list[list[T]]:
    """Find all unique combinations of n values that sum to target.

    Args:
        n: Number of values in each combination.
        nums: Elements to search, sorted in place.
        target: Desired sum. For n > 2, each fixed value is subtracted from
            the target before the pair search.
        compare_pair: Called as compare_pair(left, right, remaining_target).
            Return a negative integer if the sum is too small, zero if it
            matches, or a positive integer if it is too large. The default
            compares left + right with the remaining target. Increasing
            either value to the next distinct value in sorted order must
            increase the pair sum.
        same_closure: Treat adjacent values as duplicates when this returns
            true. Defaults to equality.

    Returns:
        Sorted combinations as lists, or an empty list if n is less than
        two or greater than the input length.

    Examples:
        >>> n_sum(3, [-1, 0, 1, 2, -1, -4], 0)
        [[-1, -1, 2], [-1, 0, 1]]
        >>> n_sum(2, [[1], [2]], 3, compare_pair=lambda a, b, t: a[0] + b[0] - t)
        [[[1], [2]]]
    """

    if compare_pair is None:
        compare_pair = cast(_ComparePair[T, U], _compare_pair)

    _sort_in_place(nums)
    if n < 2 or n > len(nums):
        return []

    def search(start: int, size: int, remaining: U | _Target[T] | T) -> list[list[T]]:
        results: list[list[T]] = []
        if size > 2:
            # Only the numeric overload can reach this branch.
            subtotal = cast(_Target[T], remaining)
            # Fix each distinct first element and search only the suffix.
            for i in range(start, len(nums) - size + 1):
                if i > start and same_closure(nums[i - 1], nums[i]):
                    continue
                for tail in search(i + 1, size - 1, subtotal - nums[i]):
                    results.append([nums[i], *tail])
            return results

        # For two-sum the caller supplies U directly. Otherwise U is the
        # item type produced by subtraction.
        pair_target = cast(U, remaining)
        left, right = start, len(nums) - 1
        while left < right:
            a, b = nums[left], nums[right]
            comparison = compare_pair(a, b, pair_target)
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
