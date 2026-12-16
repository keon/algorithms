"""Run the same graph problems against each storage representation."""

from itertools import combinations
from math import inf

import pytest

from algorithms import Graph
from algorithms.data_structures import (
    AdjacencyList,
    AdjacencyMatrix,
    DirectedGraph,
    EdgeList,
    GraphLike,
    WeightedGraphLike,
)
from algorithms.graph import (
    Dijkstra,
    KahnsSolution,
    Kosaraju,
    Tarjan,
    a_star,
    all_pairs_shortest_path,
    bellman_ford,
    bellman_ford_paths,
    bfs_traverse,
    check_bipartite,
    clone_graph,
    clone_graph1,
    clone_graph2,
    contains_cycle,
    count_components,
    dfs_traverse,
    dfs_traverse_recursive,
    dijkstra,
    dinic,
    edmonds_karp,
    find_all_cliques,
    find_all_path,
    find_shortest_path,
    ford_fulkerson,
    is_reachable,
    is_strongly_connected,
    iterating_markov_chain,
    kruskal,
    max_matching,
    maximum_flow_bfs,
    maximum_flow_dfs,
    next_state,
    prims_minimum_spanning,
    reconstruct_shortest_path,
    top_sort,
    top_sort_recursive,
    topological_sort,
    transitive_closure,
)
from algorithms.graph.check_digraph_strongly_connected import Graph as Connectivity
from algorithms.graph.find_path import find_path
from algorithms.graph.path_between_two_vertices_in_digraph import Graph as Reachability
from algorithms.graph.transitive_closure_dfs import Graph as Closure


@pytest.fixture(params=[AdjacencyList, AdjacencyMatrix, EdgeList])
def build(request):
    def make(edges, *, vertices=(), directed=True):
        graph = request.param(directed=directed)
        for vertex in vertices:
            graph.add_vertex(vertex)
        for edge in edges:
            graph.add_edge(*edge)
        return graph

    return make


def test_conversions_preserve_identity_order_and_weights(build):
    graph = build([("a", 0, 0), (0, 0, -1)], vertices=["isolated"], directed=False)
    assert isinstance(graph, GraphLike)
    assert isinstance(graph, WeightedGraphLike)
    for convert in (
        graph.to_edge_list,
        graph.to_adjacency_list,
        graph.to_adjacency_matrix,
    ):
        copy = convert()
        assert not copy.directed
        assert list(copy.vertices()) == ["isolated", "a", 0]
        assert list(copy.neighbors("isolated")) == []
        assert list(copy.weighted_neighbors("a")) == [(0, 0)]
        assert dict(copy.weighted_neighbors(0)) == {"a": 0, 0: -1}
        assert len(list(copy.iter_edges())) == 2
        copy.add_edge("a", "new")
        assert "new" not in graph.vertices()
    with pytest.raises(ValueError):
        graph.add_edge(0, 5, inf)


def test_matrix_conventions_and_validations():
    legacy = AdjacencyMatrix.from_matrix([[0, 2], [0, 0]], vertices="ab", missing=0)
    assert legacy.matrix == [[inf, 2], [inf, inf]]
    graph = AdjacencyMatrix.from_matrix([[inf, 0], [inf, inf]], vertices="ab")
    assert Dijkstra(graph).dijkstra("a") == [0, 0]
    assert Dijkstra(2).dijkstra(0) == [0, inf]
    assert list(graph.neighbors("a")) == ["b"]
    with pytest.raises(ValueError):
        AdjacencyMatrix.from_matrix([[1, 2]], vertices="ab")
    with pytest.raises(ValueError):
        AdjacencyMatrix.from_matrix([[inf, 1], [2, inf]], vertices="ab", directed=False)
    with pytest.raises(ValueError):
        Graph({"a": {"b": 1}, "b": {"a": 2}}, directed=False)


