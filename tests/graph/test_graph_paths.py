import unittest

from algorithms.graph import (
    all_pairs_shortest_path,
    bellman_ford,
    find_path,
    ladder_length,
    path_between_two_vertices_in_digraph,
    prims_minimum_spanning,
)
from algorithms.graph.dijkstra import Dijkstra


class TestDijkstra(unittest.TestCase):
    def test_dijkstra(self):
        g = Dijkstra(9)
        g.graph = [
            [0, 4, 0, 0, 0, 0, 0, 8, 0],
            [4, 0, 8, 0, 0, 0, 0, 11, 0],
            [0, 8, 0, 7, 0, 4, 0, 0, 2],
            [0, 0, 7, 0, 9, 14, 0, 0, 0],
            [0, 0, 0, 9, 0, 10, 0, 0, 0],
            [0, 0, 4, 14, 10, 0, 2, 0, 0],
            [0, 0, 0, 0, 0, 2, 0, 1, 6],
            [8, 11, 0, 0, 0, 0, 1, 0, 7],
            [0, 0, 2, 0, 0, 0, 6, 7, 0],
        ]

        self.assertEqual(g.dijkstra(0), [0, 4, 12, 19, 21, 11, 9, 8, 14])


class TestAllPairsShortestPath(unittest.TestCase):
    def test_all_pairs_shortest_path(self):
        graph = [
            [0, 0.1, 0.101, 0.142, 0.277],
            [0.465, 0, 0.191, 0.192, 0.587],
            [0.245, 0.554, 0, 0.333, 0.931],
            [1.032, 0.668, 0.656, 0, 0.151],
            [0.867, 0.119, 0.352, 0.398, 0],
        ]
        result = all_pairs_shortest_path(graph)

        self.assertEqual(
            result,
            [
                [0, 0.1, 0.101, 0.142, 0.277],
                [0.436, 0, 0.191, 0.192, 0.34299999999999997],
                [0.245, 0.345, 0, 0.333, 0.484],
                [0.706, 0.27, 0.46099999999999997, 0, 0.151],
                [0.5549999999999999, 0.119, 0.31, 0.311, 0],
            ],
        )


class TestBellmanFord(unittest.TestCase):
    def test_bellman_ford(self):
        graph1 = {
            "a": {"b": 6, "e": 7},
            "b": {"c": 5, "d": -4, "e": 8},
            "c": {"b": -2},
            "d": {"a": 2, "c": 7},
            "e": {"b": -3},
        }
        self.assertEqual(True, bellman_ford(graph1, "a"))
        graph2 = {
            "a": {"d": 3, "e": 4},
            "b": {"a": 7, "e": 2},
            "c": {"a": 12, "d": 9, "e": 11},
            "d": {"c": 5, "e": 11},
            "e": {"a": 7, "b": 5, "d": 1},
        }
        self.assertEqual(True, bellman_ford(graph2, "a"))


class PrimsMinimumSpanning(unittest.TestCase):
    def test_prim_spanning(self):
        graph1 = {
            1: [[3, 2], [8, 3]],
            2: [[3, 1], [5, 4]],
            3: [[8, 1], [2, 4], [4, 5]],
            4: [[5, 2], [2, 3], [6, 5]],
            5: [[4, 3], [6, 4]],
        }
        self.assertEqual(14, prims_minimum_spanning(graph1))
        graph2 = {
            1: [[7, 2], [6, 4]],
            2: [[7, 1], [9, 4], [6, 3]],
            3: [[8, 4], [6, 2]],
            4: [[6, 1], [9, 2], [8, 3]],
        }
        self.assertEqual(19, prims_minimum_spanning(graph2))


class TestFindPath(unittest.TestCase):
    def test_find_all_paths(self):
        graph = {
            "A": ["B", "C"],
            "B": ["C", "D"],
            "C": ["D", "F"],
            "D": ["C"],
            "E": ["F"],
            "F": ["C"],
        }

        paths = find_path.find_all_path(graph, "A", "F")
        print(paths)
        self.assertEqual(
            sorted(paths),
            sorted(
                [
                    ["A", "C", "F"],
                    ["A", "B", "C", "F"],
                    ["A", "B", "D", "C", "F"],
                ]
            ),
        )


class TestPathBetweenTwoVertices(unittest.TestCase):
    def test_node_is_reachable(self):
        g = path_between_two_vertices_in_digraph.Graph(4)
        g.add_edge(0, 1)
        g.add_edge(0, 2)
        g.add_edge(1, 2)
        g.add_edge(2, 0)
        g.add_edge(2, 3)
        g.add_edge(3, 3)

        self.assertTrue(g.is_reachable(1, 3))
        self.assertFalse(g.is_reachable(3, 1))


class TestWordLadder(unittest.TestCase):
    def test_ladder_length(self):

        # hit -> hot -> dot -> dog -> cog
        self.assertEqual(
            5, ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
        )

        # pick -> sick -> sink -> sank -> tank == 5
        self.assertEqual(
            5, ladder_length("pick", "tank", ["tock", "tick", "sank", "sink", "sick"])
        )

        # live -> life == 1, no matter what is the word_list.
        self.assertEqual(1, ladder_length("live", "life", ["hoho", "luck"]))

        # 0 length from ate -> ate
        self.assertEqual(0, ladder_length("ate", "ate", []))

        # not possible to reach !
        self.assertEqual(-1, ladder_length("rahul", "coder", ["blahh", "blhah"]))


def test_ladder_does_not_consume_dictionary():
    words = ["hot", "dot", "dog", "lot", "log"]
    assert ladder_length("hit", "cog", words) == 5
    assert words == ["hot", "dot", "dog", "lot", "log"]
