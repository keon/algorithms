"""
Fenwick Tree / Binary Indexed Tree

Consider we have an array arr[0 . . . n-1]. We would like to
1. Compute the sum of the first i elements.
2. Modify the value of a specified element of the array
   arr[i] = x where 0 <= i <= n-1.

A simple solution is to run a loop from 0 to i-1 and calculate
the sum of the elements. To update a value, simply do
arr[i] = x. The first operation takes O(n) time and the second
operation takes O(1) time. Another simple solution is to create
an extra array and store the sum of the first i-th elements at
the i-th index in this new array. The sum of a given range can
now be calculated in O(1) time, but the update operation takes
O(n) time now. This works well if there are a large number of
query operations but a very few number of update operations.


There are two solutions that can perform both the query and
update operations in O(logn) time.
1. Fenwick Tree
2. Segment Tree

Compared with Segment Tree, Binary Indexed Tree requires less
space and is easier to implement.
"""

from collections.abc import MutableSequence, Sequence
from typing import Generic, TypeVar

T = TypeVar("T", int, float)


class Fenwick_Tree(Generic[T]):  # noqa: N801
    """Inclusive prefix sums with zero-based updates.

    >>> tree = Fenwick_Tree([2, 1, 3])
    >>> sums = tree.construct()
    >>> tree.update_bit(sums, 1, -1)
    >>> tree.get_sum(sums, 2)
    5
    """

    def __init__(self, freq: Sequence[T]) -> None:
        self.arr: Sequence[T] = freq
        self.n = len(freq)

    def get_sum(self, bit_tree: Sequence[T], i: int) -> T:
        """
        Returns sum of arr[0..index]. This function assumes
        that the array is preprocessed and partial sums of
        array elements are stored in bit_tree[].
        """

        s: T = 0

        # index in bit_tree[] is 1 more than the index in arr[]
        i = i + 1

        # Traverse ancestors of bit_tree[index]
        while i > 0:
            # Add current element of bit_tree to sum
            s += bit_tree[i]

            # Move index to parent node in getSum View
            i -= i & (-i)
        return s

    def update_bit(self, bit_tree: MutableSequence[T], i: int, v: T) -> None:
        """
        Updates a node in Binary Index Tree (bit_tree) at
        given index in bit_tree. The given value 'val' is
        added to bit_tree[i] and all of its ancestors in tree.
        """

        if not 0 <= i < self.n:
            raise IndexError("Fenwick tree index out of range")

        # index in bit_tree[] is 1 more than the index in arr[]
        i += 1

        # Traverse all ancestors and add 'val'
        while i <= self.n:
            # Add 'val' to current node of bit_tree
            bit_tree[i] += v

            # Update index to that of parent in update View
            i += i & (-i)

    def construct(self) -> list[T]:
        """
        Constructs and returns a Binary Indexed Tree for given
        array of size n.
        """

        # Create and initialize bit_tree[] as 0
        bit_tree: list[T] = [0] * (self.n + 1)

        # Store the actual values in bit_tree[] using update()
        for i in range(self.n):
            self.update_bit(bit_tree, i, self.arr[i])

        return bit_tree
