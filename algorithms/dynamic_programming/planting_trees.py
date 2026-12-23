"""
Planting Trees

Given an even number of trees along one side of a road, calculate the
minimum total distance to move them into valid positions on both sides
at even intervals.

Reference: https://en.wikipedia.org/wiki/Dynamic_programming

Complexity:
    Time:  O(n^2)
    Space: O(n)
"""

from __future__ import annotations

from math import hypot


def planting_trees(trees: list[int], length: int, width: int) -> float:
    """Compute the minimum distance to rearrange trees to valid positions.

    Args:
        trees: An even number of positions in ascending order. For one pair,
            both trees can share any position along the road.
        length: Length of the road.
        width: Width of the road.

    Returns:
        Minimum total distance the trees must be moved.

    Examples:
        >>> planting_trees([0, 1, 10, 10], 10, 1)
        2.414213562373095
    """
    if len(trees) % 2:
        raise ValueError("Each tree needs a partner across the road")
    pairs = len(trees) // 2
    if not pairs:
        return 0.0
    if pairs == 1:
        return hypot(trees[1] - trees[0], width)

    spacing = length / (pairs - 1)
    targets = [i * spacing for i in range(pairs)]
    # After assigning 'across' trees to the far side, cost[near] is the
    # cheapest way to place that many and 'near' trees on the original side.
    cost = [0.0]
    for i, target in enumerate(targets):
        cost.append(cost[-1] + abs(trees[i] - target))

    for across, far_target in enumerate(targets, 1):
        cost[0] += hypot(trees[across - 1] - far_target, width)
        for near, near_target in enumerate(targets, 1):
            tree = trees[across + near - 1]
            cost[near] = min(
                cost[near] + hypot(tree - far_target, width),
                cost[near - 1] + abs(tree - near_target),
            )
    return cost[-1]
