import unittest

from algorithms.graph import (
    Sudoku,
    count_islands,
    find_path_dfs,
    maze_search,
    num_islands_dfs,
    num_islands_unionfind,
    pacific_atlantic,
    shortest_distance,
    walls_and_gates,
)


class TestCountIslandsBfs(unittest.TestCase):
    def test_count_islands(self):
        grid_1 = [[1, 1, 1, 1, 0], [1, 1, 0, 1, 0], [1, 1, 0, 0, 0], [0, 0, 0, 0, 0]]
        self.assertEqual(1, count_islands(grid_1))
        grid_2 = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]
        self.assertEqual(3, count_islands(grid_2))
        grid_3 = [
            [1, 1, 1, 0, 0, 0],
            [1, 1, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 1],
            [0, 0, 1, 1, 0, 1],
            [0, 0, 1, 1, 0, 0],
        ]
        self.assertEqual(3, count_islands(grid_3))
        grid_4 = [
            [1, 1, 0, 0, 1, 1],
            [0, 0, 1, 1, 0, 0],
            [0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 0, 0],
        ]
        self.assertEqual(5, count_islands(grid_4))


class TestMazeSearchBfs(unittest.TestCase):
    def test_maze_search(self):
        grid_1 = [
            [1, 0, 1, 1, 1, 1],
            [1, 0, 1, 0, 1, 0],
            [1, 0, 1, 0, 1, 1],
            [1, 1, 1, 0, 1, 1],
        ]
        self.assertEqual(14, maze_search(grid_1))
        grid_2 = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
        self.assertEqual(-1, maze_search(grid_2))


class TestCountIslandsDfs(unittest.TestCase):
    def test_num_islands(self):
        self.assertEqual(
            1,
            num_islands_dfs(
                [[1, 1, 1, 1, 0], [1, 1, 0, 1, 0], [1, 1, 0, 0, 0], [0, 0, 0, 0, 0]]
            ),
        )
        self.assertEqual(
            3,
            num_islands_dfs(
                [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]
            ),
        )


class TestPacificAtlantic(unittest.TestCase):
    def test_pacific_atlantic(self):
        self.assertEqual(
            [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
            pacific_atlantic(
                [
                    [1, 2, 2, 3, 5],
                    [3, 2, 3, 4, 4],
                    [2, 4, 5, 3, 1],
                    [6, 7, 1, 4, 5],
                    [5, 1, 1, 2, 4],
                ]
            ),
        )


class TestSudoku(unittest.TestCase):
    def test_sudoku_solver(self):
        board = [["5", "3", "."], ["6", ".", "."], [".", "9", "8"]]
        test_obj = Sudoku(board, 3, 3)
        test_obj.solve()
        self.assertEqual(
            [["5", "3", "1"], ["6", "2", "4"], ["7", "9", "8"]], test_obj.board
        )


class TestWallsAndGates(unittest.TestCase):
    def test_walls_and_gates(self):
        rooms = [
            [float("inf"), -1, 0, float("inf")],
            [float("inf"), float("inf"), float("inf"), -1],
            [float("inf"), -1, float("inf"), -1],
            [0, -1, float("inf"), float("inf")],
        ]
        walls_and_gates(rooms)
        self.assertEqual(
            [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]], rooms
        )


class TestMazeSearchDfs(unittest.TestCase):
    def test_maze_search(self):
        maze_1 = [
            [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1],
            [1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
        ]
        self.assertEqual(37, find_path_dfs(maze_1))
        maze_2 = [
            [1, 0, 1, 1, 1, 1],
            [1, 0, 1, 0, 1, 0],
            [1, 0, 1, 0, 1, 1],
            [1, 1, 1, 0, 1, 1],
        ]
        self.assertEqual(14, find_path_dfs(maze_2))
        maze_3 = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
        self.assertEqual(-1, find_path_dfs(maze_3))


def test_empty_and_blocked_grids():
    for maze in ([], [[]], [[0]], [[0, 1]]):
        assert maze_search(maze) == find_path_dfs(maze) == -1
    assert count_islands([]) == num_islands_dfs([]) == 0
    assert shortest_distance([[2]]) == -1
    assert num_islands_unionfind([[0, 0], [0, 1], [0, 0], [0, 3]]) == [1, 1, 1, 2]


def test_rectangular_water_flow_and_long_corridor():
    for terrain in ([[1, 2, 3]], [[1], [2], [3]]):
        assert len(pacific_atlantic(terrain)) == 3
    rooms = [[0] + [9999] * 1100]
    walls_and_gates(rooms)
    assert rooms[0][-1] == 1100