def test_parallel_edges_require_a_conversion_policy():
    graph = EdgeList([("s", "t", 8), ("s", "t", 2)])
    assert dijkstra(graph, "s", "t") == (2, ["s", "t"])
    assert dinic(graph, "s", "t") == 10
    assert list(graph.to_edge_list().iter_edges()) == list(graph.iter_edges())
    for convert in (graph.to_adjacency_list, graph.to_adjacency_matrix):
        with pytest.raises(ValueError, match="Parallel"):
            convert()
        for policy, value in (("min", 2), ("max", 8), ("sum", 10)):
            assert list(convert(parallel=policy).weighted_neighbors("s")) == [
                ("t", value)
            ]
    graph.add_edge("t", "u")
    assert list(graph.neighbors("t")) == ["u"]
    parallel = EdgeList([(1, 2), (2, 1)], directed=False)
    assert contains_cycle(parallel)
    assert parallel.to_adjacency_list(parallel="sum")[2][1] == 2


def test_paths_with_ties_dead_ends_and_zero_labels(build):
    graph = build(
        [("s", "dead", 0), ("s", 1, 0), (1, 0, 2), (0, "", 1)],
        vertices=["s", "dead", 1, 0, "", "isolated"],
    )
    for traverse in (bfs_traverse, dfs_traverse, dfs_traverse_recursive):
        assert traverse(graph, "s") == {"s", "dead", 1, 0, ""}
    path = ["s", 1, 0]
    assert find_path(graph, "s", 0) == path
    assert find_shortest_path(graph, "s", 0) == path
    assert find_all_path(graph, "s", 0) == [path]
    assert is_reachable(graph, "s", 0)
    assert not Reachability(graph).is_reachable("s", "isolated")
    assert dijkstra(graph, "s", 0) == (2, path)
    assert dijkstra(graph, "s", "") == (3, [*path, ""])
    assert dijkstra(graph, "s", "isolated") == (inf, [])
    assert a_star(graph, "s", 0, lambda _: 0) == (path, 2)
    expected = [0, 0, 0, 2, 3, inf]
    assert Dijkstra(graph).dijkstra("s") == expected
    assert all_pairs_shortest_path(graph)[0] == expected
    assert bellman_ford(graph, "s")
    distances, parent, negative = bellman_ford_paths(graph, "s")
    assert not negative
    assert [distances[v] for v in graph.vertices()] == expected
    assert reconstruct_shortest_path(parent, "s", 0) == path


def test_negative_weights_and_unreachable_cycle(build):
    graph = build([(1, 2, -3), (3, 4, -2), (4, 3, 1)])
    assert bellman_ford_paths(graph, 1)[0][2] == -3
    assert not bellman_ford(graph, 3)
    assert all_pairs_shortest_path(graph)[0][1] == -3
    with pytest.raises(ValueError):
        dijkstra(graph, 1, 2)
    with pytest.raises(ValueError):
        Dijkstra(graph).dijkstra(1)
    with pytest.raises(ValueError):
        a_star(graph, 1, 2, lambda _: 0)


def test_connected_components_and_closure(build):
    graph = build([("a", "b"), ("b", "a"), ("b", "c")], vertices=["x", "a", "b", "c"])
    expected = [[1, 0, 0, 0], [0, 1, 1, 1], [0, 1, 1, 1], [0, 0, 0, 1]]
    assert transitive_closure(graph) == expected
    assert Closure(graph).transitive_closure() == expected
    assert count_components(graph) == 2
    assert contains_cycle(graph)
    assert not is_strongly_connected(graph)
    assert Kosaraju().kosaraju(graph) == 3
    assert {frozenset(row) for row in Tarjan(graph).sccs} == {
        frozenset("x"),
        frozenset("ab"),
        frozenset("c"),
    }
    graph.add_edge("c", "x")
    graph.add_edge("x", "a")
    assert Connectivity(graph).is_strongly_connected()
    assert Kosaraju().kosaraju(graph) == 1
    assert len(Tarjan(graph).sccs) == 1


