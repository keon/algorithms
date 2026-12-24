"""Small seeded networks check answers across storage formats and algorithms."""

from itertools import combinations
from math import inf
from random import Random

from algorithms.data_structures import EdgeList
from algorithms.graph import (
    Dijkstra,
    Kosaraju,
    Tarjan,
    a_star,
    all_pairs_shortest_path,
    bellman_ford_paths,
    bfs_traverse,
    dijkstra,
    dinic,
    edmonds_karp,
    ford_fulkerson,
    kruskal,
    maximum_flow_bfs,
    maximum_flow_dfs,
    prims_minimum_spanning,
    transitive_closure,
)


def test_small_networks():
    rng = Random(3917)
    for _ in range(20):
        n = rng.randrange(2, 8)
        vertices = range(n)
        edges = [
            (u, v, rng.randrange(9))
            for u in vertices
            for v in vertices
            if rng.random() < 0.3
        ]
        network = EdgeList(edges, vertices=vertices)
        # Exhaust all cuts separating vertex 0 from vertex n-1.
        cut = min(
            sum(w for u, v, w in edges if u in side and v not in side)
            for size in range(n - 1)
            for subset in combinations(range(1, n - 1), size)
            for side in [{0, *subset}]
        )
        costs = all_pairs_shortest_path(network)
        reachable = [[int(d != inf) for d in row] for row in costs]
        components = {
            frozenset(v for v in vertices if reachable[u][v] and reachable[v][u])
            for u in vertices
        }
        for graph in (
            network,
            network.to_adjacency_matrix(),
            network.to_adjacency_list(),
        ):
            for flow in (
                ford_fulkerson,
                edmonds_karp,
                dinic,
                maximum_flow_bfs,
                maximum_flow_dfs,
            ):
                assert flow(graph, 0, n - 1) == cut
            assert transitive_closure(graph) == reachable
            assert {frozenset(row) for row in Tarjan(graph).sccs} == components
            assert Kosaraju().kosaraju(graph) == len(components)
            for u in vertices:
                assert bfs_traverse(graph, u) == {
                    v for v in vertices if reachable[u][v]
                }
                assert Dijkstra(graph).dijkstra(u) == costs[u]
                assert bellman_ford_paths(graph, u)[0] == dict(enumerate(costs[u]))
                for v in vertices:
                    assert dijkstra(graph, u, v)[0] == costs[u][v]
                    assert a_star(graph, u, v, lambda _: 0)[1] == costs[u][v]

        # Ensure connectivity and deliberately allow parallel and negative edges.
        chain = [(i, i + 1, rng.randrange(-3, 8)) for i in range(n - 1)]
        undirected = EdgeList(edges + chain, directed=False)
        weight = kruskal(undirected)
        for graph in (
            undirected,
            undirected.to_adjacency_matrix(parallel="min"),
            undirected.to_adjacency_list(parallel="min"),
        ):
            assert kruskal(graph) == prims_minimum_spanning(graph) == weight
