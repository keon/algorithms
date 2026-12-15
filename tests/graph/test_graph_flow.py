import unittest

from algorithms.graph import (
    dinic,
    edmonds_karp,
    ford_fulkerson,
    maximum_flow_bfs,
    maximum_flow_dfs,
)


class TestMaximumFlow(unittest.TestCase):
    """
    Test for the file maximum_flow.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_ford_fulkerson(self):
        capacity = [
            [0, 10, 10, 0, 0, 0, 0],
            [0, 0, 2, 0, 4, 8, 0],
            [0, 0, 0, 0, 0, 9, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 10],
            [0, 0, 0, 0, 6, 0, 10],
            [0, 0, 0, 0, 0, 0, 0],
        ]
        self.assertEqual(19, ford_fulkerson(capacity, 0, 6))

    def test_edmonds_karp(self):
        capacity = [
            [0, 10, 10, 0, 0, 0, 0],
            [0, 0, 2, 0, 4, 8, 0],
            [0, 0, 0, 0, 0, 9, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 10],
            [0, 0, 0, 0, 6, 0, 10],
            [0, 0, 0, 0, 0, 0, 0],
        ]
        self.assertEqual(19, edmonds_karp(capacity, 0, 6))

    def dinic(self):
        capacity = [
            [0, 10, 10, 0, 0, 0, 0],
            [0, 0, 2, 0, 4, 8, 0],
            [0, 0, 0, 0, 0, 9, 0],
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 10],
            [0, 0, 0, 0, 6, 0, 10],
            [0, 0, 0, 0, 0, 0, 0],
        ]
        self.assertEqual(19, dinic(capacity, 0, 6))


class TestMaximumFlowBfs(unittest.TestCase):
    """
    Test for the file def maximum_flow_bfs.py
    Arguments:
        unittest {[type]} -- [description]
    """

    def test_maximum_flow_bfs(self):
        graph = [
            [0, 16, 13, 0, 0, 0],
            [0, 0, 10, 12, 0, 0],
            [0, 4, 0, 0, 14, 0],
            [0, 0, 9, 0, 0, 20],
            [0, 0, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0],
        ]
        maximum_flow = maximum_flow_bfs(graph)

        self.assertEqual(maximum_flow, 23)


class TestMaximumFlowDfs(unittest.TestCase):
    """
    Test for the file def maximum_flow_dfs.py
    Arguments:
        unittest {[type]} -- [description]
    """

    def test_maximum_flow_dfs(self):
        graph = [
            [0, 16, 13, 0, 0, 0],
            [0, 0, 10, 12, 0, 0],
            [0, 4, 0, 0, 14, 0],
            [0, 0, 9, 0, 0, 20],
            [0, 0, 0, 7, 0, 4],
            [0, 0, 0, 0, 0, 0],
        ]
        maximum_flow = maximum_flow_dfs(graph)

        self.assertEqual(maximum_flow, 23)
