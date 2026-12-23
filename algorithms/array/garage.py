"""
Garage Parking Rearrangement

There is a parking lot with only one empty spot (represented by 0). Given the
initial and final states, find the minimum number of moves to rearrange the lot.
Each move swaps a car into the empty spot.

Reference: https://en.wikipedia.org/wiki/15_puzzle

Complexity:
    Time:  O(n^2) worst case
    Space: O(n^2) for storing the sequence of configurations
"""

from __future__ import annotations


def garage(initial: list[int], final: list[int]) -> tuple[int, list[list[int]]]:
    """Find the minimum swaps to rearrange a parking lot from initial to final state.

    Args:
        initial: Starting arrangement where 0 represents the empty spot.
        final: Desired arrangement where 0 represents the empty spot.

    Returns:
        A tuple of (number_of_steps, sequence_of_states) showing each
        intermediate arrangement.

    Examples:
        >>> garage([1, 2, 3, 0, 4], [0, 3, 2, 1, 4])
        (4, [[0, 2, 3, 1, 4], [2, 0, 3, 1, 4], [2, 3, 0, 1, 4], [0, 3, 2, 1, 4]])
    """
    cars = set(initial)
    if (
        len(cars) != len(initial)
        or 0 not in cars
        or len(initial) != len(final)
        or cars != set(final)
    ):
        raise ValueError(
            "Both arrangements must contain the same distinct cars and one zero"
        )

    current = initial.copy()
    sequence = []
    empty_target = final.index(0)
    while current != final:
        empty = current.index(0)
        if empty == empty_target:
            # Break a cycle that does not include the empty spot.
            car = next(i for i, value in enumerate(current) if value != final[i])
        else:
            car = current.index(final[empty])
        current[empty], current[car] = current[car], current[empty]
        sequence.append(current.copy())
    return len(sequence), sequence
