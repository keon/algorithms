"""
N-Sum

Given an array of integers, find all unique n-tuples that sum to a target
value. Supports custom sum, comparison, and equality closures for advanced
use cases with non-integer elements.

Reference: https://leetcode.com/problems/4sum/

Complexity:
    Time:  O(n^(k-1)) where k is the tuple size
    Space: O(n^(k-1)) for storing results
"""

from __future__ import annotations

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


def _add(a: A, b: A) -> A:
    return a + b


def _subtract(a: N, b: N) -> N:
    return a - b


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
    same_closure: Callable[[T, T], bool] = lambda a, b: bool(a == b),
) -> list[list[T]]:
    """Find all unique n-tuples in nums that sum to target.

    Args:
        n: Size of each tuple to find.
        nums: List of elements to search.
        target: Desired sum. For n > 2, it must support subtracting an element.
        sum_closure: Combine two elements, optionally producing a distinct type.
        compare_closure: Compare the sum to the target, returning -1, 0, or 1.
        same_closure: Test whether two elements are equal.

    Returns:
        Sorted list of unique n-tuples (as lists) that sum to target.

    Examples:
        >>> n_sum(3, [-1, 0, 1, 2, -1, -4], 0)
        [[-1, -1, 2], [-1, 0, 1]]
    """

    # The defaults use arithmetic on like types. Custom two-sum callbacks
    # can instead have distinct element, sum and target types.
    add = sum_closure if sum_closure is not None else cast(Callable[[T, T], S], _add)
    subtract = cast(Callable[[U, T], U], _subtract)
    compare = (
        compare_closure
        if compare_closure is not None
        else cast(Callable[[S, U], int], _compare)
    )

    def _n_sum_inner(n: int, nums: list[T], target: U) -> list[list[T]]:
        if n == 2:
            results = _two_sum(nums, target)
        else:
            results = []
            prev_num = None
            for index, num in enumerate(nums):
                if prev_num is not None and same_closure(prev_num, num):
                    continue

                prev_num = num
                n_minus1_results = _n_sum_inner(
                    n - 1,
                    nums[index + 1 :],
                    subtract(target, num),
                )
                n_minus1_results = _append_elem_to_each_list(num, n_minus1_results)
                results += n_minus1_results
        return _union(results)

    def _two_sum(nums: list[T], target: U) -> list[list[T]]:
        nums.sort()
        left = 0
        right = len(nums) - 1
        results = []
        while left < right:
            current_sum = add(nums[left], nums[right])
            flag = compare(current_sum, target)
            if flag == -1:
                left += 1
            elif flag == 1:
                right -= 1
            else:
                results.append(sorted([nums[left], nums[right]]))
                left += 1
                right -= 1
                while left < len(nums) and same_closure(nums[left - 1], nums[left]):
                    left += 1
                while right >= 0 and same_closure(nums[right], nums[right + 1]):
                    right -= 1
        return results

    def _append_elem_to_each_list(elem: T, container: list[list[T]]) -> list[list[T]]:
        results = []
        for elems in container:
            elems.append(elem)
            results.append(sorted(elems))
        return results

    def _union(
        duplicate_results: list[list[T]],
    ) -> list[list[T]]:
        results = []
        if len(duplicate_results) != 0:
            duplicate_results.sort()
            results.append(duplicate_results[0])
            for result in duplicate_results[1:]:
                if results[-1] != result:
                    results.append(result)
        return results

    nums.sort()
    return _n_sum_inner(n, nums, target)
