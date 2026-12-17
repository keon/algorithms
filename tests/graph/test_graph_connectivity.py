import unittest

from algorithms.graph import (
    Tarjan,
    check_bipartite,
    check_digraph_strongly_connected,
    count_connected_number_of_component,
    cycle_detection,
    strongly_connected_components_kosaraju,
)


class TestTarjan(unittest.TestCase):
    """
    Test for the file tarjan.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_tarjan_example_1(self):
        # Graph from https://en.wikipedia.org/wiki/File:Scc.png
        example = {
            "A": ["B"],
            "B": ["C", "E", "F"],
            "C": ["D", "G"],
            "D": ["C", "H"],
            "E": ["A", "F"],
            "F": ["G"],
            "G": ["F"],
            "H": ["D", "G"],
        }

        g = Tarjan(example)
        self.assertEqual(g.sccs, [["F", "G"], ["C", "D", "H"], ["A", "B", "E"]])

    def test_tarjan_example_2(self):
        # Graph from https://en.wikipedia.org/wiki/Tarjan%27s_strongly_connected_components_algorithm#/media/File:Tarjan%27s_Algorithm_Animation.gif
        example = {
            "A": ["E"],
            "B": ["A"],
            "C": ["B", "D"],
            "D": ["C"],
            "E": ["B"],
            "F": ["B", "E", "G"],
            "G": ["F", "C"],
            "H": ["G", "H", "D"],
        }

        g = Tarjan(example)
        self.assertEqual(g.sccs, [["A", "B", "E"], ["C", "D"], ["F", "G"], ["H"]])


class TestCheckBipartite(unittest.TestCase):
    def test_check_bipartite(self):
        adj_list_1 = [[0, 0, 1], [0, 0, 1], [1, 1, 0]]
        self.assertEqual(True, check_bipartite(adj_list_1))
        adj_list_2 = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
        self.assertEqual(True, check_bipartite(adj_list_2))
        adj_list_3 = [[0, 1, 0, 0], [1, 0, 1, 1], [0, 1, 0, 1], [0, 1, 1, 0]]
        self.assertEqual(False, check_bipartite(adj_list_3))


class TestConnectedComponentInGraph(unittest.TestCase):
    """
    Class for testing different cases for connected components in graph
    """

    def test_count_connected_components(self):
        """
        Test Function that test the different cases of count connected
        components
         2----------0    1--------5      3
         |
         |
         4
             output = 3
        """
        expected_result = 3
        # adjacency list representation of graph
        adj_list = [[2], [5], [0, 4], [], [2], [1]]

        size = 5
        result = count_connected_number_of_component.count_components(adj_list, size)
        self.assertEqual(result, expected_result)

    def test_connected_components_with_empty_graph(self):
        """
        input :
        output : 0
        """
        adj_list = [[]]
        expected_result = 0
        size = 0
        result = count_connected_number_of_component.count_components(adj_list, size)
        self.assertEqual(result, expected_result)

    def test_connected_components_without_edges_graph(self):
        """
        input : 0          2             3          4
        output : 4
        """
        adj_list = [[0], [], [2], [3], [4]]
        size = 4
        expected_result = 4
        result = count_connected_number_of_component.count_components(adj_list, size)
        self.assertEqual(result, expected_result)


class TestDigraphStronglyConnected(unittest.TestCase):
    def test_digraph_strongly_connected(self):
        g1 = check_digraph_strongly_connected.Graph(5)
        g1.add_edge(0, 1)
        g1.add_edge(1, 2)
        g1.add_edge(2, 3)
        g1.add_edge(3, 0)
        g1.add_edge(2, 4)
        g1.add_edge(4, 2)
        self.assertTrue(g1.is_strongly_connected())

        g2 = check_digraph_strongly_connected.Graph(4)
        g2.add_edge(0, 1)
        g2.add_edge(1, 2)
        g2.add_edge(2, 3)
        self.assertFalse(g2.is_strongly_connected())


class TestCycleDetection(unittest.TestCase):
    def test_cycle_detection_with_cycle(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["F"],
            "D": ["E", "F"],
            "E": ["B"],
            "F": [],
        }
        self.assertTrue(cycle_detection.contains_cycle(graph))

    def test_cycle_detection_with_no_cycle(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D", "E"],
            "C": ["F"],
            "D": ["E"],
            "E": [],
            "F": [],
        }
        self.assertFalse(cycle_detection.contains_cycle(graph))


class TestStronglyConnectedComponentsKosaraju(unittest.TestCase):
    def test_kosaraju_algorithm(self):
        vertices = 6
        adj = [[2], [0], [3], [1, 4], [5], [4]]

        result = (
            strongly_connected_components_kosaraju.Kosaraju()
            .kosaraju(vertices, adj)
        )

        # Expected result: 2 strongly connected components
        self.assertEqual(result, 2)