def test_topological_order_and_cycles(build):
    edges = [("s", 0), ("s", 2), (0, 2), (2, "t")]
    graph = build(edges, vertices=["x"])
    assert not contains_cycle(graph)
    for algorithm in (
        topological_sort,
        KahnsSolution().topological_sort,
        top_sort,
        top_sort_recursive,
    ):
        result = algorithm(graph)
        assert len(result) == len(set(result)) == 5
        if algorithm in (top_sort, top_sort_recursive):
            result.reverse()
        assert all(result.index(u) < result.index(v) for u, v in edges)
    graph.add_edge("t", "s")
    assert contains_cycle(graph)
    assert KahnsSolution().topological_sort(graph) == []
    for algorithm in (topological_sort, top_sort, top_sort_recursive):
        with pytest.raises(ValueError):
            algorithm(graph)


def test_undirected_graphs(build):
    graph = build([("a", 1, 0), (1, 2, -1), (2, "d", 5)], directed=False)
    assert check_bipartite(graph)
    assert not contains_cycle(graph)
    graph.add_edge("a", 2, 2)
    assert not check_bipartite(graph)
    assert contains_cycle(graph)
    assert kruskal(graph) == prims_minimum_spanning(graph) == 4
    assert len(max_matching(graph)) == 2
    assert {frozenset(c) for c in find_all_cliques(graph)} == {
        frozenset(("a", 1, 2)),
        frozenset((2, "d")),
    }


def test_all_flow_variants(build):
    graph = build(
        [("s", "a", 3), ("a", "b", 1), ("s", "b", 1), ("b", "t", 2), ("a", "t", 1)],
        vertices="sabt",
    )
    for solve in (dinic, edmonds_karp, ford_fulkerson):
        assert solve(graph, "s", "t") == 3
    assert maximum_flow_bfs(graph) == maximum_flow_dfs(graph) == 3
    graph.add_edge("b", "a", 0.5)
    with pytest.raises(ValueError):
        dinic(graph, "s", "t")


def test_clones_and_markov_chain(build):
    graph = build([(0, 1), (1, 0)], vertices=[0, 1, 2])
    assert next_state(graph, 0) == 1
    states = iterating_markov_chain(graph, 0)
    assert [next(states) for _ in range(3)] == [1, 0, 1]
    for clone in (clone_graph, clone_graph1, clone_graph2):
        copy = clone(graph)
        assert type(copy) is type(graph)
        assert list(copy.vertices()) == [0, 1, 2]
        assert list(copy.iter_edges()) == list(graph.iter_edges())
        copy.add_edge(2, 1)
        assert list(graph.neighbors(2)) == []


def test_object_graph_and_mapping_compatibility():
    graph = DirectedGraph({"x": [], "a": ["b"], "b": ["c"]})
    assert list(graph.vertices()) == ["x", "a", "b", "c"]
    assert dijkstra(graph, "a", "c") == (2, ["a", "b", "c"])
    assert bfs_traverse(graph, "a") == {"a", "b", "c"}
    assert count_components(graph) == 2
    assert graph.to_adjacency_list()["b"] == {"c": 1}
    assert not contains_cycle({"s": ["t"]})
    assert top_sort({"s": ["t"]}) == ["t", "s"]
    assert find_path({"a": ["dead", "b"], "b": ["c"]}, "a", "c") == ["a", "b", "c"]


def test_matching_against_exhaustive_search():
    def optimum(vertices, edges):
        if not vertices:
            return 0
        u = min(vertices)
        best = optimum(vertices - {u}, edges)
        for v in vertices:
            if (u, v) in edges:
                best = max(best, 1 + optimum(vertices - {u, v}, edges))
        return best

    pairs = list(combinations(range(5), 2))
    for mask in range(1 << len(pairs)):
        edges = {pair for i, pair in enumerate(pairs) if mask & (1 << i)}
        result = max_matching(5, sorted(edges))
        assert len(result) == optimum(set(range(5)), edges)
        assert set(result) <= edges
        assert len({v for pair in result for v in pair}) == 2 * len(result)


