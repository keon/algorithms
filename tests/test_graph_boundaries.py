"""Regression cases for graph algorithms with uncommon vertex and edge layouts."""

import pytest

from algorithms.data_structures.graph import DirectedGraph
from algorithms.graph.bellman_ford import (
    bellman_ford,
    bellman_ford_paths,
    reconstruct_shortest_path,
)
from algorithms.graph.check_bipartite import check_bipartite
from algorithms.graph.clone_graph import (
    UndirectedGraphNode,
    clone_graph,
    clone_graph1,
    clone_graph2,
)
from algorithms.graph.dijkstra_heapq import dijkstra
from algorithms.graph.markov_chain import iterating_markov_chain
from algorithms.graph.maximum_flow import dinic, edmonds_karp, ford_fulkerson
from algorithms.graph.maximum_flow_bfs import maximum_flow_bfs
from algorithms.graph.maximum_flow_dfs import maximum_flow_dfs
from algorithms.graph.prims_minimum_spanning import prims_minimum_spanning
from algorithms.graph.sudoku_solver import Sudoku
from algorithms.graph.tarjan import Tarjan
from algorithms.matrix.sudoku_validator import valid_solution_hashtable


def test_sink_only_vertices():
    graph = DirectedGraph()
    graph.add_edge("s", "t")
    assert graph.adjacency_list["s"] == ["t"]
    assert graph.adjacency_list["t"] == []
    assert Tarjan({"s": ["t"]}).sccs == [["t"], ["s"]]
    weighted = {"s": {"t": 3}}
    assert bellman_ford(weighted, "s")
    assert bellman_ford_paths(weighted, "s") == (
        {"s": 0, "t": 3},
        {"s": None, "t": "s"},
        False,
    )
    assert dijkstra(weighted, "s") == (3, ["s", "t"])
    assert dijkstra(weighted, "s", "x") == (float("inf"), [])


def test_bipartite_checks_all_components():
    assert check_bipartite([])
    assert not check_bipartite(
        [
            [0, 0, 0, 0],
            [0, 0, 1, 1],
            [0, 1, 0, 1],
            [0, 1, 1, 0],
        ]
    )


def test_prim_with_noncomparable_labels():
    graph = {"a": [[2, "b"], [2, 0]], "b": [[2, "a"]], 0: [[2, "a"]]}
    assert prims_minimum_spanning(graph) == 4
    with pytest.raises(ValueError):
        prims_minimum_spanning({"a": [], "b": []})


def test_flow_rerouting_and_degenerate_networks():
    # Each traversal order can pick a different first matching edge.
    for flexible, constrained, shared in [(1, 2, 3), (2, 1, 4)]:
        graph = [[0] * 6 for _ in range(6)]
        for u, v in [
            (0, 1),
            (0, 2),
            (flexible, 3),
            (flexible, 4),
            (constrained, shared),
            (3, 5),
            (4, 5),
        ]:
            graph[u][v] = 1
        for flow in (maximum_flow_bfs, maximum_flow_dfs):
            assert flow(graph) == 2
            assert flow([[0]]) == 0
        for flow in (dinic, edmonds_karp, ford_fulkerson):
            assert flow(graph, 0, 5) == 2
            assert flow([[0]], 0, 0) == 0
            assert flow([[0, 2**100], [0, 0]], 0, 1) == 2**100


def test_clones_preserve_identity_in_cycles():
    a, b = UndirectedGraphNode(1), UndirectedGraphNode(1)
    a.add_neighbor(b)
    b.add_neighbor(a)
    for clone in (clone_graph, clone_graph1, clone_graph2):
        copy = clone(a)
        assert copy is not a
        assert copy.neighbors[0] is not b
        assert copy.neighbors[0].neighbors[0] is copy


def test_paths_and_deterministic_chain():
    assert reconstruct_shortest_path({"b": "a"}, "a", "b") == ["a", "b"]
    assert reconstruct_shortest_path({"b": "b"}, "a", "b") == []
    steps = iterating_markov_chain({0: {1: 1.0}, 1: {0: 1.0}}, 0)
    assert [next(steps) for _ in range(4)] == [1, 0, 1, 0]


