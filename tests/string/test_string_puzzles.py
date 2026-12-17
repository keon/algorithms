import unittest

from algorithms.string import (
    bracket,
    contain_string,
    count_binary_substring,
    first_unique_char,
    fizzbuzz,
    judge_circle,
    match_symbol,
    match_symbol_1,
    repeat_substring,
    word_squares,
)


class TestBreakingBad(unittest.TestCase):
    """[summary]
    Test for the file breaking_bad.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def setUp(self):
        self.words = ["Amazon", "Microsoft", "Google"]
        self.symbols = ["i", "Am", "cro", "le", "abc"]
        self.result = ["M[i]crosoft", "[Am]azon", "Mi[cro]soft", "Goog[le]"]

    def test_match_symbol(self):
        self.assertEqual(self.result, match_symbol(self.words, self.symbols))

    def test_match_symbol_1(self):
        self.assertEqual(
            ["[Am]azon", "Mi[cro]soft", "Goog[le]"],
            match_symbol_1(self.words, self.symbols),
        )

    def test_bracket(self):
        self.assertEqual(
            ("[Am]azon", "Mi[cro]soft", "Goog[le]"), bracket(self.words, self.symbols)
        )
        self.assertEqual(
            ("Amazon", "Microsoft", "Google"),
            bracket(self.words, ["thisshouldnotmatch"]),
        )
        self.assertEqual(
            ("Amazon", "M[i]crosoft", "Google"), bracket(self.words, ["i", "i"])
        )


class TestWordSquares(unittest.TestCase):
    """[summary]
    Test for the file word_squares.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_word_squares(self):
        self.assertEqual(
            [["wall", "area", "lead", "lady"], ["ball", "area", "lead", "lady"]],
            word_squares(["area", "lead", "wall", "lady", "ball"]),
        )


class TestJudgeCircle(unittest.TestCase):
    def test_judge_circle(self):
        self.assertTrue(judge_circle("UDLRUD"))
        self.assertFalse(judge_circle("LLRU"))


class TestContainString(unittest.TestCase):
    def test_contain_string(self):
        self.assertEqual(-1, contain_string("mississippi", "issipi"))
        self.assertEqual(0, contain_string("Hello World", ""))
        self.assertEqual(2, contain_string("hello", "ll"))


class TestCountBinarySubstring(unittest.TestCase):
    def test_count_binary_substring(self):
        self.assertEqual(6, count_binary_substring("00110011"))
        self.assertEqual(4, count_binary_substring("10101"))
        self.assertEqual(3, count_binary_substring("00110"))


class TestFirstUniqueChar(unittest.TestCase):
    def test_first_unique_char(self):
        self.assertEqual(-1, first_unique_char(""))
        self.assertEqual(-1, first_unique_char("abba"))
        self.assertEqual(0, first_unique_char("a"))
        self.assertEqual(0, first_unique_char("leetcode"))
        self.assertEqual(2, first_unique_char("loveleetcode"))


class TestRepeatSubstring(unittest.TestCase):
    def test_repeat_substring(self):
        self.assertTrue(repeat_substring("abab"))
        self.assertFalse(repeat_substring("aba"))
        self.assertTrue(repeat_substring("abcabcabcabc"))


class TestFizzbuzz(unittest.TestCase):
    """[summary]
    Tests for the fizzbuzz method in file fizzbuzz.py
    """

    def test_fizzbuzz(self):
        # Testing that n < 0 returns a Value Error
        self.assertRaises(ValueError, fizzbuzz.fizzbuzz, -2)

        # Testing that a string returns a Type Error.
        self.assertRaises(TypeError, fizzbuzz.fizzbuzz, "hello")

        # Testing a base case, n = 3
        result = fizzbuzz.fizzbuzz(3)
        expected = [1, 2, "Fizz"]
        self.assertEqual(result, expected)

        # Testing a base case, n = 5
        result = fizzbuzz.fizzbuzz(5)
        expected = [1, 2, "Fizz", 4, "Buzz"]
        self.assertEqual(result, expected)

        # Testing a base case, n = 15 i.e. mod 3 and 5
        result = fizzbuzz.fizzbuzz(15)
        expected = [
            1,
            2,
            "Fizz",
            4,
            "Buzz",
            "Fizz",
            7,
            8,
            "Fizz",
            "Buzz",
            11,
            "Fizz",
            13,
            14,
            "FizzBuzz",
        ]
        self.assertEqual(result, expected)
