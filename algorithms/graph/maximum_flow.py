"""
Maximum Flow Algorithms

Implements Ford-Fulkerson (DFS), Edmonds-Karp (BFS) and Dinic's algorithm
for computing maximum flow in a flow network.

Reference: https://en.wikipedia.org/wiki/Maximum_flow_problem

Complexity:
    With dense matrices each path search scans O(V^2) cells.
    Ford-Fulkerson takes O(V^2 * (f + 1)) for integral maximum flow f.
    Edmonds-Karp takes O(V^2 * (V * E + 1)) for E edges.
    Dinic takes O(V^2 * (V + E)). All use O(V^2) space.
"""

from __future__ import annotations

from collections import deque
from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import WeightedInput, capacity_matrix


def _augmenting_flow(
    capacity: list[list[int]], source: int, sink: int, *, breadth_first: bool
) -> int:
    """Augment one path at a time, using the deque as a queue or a stack."""
    if source == sink:
        return 0
    residual = [row.copy() for row in capacity]
    total = 0
    while True:
        parent = [-1] * len(residual)
        parent[source] = source
        pending = deque([source])
        while pending and parent[sink] == -1:
            u = pending.popleft() if breadth_first else pending.pop()
            for v, available in enumerate(residual[u]):
                if available > 0 and parent[v] == -1:
                    parent[v] = u
                    pending.append(v)

        if parent[sink] == -1:
            return total

        # The smallest remaining capacity limits this augmentation.
        v = sink
        amount = residual[parent[v]][v]
        while v != source:
            u = parent[v]
            amount = min(amount, residual[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= amount
            residual[v][u] += amount  # Later paths can cancel earlier choices.
            v = u
        total += amount


def _network(
    capacity: list[list[int]] | WeightedInput[V], source: V, sink: V
) -> tuple[list[list[int]], int, int]:
    if isinstance(capacity, list):
        if not isinstance(source, int) or not isinstance(sink, int):
            raise TypeError("Matrix endpoints must be integer indices")
        if not (0 <= source < len(capacity) and 0 <= sink < len(capacity)):
            raise IndexError("Flow endpoint out of range")
        _, matrix = capacity_matrix(capacity)
        return matrix, source, sink
    labels, matrix = capacity_matrix(capacity)
    return matrix, labels.index(source), labels.index(sink)


@overload
def ford_fulkerson(capacity: list[list[int]], source: int, sink: int) -> int: ...


@overload
def ford_fulkerson(capacity: WeightedInput[V], source: V, sink: V) -> int: ...


def ford_fulkerson(
    capacity: list[list[int]] | WeightedInput[V], source: V, sink: V
) -> int:
    """Compute maximum flow using Ford-Fulkerson (DFS).

    Args:
        capacity: Capacity matrix or weighted graph.
        source: Source vertex.
        sink: Sink vertex.

    Returns:
        The maximum flow value.

    Examples:
        >>> ford_fulkerson([[0, 10, 0], [0, 0, 10], [0, 0, 0]], 0, 2)
        10
    """
    capacity, start, end = _network(capacity, source, sink)
    return _augmenting_flow(capacity, start, end, breadth_first=False)


@overload
def edmonds_karp(capacity: list[list[int]], source: int, sink: int) -> int: ...


@overload
def edmonds_karp(capacity: WeightedInput[V], source: V, sink: V) -> int: ...


def edmonds_karp(
    capacity: list[list[int]] | WeightedInput[V], source: V, sink: V
) -> int:
    """Compute maximum flow using Edmonds-Karp (BFS).

    Args:
        capacity: Capacity matrix or weighted graph.
        source: Source vertex.
        sink: Sink vertex.

    Returns:
        The maximum flow value.

    Examples:
        >>> edmonds_karp([[0, 10, 0], [0, 0, 10], [0, 0, 0]], 0, 2)
        10
    """
    capacity, start, end = _network(capacity, source, sink)
    return _augmenting_flow(capacity, start, end, breadth_first=True)


def _dinic_bfs(
    capacity: list[list[int]],
    flow: list[list[int]],
    level: list[int],
    source: int,
    sink: int,
) -> bool:
    """BFS level graph construction for Dinic's algorithm.

    Args:
        capacity: Capacity matrix.
        flow: Current flow matrix.
        level: Level array (modified in place).
        source: Source vertex.
        sink: Sink vertex.

    Returns:
        True if sink is reachable from source.
    """
    vertices = len(capacity)
    queue = deque([source])
    level[source] = 0
    while queue:
        front = queue.popleft()
        for nxt in range(vertices):
            if level[nxt] == -1 and flow[front][nxt] < capacity[front][nxt]:
                level[nxt] = level[front] + 1
                queue.append(nxt)
    return level[sink] != -1


def _dinic_dfs(
    capacity: list[list[int]],
    flow: list[list[int]],
    level: list[int],
    idx: int,
    sink: int,
    work: list[int],
    current_flow: int,
) -> int:
    """DFS blocking flow for Dinic's algorithm.

    Args:
        capacity: Capacity matrix.
        flow: Current flow matrix.
        level: Level array.
        idx: Current vertex.
        sink: Sink vertex.
        work: Work pointer array.
        current_flow: Available flow.

    Returns:
        Flow pushed.
    """
    if idx == sink:
        return current_flow
    vertices = len(capacity)
    while work[idx] < vertices:
        nxt = work[idx]
        if level[nxt] == level[idx] + 1 and flow[idx][nxt] < capacity[idx][nxt]:
            available_flow = min(current_flow, capacity[idx][nxt] - flow[idx][nxt])
            tmp = _dinic_dfs(capacity, flow, level, nxt, sink, work, available_flow)
            if tmp > 0:
                flow[idx][nxt] += tmp
                flow[nxt][idx] -= tmp
                return tmp
        work[idx] += 1
    return 0


@overload
def dinic(capacity: list[list[int]], source: int, sink: int) -> int: ...


@overload
def dinic(capacity: WeightedInput[V], source: V, sink: V) -> int: ...


def dinic(capacity: list[list[int]] | WeightedInput[V], source: V, sink: V) -> int:
    """Compute maximum flow using Dinic's algorithm.

    Args:
        capacity: Capacity matrix or weighted graph.
        source: Source vertex.
        sink: Sink vertex.

    Returns:
        The maximum flow value.

    Examples:
        >>> dinic([[0, 10, 0], [0, 0, 10], [0, 0, 0]], 0, 2)
        10
    """
    capacity, start, end = _network(capacity, source, sink)
    if start == end:
        return 0
    vertices = len(capacity)
    flow = [[0] * vertices for _ in range(vertices)]
    ret = 0
    while True:
        level = [-1 for _ in range(vertices)]
        work = [0 for _ in range(vertices)]
        if not _dinic_bfs(capacity, flow, level, start, end):
            break
        while True:
            tmp = _dinic_dfs(
                capacity, flow, level, start, end, work, sum(capacity[start])
            )
            if tmp > 0:
                ret += tmp
            else:
                break
    return ret