def test_sudoku_rejects_conflicts_and_restores_unsolvable_board():
    assert not Sudoku([["1", "1"]], 1, 2).solve()
    board = [list("1234567.."), list(".......8."), list(".........")]
    original = [row.copy() for row in board]
    solver = Sudoku(board, 3, 9)
    assert not solver.solve()
    assert board == original
    assert not solver.solve()
    assert not valid_solution_hashtable([])
    assert not valid_solution_hashtable([[10] * 9 for _ in range(9)])


def test_sat_contradiction_and_empty_formula():
    from algorithms.graph.satisfiability import solve_sat

    x = ("x", False)
    negated = ("x", True)
    assert solve_sat([(x, x), (negated, negated)]) is None
    assert solve_sat([]) == {}


def test_none_can_be_a_source_target_or_intermediate_vertex():
    from algorithms.data_structures.graph import Graph

    rows = {"s": {None: 4}, None: {"t": 2}, "x": {}, "t": {}}
    graph = Graph(rows)
    for g in (rows, graph, graph.to_adjacency_matrix(), graph.to_edge_list()):
        assert dijkstra(g, "s", None) == (4, ["s", None])
        assert dijkstra(g, "s") == (6, ["s", None, "t"])
        assert dijkstra(g, "x", None) == (float("inf"), [])
        for source in ("s", None):
            _, prev, cycle = bellman_ford_paths(g, source)
            assert not cycle
            assert (
                reconstruct_shortest_path(prev, source, "t")
                == dijkstra(g, source, "t")[1]
            )
            assert reconstruct_shortest_path(prev, source, "x") == []
        for flow in (maximum_flow_bfs, maximum_flow_dfs):
            assert flow(g) == flow(g, None, "t") == 2
            assert flow(g, "s", None) == 4
    assert dijkstra({"s": {"t": 1}}, "s", None) == (1, ["s", "t"])


def test_flow_validates_and_preserves_capacity_matrices():
    capacity = [[0, 3], [0, 0]]
    for flow in (
        maximum_flow_bfs,
        maximum_flow_dfs,
        ford_fulkerson,
        edmonds_karp,
        dinic,
    ):
        assert flow(capacity, 0, 1) == 3
        assert capacity == [[0, 3], [0, 0]]
        with pytest.raises(ValueError):
            flow([[0, -1], [0, 0]], 0, 1)
        with pytest.raises(ValueError):
            flow([[0], [0, 0]], 0, 1)
    for flow in (maximum_flow_bfs, maximum_flow_dfs):
        assert flow(capacity, None, None) == 3
    for flow in (ford_fulkerson, edmonds_karp, dinic):
        with pytest.raises(IndexError):
            flow(capacity, -1, 1)


def test_path_search_handles_shared_one_shot_rows():
    from algorithms.graph.find_path import find_all_path, find_shortest_path

    rows = {1: [2, 3], 2: [3], 3: [1, 4]}
    assert find_all_path({k: iter(v) for k, v in rows.items()}, 1, 4) == [
        [1, 2, 3, 4],
        [1, 3, 4],
    ]
    assert find_shortest_path(rows, 1, 4, [0]) == [0, 1, 3, 4]
    assert find_shortest_path(rows, 4, 1) is None


def test_island_search_on_ragged_and_deep_grids():
    from algorithms.graph.count_islands_bfs import count_islands
    from algorithms.graph.count_islands_dfs import num_islands

    grid = [[], [1, 0, 1], [1], [], [1] * 1500]
    assert count_islands(grid) == 3
    assert num_islands(grid) == 3
    assert not any(map(any, grid))


def test_sudoku_validator_requires_full_shape_but_solver_allows_partial_boards():
    from algorithms.map.valid_sudoku import is_valid_sudoku

    board = [["."] * 9 for _ in range(9)]
    assert is_valid_sudoku(board)
    board[0][0] = "0"
    assert not is_valid_sudoku(board)
    assert not is_valid_sudoku([["1"]])
    assert Sudoku([["1"]], 1, 1).solve()
    with pytest.raises(ValueError):
        Sudoku([["1"]], 1, 2)
