"""
Egg Drop Problem

Given n eggs and a building with k floors, determine the minimum number
of moves needed to find the critical floor F in the worst case.

Reference: https://en.wikipedia.org/wiki/Dynamic_programming#Egg_dropping_puzzle

Complexity:
    Time:  O(n * m) for n eggs and m trials
    Space: O(n)
"""

from __future__ import annotations


def egg_drop(n: int, k: int) -> int:
    """Find the minimum number of trials to identify the critical floor.

    Args:
        n: Number of eggs.
        k: Number of floors.

    Returns:
        Minimum number of trials in the worst case.

    Examples:
        >>> egg_drop(1, 2)
        2
        >>> egg_drop(2, 6)
        3
    """
    if n < 1 or k < 0:
        raise ValueError("Expected positive eggs and nonnegative floors")
    if n == 1:
        return k

    # If the egg breaks, one fewer egg remains for the floors below.
    # Otherwise all eggs are available for the floors above.
    reachable = [0] * (n + 1)
    moves = 0
    while reachable[n] < k:
        for eggs in range(n, 0, -1):
            reachable[eggs] += 1 + reachable[eggs - 1]
        moves += 1
    return moves
