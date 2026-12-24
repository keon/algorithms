"""
Permutations

Given a collection of distinct elements, return all possible permutations.

Reference: https://en.wikipedia.org/wiki/Permutation

Complexity:
    Time:  O(n * n!) where n is the number of elements
    Space: O(n * n!) to store all permutations
"""

from __future__ import annotations

from collections.abc import Generator, Sequence
from typing import TypeVar, overload

T = TypeVar("T")


@overload
def permute(elements: list[T]) -> list[list[T]]: ...


@overload
def permute(elements: str) -> list[str]: ...


def permute(elements: list[T] | str) -> Sequence[list[T] | str]:
    """Return all permutations of the given elements.

    Args:
        elements: A list or string of distinct elements.

    Returns:
        A list of all permutations (same type as input elements).

    Examples:
        >>> permute([1, 2, 3])
        [[1, 2, 3], [2, 1, 3], [2, 3, 1], [1, 3, 2], [3, 1, 2], [3, 2, 1]]
    """
    return list(permute_iter(elements))


@overload
def permute_iter(elements: list[T]) -> Generator[list[T], None, None]: ...


@overload
def permute_iter(elements: str) -> Generator[str, None, None]: ...


def permute_iter(elements: list[T] | str) -> Generator[list[T] | str, None, None]:
    """Yield all permutations of the given elements one at a time.

    Args:
        elements: A list or string of distinct elements.

    Yields:
        One permutation at a time (same type as input elements).

    Examples:
        >>> list(permute_iter([1, 2]))
        [[1, 2], [2, 1]]
    """
    if isinstance(elements, str):
        for chars in _permutations(list(elements)):
            yield "".join(chars)
    else:
        yield from _permutations(elements)


def _permutations(elements: list[T]) -> Generator[list[T], None, None]:
    if len(elements) <= 1:
        yield elements
        return
    for perm in _permutations(elements[1:]):
        for i in range(len(elements)):
            yield perm[:i] + elements[:1] + perm[i:]


def permute_recursive(nums: list[int]) -> list[list[int]]:
    """Return all permutations using DFS backtracking.

    Args:
        nums: A list of distinct integers.

    Returns:
        A list of all permutations.

    Examples:
        >>> sorted(permute_recursive([1, 2]))
        [[1, 2], [2, 1]]
    """
    result: list[list[int]] = []
    _dfs(result, nums, [])
    return result


def _dfs(
    result: list[list[int]],
    nums: list[int],
    path: list[int],
) -> None:
    """DFS helper that builds permutations by choosing remaining elements."""
    if not nums:
        result.append(path)
    for i in range(len(nums)):
        _dfs(result, nums[:i] + nums[i + 1 :], path + [nums[i]])