def test_named_flow_endpoints_and_disconnected_mst(build):
    graph = build([("a", "t", 3), ("s", "a", 5)], vertices=["t", "s", "a"])
    for solve in (maximum_flow_bfs, maximum_flow_dfs):
        assert solve(graph, "s", "t") == 3
        assert solve(graph, "t", "s") == 0
        assert solve(graph, "s", "s") == 0
    isolated = build([(0, 1, 2)], vertices=[0, 1, 2], directed=False)
    for solve in (kruskal, prims_minimum_spanning):
        with pytest.raises(ValueError, match="connected"):
            solve(isolated)


def test_zero_weight_loop_and_empty_graph(build):
    empty = build([])
    assert not contains_cycle(empty)
    assert not transitive_closure(empty)
    assert count_components(empty) == 0
    assert topological_sort(empty) == []
    assert max_matching(empty) == []
    loop = build([("u", "u", 0)], directed=False)
    assert contains_cycle(loop)
    assert not check_bipartite(loop)
    assert len(list(loop.to_edge_list().iter_edges())) == 1
    assert max_matching(loop) == []


def test_structural_protocols_without_inheritance():
    class Neighbors:
        def vertices(self):
            return ("a", "b")

        def neighbors(self, vertex):
            return ("b",) if vertex == "a" else ()

    class Weighted(Neighbors):
        def weighted_neighbors(self, vertex):
            return ((v, 2.5) for v in self.neighbors(vertex))

    assert bfs_traverse(Neighbors(), "a") == {"a", "b"}
    assert dijkstra(Weighted(), "a", "b") == (2.5, ["a", "b"])


def test_legacy_mutable_adjacency_includes_sinks():
    graph = Graph()
    graph.adj["s"] = {"t": 0}
    assert list(graph.vertices()) == ["s", "t"]
    assert graph.nodes() == {"s", "t"}
    assert bellman_ford(graph, "s")
    assert all_pairs_shortest_path(graph) == [[0, 0], [inf, 0]]
    assert graph.to_adjacency_matrix().matrix == [[inf, 0], [inf, inf]]


def test_early_goal_cannot_mask_a_negative_edge(build):
    graph = build([("s", "t", 1), ("s", "b", 3), ("b", "t", -5)])
    with pytest.raises(ValueError):
        a_star(graph, "s", "t", lambda _: 0)
    assert bellman_ford_paths(graph, "s")[0]["t"] == -2


def test_explicit_nodes_match_their_converted_views():
    original = DirectedGraph({"t": [], "a": ["t"], "s": ["a"]})
    for graph in (
        original,
        original.to_adjacency_list(),
        original.to_adjacency_matrix(),
        original.to_edge_list(),
    ):
        assert topological_sort(graph) == ["s", "a", "t"]
        assert top_sort(graph) == ["t", "a", "s"]
        assert Kosaraju().kosaraju(graph) == len(Tarjan(graph).sccs) == 3
        assert a_star(graph, "s", "t", lambda _: 0) == (["s", "a", "t"], 2)
        assert all_pairs_shortest_path(graph)[2][0] == 2
        assert transitive_closure(graph)[2] == [1, 1, 1]
        assert bellman_ford_paths(graph, "s")[0]["t"] == 2
        assert Dijkstra(graph).dijkstra("s") == [2, 1, 0]
        assert check_bipartite(graph)
        assert len(max_matching(graph)) == 1
        assert len(find_all_cliques(graph)) == 2
        assert prims_minimum_spanning(graph) == kruskal(graph) == 2
        assert next_state(graph, "s") == "a"
        for flow in (
            edmonds_karp,
            ford_fulkerson,
            dinic,
            maximum_flow_bfs,
            maximum_flow_dfs,
        ):
            assert flow(graph, "s", "t") == 1
        assert dfs_traverse(clone_graph(graph), "s") == {"s", "a", "t"}
