"""
Weighted Job Scheduling

Given a set of jobs with start times, finish times, and profits, find
the maximum profit subset such that no two jobs overlap.

Reference: https://en.wikipedia.org/wiki/Job-shop_scheduling

Complexity:
    Time:  O(n log n)
    Space: O(n)
"""

from __future__ import annotations

from bisect import bisect_right


class Job:
    """Represents a job with start time, finish time, and profit."""

    def __init__(self, start: int, finish: int, profit: int) -> None:
        self.start = start
        self.finish = finish
        self.profit = profit


def schedule(job: list[Job]) -> int:
    """Find the maximum profit from non-overlapping jobs.

    Args:
        job: List of Job objects.

    Returns:
        Maximum achievable profit.

    Examples:
        >>> schedule([Job(1, 3, 2), Job(2, 3, 4)])
        4
    """
    jobs = sorted(job, key=lambda task: (task.finish, task.start))
    finishes = [task.finish for task in jobs]
    # best[i] is the maximum profit using the first i jobs.
    best = [0]
    for i, task in enumerate(jobs):
        compatible = bisect_right(finishes, task.start, hi=i)
        best.append(max(best[-1], best[compatible] + task.profit))
    return best[-1]
