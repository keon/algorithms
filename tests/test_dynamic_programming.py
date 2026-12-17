import unittest

from algorithms.dynamic_programming import (
    Item,
    Job,
    climb_stairs,
    climb_stairs_optimized,
    combination_sum_bottom_up,
    combination_sum_topdown,
    count,
    edit_distance,
    egg_drop,
    fib_iter,
    fib_list,
    fib_recursive,
    find_k_factor,
    get_maximum_value,
    hosoya_testing,
    house_robber,
    int_divide,
    longest_increasing_subsequence,
    max_profit_naive,
    max_profit_optimized,
    planting_trees,
    regex_matching,
    schedule,
)


class TestBuySellStock(unittest.TestCase):
    def test_max_profit_naive(self):
        self.assertEqual(max_profit_naive([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(max_profit_naive([7, 6, 4, 3, 1]), 0)

    def test_max_profit_optimized(self):
        self.assertEqual(max_profit_optimized([7, 1, 5, 3, 6, 4]), 5)
        self.assertEqual(max_profit_optimized([7, 6, 4, 3, 1]), 0)


class TestClimbingStairs(unittest.TestCase):
    def test_climb_stairs(self):
        self.assertEqual(climb_stairs(2), 2)
        self.assertEqual(climb_stairs(10), 89)

    def test_climb_stairs_optimized(self):
        self.assertEqual(climb_stairs_optimized(2), 2)
        self.assertEqual(climb_stairs_optimized(10), 89)


class TestCoinChange(unittest.TestCase):
    def test_count(self):
        self.assertEqual(count([1, 2, 3], 4), 4)
        self.assertEqual(count([2, 5, 3, 6], 10), 5)


class TestCombinationSum(unittest.TestCase):
    def test_combination_sum_topdown(self):
        self.assertEqual(combination_sum_topdown([1, 2, 3], 4), 7)

    def test_combination_sum_bottom_up(self):
        self.assertEqual(combination_sum_bottom_up([1, 2, 3], 4), 7)


class TestEditDistance(unittest.TestCase):
    def test_edit_distance(self):
        self.assertEqual(edit_distance("food", "money"), 4)
        self.assertEqual(edit_distance("horse", "ros"), 3)


class TestEggDrop(unittest.TestCase):
    def test_egg_drop(self):
        self.assertEqual(egg_drop(1, 2), 2)
        self.assertEqual(egg_drop(2, 6), 3)
        self.assertEqual(egg_drop(3, 14), 4)


class TestFib(unittest.TestCase):
    def test_fib_recursive(self):
        self.assertEqual(fib_recursive(10), 55)
        self.assertEqual(fib_recursive(30), 832040)

    def test_fib_list(self):
        self.assertEqual(fib_list(10), 55)
        self.assertEqual(fib_list(30), 832040)

    def test_fib_iter(self):
        self.assertEqual(fib_iter(10), 55)
        self.assertEqual(fib_iter(30), 832040)


class TestHosoyaTriangle(unittest.TestCase):
    """[summary]
    Test for the file hosoya_triangle

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_hosoya(self):
        self.assertEqual([1], hosoya_testing(1))
        self.assertEqual(
            [1, 1, 1, 2, 1, 2, 3, 2, 2, 3, 5, 3, 4, 3, 5, 8, 5, 6, 6, 5, 8],
            hosoya_testing(6),
        )
        self.assertEqual(
            [
                1,
                1,
                1,
                2,
                1,
                2,
                3,
                2,
                2,
                3,
                5,
                3,
                4,
                3,
                5,
                8,
                5,
                6,
                6,
                5,
                8,
                13,
                8,
                10,
                9,
                10,
                8,
                13,
                21,
                13,
                16,
                15,
                15,
                16,
                13,
                21,
                34,
                21,
                26,
                24,
                25,
                24,
                26,
                21,
                34,
                55,
                34,
                42,
                39,
                40,
                40,
                39,
                42,
                34,
                55,
            ],
            hosoya_testing(10),
        )


class TestHouseRobber(unittest.TestCase):
    def test_house_robber(self):
        self.assertEqual(44, house_robber([1, 2, 16, 3, 15, 3, 12, 1]))


class TestJobScheduling(unittest.TestCase):
    def test_job_scheduling(self):
        job1, job2 = Job(1, 3, 2), Job(2, 3, 4)
        self.assertEqual(4, schedule([job1, job2]))


class TestKnapsack(unittest.TestCase):
    def test_get_maximum_value(self):
        item1, item2, item3 = Item(60, 10), Item(100, 20), Item(120, 30)
        self.assertEqual(220, get_maximum_value([item1, item2, item3], 50))

        item1, item2, item3, item4 = Item(60, 5), Item(50, 3), Item(70, 4), Item(30, 2)
        self.assertEqual(80, get_maximum_value([item1, item2, item3, item4], 5))


class TestLongestIncreasingSubsequence(unittest.TestCase):
    def test_longest_increasing_subsequence(self):
        sequence = [1, 101, 10, 2, 3, 100, 4, 6, 2]
        self.assertEqual(5, longest_increasing_subsequence(sequence))


class TestLongestIncreasingSubsequenceOptimized(unittest.TestCase):
    def test_longest_increasing_subsequence_optimized(self):
        sequence = [1, 101, 10, 2, 3, 100, 4, 6, 2]
        self.assertEqual(5, longest_increasing_subsequence(sequence))


class TestLongestIncreasingSubsequenceOptimized2(unittest.TestCase):
    def test_longest_increasing_subsequence_optimized2(self):
        sequence = [1, 101, 10, 2, 3, 100, 4, 6, 2]
        self.assertEqual(5, longest_increasing_subsequence(sequence))


class TestIntDivide(unittest.TestCase):
    def test_int_divide(self):
        self.assertEqual(5, int_divide(4))
        self.assertEqual(42, int_divide(10))
        self.assertEqual(204226, int_divide(50))


class TestDpKFactor(unittest.TestCase):
    def test_kfactor(self):
        # Test 1
        n1 = 4
        k1 = 1
        self.assertEqual(find_k_factor(n1, k1), 1)

        # Test 2
        n2 = 7
        k2 = 1
        self.assertEqual(find_k_factor(n2, k2), 70302)

        # Test 3
        n3 = 10
        k3 = 2
        self.assertEqual(find_k_factor(n3, k3), 74357)

        # Test 4
        n4 = 8
        k4 = 2
        self.assertEqual(find_k_factor(n4, k4), 53)

        # Test 5
        n5 = 9
        k5 = 1
        self.assertEqual(find_k_factor(n5, k5), 71284044)


class TestPlantingTrees(unittest.TestCase):
    def test_simple(self):
        # arrange
        trees = [0, 1, 10, 10]
        length = 10
        width = 1

        # act
        res = planting_trees(trees, length, width)

        # assert
        self.assertEqual(res, 2.414213562373095)

    def test_simple2(self):
        # arrange
        trees = [0, 3, 5, 5, 6, 9]
        length = 10
        width = 1

        # act
        res = planting_trees(trees, length, width)

        # assert
        self.assertEqual(res, 9.28538328578604)


class TestRegexMatching(unittest.TestCase):
    def test_none_0(self):
        s = ""
        p = ""
        self.assertTrue(regex_matching.is_match(s, p))

    def test_none_1(self):
        s = ""
        p = "a"
        self.assertFalse(regex_matching.is_match(s, p))

    def test_no_symbol_equal(self):
        s = "abcd"
        p = "abcd"
        self.assertTrue(regex_matching.is_match(s, p))

    def test_no_symbol_not_equal_0(self):
        s = "abcd"
        p = "efgh"
        self.assertFalse(regex_matching.is_match(s, p))

    def test_no_symbol_not_equal_1(self):
        s = "ab"
        p = "abb"
        self.assertFalse(regex_matching.is_match(s, p))

    def test_symbol_0(self):
        s = ""
        p = "a*"
        self.assertTrue(regex_matching.is_match(s, p))

    def test_symbol_1(self):
        s = "a"
        p = "ab*"
        self.assertTrue(regex_matching.is_match(s, p))

    def test_symbol_2(self):
        # E.g.
        #   s a b b
        # p 1 0 0 0
        # a 0 1 0 0
        # b 0 0 1 0
        # * 0 1 1 1
        s = "abb"
        p = "ab*"
        self.assertTrue(regex_matching.is_match(s, p))


def test_subsequence_and_segmentation_boundaries():
    from algorithms.dynamic_programming import longest_common_subsequence, word_break

    assert longest_common_subsequence("abba", "baa") == 2
    assert longest_common_subsequence("", "baa") == 0
    assert word_break("abca", {"a", "ab", "bc"})
    assert not word_break("abcb", {"a", "ab", "bc"})


def test_matrix_chain_and_travel_costs():
    from algorithms.dynamic_programming import matrix_chain_order, min_cost

    costs, splits = matrix_chain_order([10, 5, 20, 2])
    assert costs[1][3] == 300 and splits[1][3] == 1
    assert min_cost([[0, 3, 8], [-1, 0, 2], [-1, -1, 0]]) == 5
    assert min_cost([[0]]) == 0


def test_negative_optima():
    from algorithms.dynamic_programming import cut_rod, max_product, max_subarray

    assert max_product([-3, 0, -3, -2, -4]) == 8
    assert max_subarray([-4, -2, -3]) == -2
    assert cut_rod([]) == 0
    assert cut_rod([-50_000, -110_000]) == -100_000


def test_decoding_zero_and_pair_boundaries():
    from algorithms.dynamic_programming import num_decodings, num_decodings2

    cases = [("", 0), ("10", 1), ("26", 2), ("27", 1), ("100", 0), ("11106", 2)]
    for text, expected in cases:
        assert num_decodings(text) == num_decodings2(text) == expected


if __name__ == "__main__":
    unittest.main()
