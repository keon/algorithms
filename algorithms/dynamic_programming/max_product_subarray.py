"""
Maximum Product Subarray

Find the contiguous subarray within an array that has the largest product.

Reference: https://leetcode.com/problems/maximum-product-subarray/

Complexity:
    max_product:
        Time:  O(n)
        Space: O(1)
    subarray_with_max_product:
        Time:  O(n)
        Space: O(1)
"""

from __future__ import annotations


def max_product(nums: list[int]) -> int:
    """Find the maximum product of a contiguous subarray.

    Args:
        nums: List of integers (containing at least one number).

    Returns:
        Largest product among all contiguous subarrays.

    Examples:
        >>> max_product([2, 3, -2, 4])
        6
    """
    lmin = lmax = gmax = nums[0]
    for i in range(1, len(nums)):
        num = nums[i]
        t_1 = num * lmax
        t_2 = num * lmin
        lmax = max(max(t_1, t_2), num)
        lmin = min(min(t_1, t_2), num)
        gmax = max(gmax, lmax)
    return gmax


def subarray_with_max_product(arr: list[int]) -> tuple[int, list[int]]:
    """Find the maximum product subarray and return the product and subarray.

    Args:
        arr: List of positive or negative integers.

    Returns:
        A tuple of (max_product, subarray) where subarray is the contiguous
        slice that achieves the maximum product.

    Examples:
        >>> subarray_with_max_product([-2, -3, 6, 0, -7, -5])
        (36, [-2, -3, 6])
    """
    if not arr:
        raise ValueError("Expected a nonempty array")

    # A negative factor can turn the smallest product into the largest.
    smallest = largest = best = arr[0]
    small_start = large_start = start = end = 0
    for i in range(1, len(arr)):
        value = arr[i]
        candidates = (
            (value, i),
            (smallest * value, small_start),
            (largest * value, large_start),
        )
        smallest, small_start = min(candidates)
        largest, large_start = max(candidates)
        if largest > best:
            best, start, end = largest, large_start, i
    return best, arr[start : end + 1]
