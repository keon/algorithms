import unittest

from algorithms.string import (
    group_anagrams,
    is_merge_iterative,
    is_merge_recursive,
    is_one_edit,
    is_one_edit2,
    is_palindrome,
    is_palindrome_deque,
    is_palindrome_reverse,
    is_palindrome_stack,
    is_palindrome_two_pointer,
    is_rotated,
    is_rotated_v1,
    knuth_morris_pratt,
    longest_common_prefix_v1,
    longest_common_prefix_v2,
    longest_common_prefix_v3,
    longest_palindrome,
    min_distance,
    min_distance_dp,
    rabin_karp,
    rotate,
    rotate_alt,
)


class TestGroupAnagrams(unittest.TestCase):
    """[summary]
    Test for the file group_anagrams.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_group_anagrams(self):
        self.assertEqual(
            [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
            group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]),
        )


class TestIsPalindrome(unittest.TestCase):
    """[summary]
    Test for the file is_palindrome.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_is_palindrome(self):
        # 'Otto' is a old german name.
        self.assertTrue(is_palindrome("Otto"))
        self.assertFalse(is_palindrome("house"))

    def test_is_palindrome_reverse(self):
        # 'Otto' is a old german name.
        self.assertTrue(is_palindrome_reverse("Otto"))
        self.assertFalse(is_palindrome_reverse("house"))

    def test_is_palindrome_two_pointer(self):
        # 'Otto' is a old german name.
        self.assertTrue(is_palindrome_two_pointer("Otto"))
        self.assertFalse(is_palindrome_two_pointer("house"))

    def test_is_palindrome_stack(self):
        # 'Otto' is a old german name.
        self.assertTrue(is_palindrome_stack("Otto"))
        self.assertFalse(is_palindrome_stack("house"))

    def test_is_palindrome_deque(self):
        # 'Otto' is a old german name.
        self.assertTrue(is_palindrome_deque("Otto"))
        self.assertFalse(is_palindrome_deque("house"))


class TestIsRotated(unittest.TestCase):
    """[summary]
    Test for the file is_rotated.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_is_rotated(self):
        self.assertTrue(is_rotated("hello", "hello"))
        self.assertTrue(is_rotated("hello", "llohe"))
        self.assertFalse(is_rotated("hello", "helol"))
        self.assertFalse(is_rotated("hello", "lloh"))
        self.assertTrue(is_rotated("", ""))

    def test_is_rotated_v1(self):
        self.assertTrue(is_rotated_v1("hello", "hello"))
        self.assertTrue(is_rotated_v1("hello", "llohe"))
        self.assertFalse(is_rotated_v1("hello", "helol"))
        self.assertFalse(is_rotated_v1("hello", "lloh"))
        self.assertTrue(is_rotated_v1("", ""))


class TestRotated(unittest.TestCase):
    def test_rotate(self):
        self.assertEqual("llohe", rotate("hello", 2))
        self.assertEqual("hello", rotate("hello", 5))
        self.assertEqual("elloh", rotate("hello", 6))
        self.assertEqual("llohe", rotate("hello", 7))

    def test_rotate_alt(self):
        self.assertEqual("llohe", rotate_alt("hello", 2))
        self.assertEqual("hello", rotate_alt("hello", 5))
        self.assertEqual("elloh", rotate_alt("hello", 6))
        self.assertEqual("llohe", rotate_alt("hello", 7))


class TestMergeStringChecker(unittest.TestCase):
    """[summary]
    Test for the file merge_string_checker.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_is_merge_recursive(self):
        self.assertTrue(is_merge_recursive("codewars", "cdw", "oears"))

    def test_is_merge_iterative(self):
        self.assertTrue(is_merge_iterative("codewars", "cdw", "oears"))


class TestOneEditDistance(unittest.TestCase):
    """[summary]
    Test for the file one_edit_distance.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_insertions_and_deletions_are_symmetric(self):
        for check in (is_one_edit, is_one_edit2):
            for a, b in [("", "a"), ("ac", "abc"), ("a", "ab")]:
                self.assertTrue(check(a, b))
                self.assertTrue(check(b, a))
            self.assertFalse(check("a", "abc"))

    def test_is_one_edit(self):
        self.assertTrue(is_one_edit("abc", "abd"))
        self.assertFalse(is_one_edit("abc", "aed"))
        self.assertFalse(is_one_edit("abcd", "abcd"))

    def test_is_one_edit2(self):
        self.assertTrue(is_one_edit2("abc", "abd"))
        self.assertFalse(is_one_edit2("abc", "aed"))
        self.assertFalse(is_one_edit2("abcd", "abcd"))


class TestRabinKarp(unittest.TestCase):
    """[summary]
    Test for the file rabin_karp.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_rabin_karp(self):
        self.assertEqual(3, rabin_karp("abc", "zsnabckfkd"))
        self.assertEqual(None, rabin_karp("abc", "zsnajkskfkd"))


class TestMinDistance(unittest.TestCase):
    def test_min_distance(self):
        self.assertEqual(2, min_distance("sea", "eat"))
        self.assertEqual(6, min_distance("abAlgocrithmf", "Algorithmmd"))
        self.assertEqual(4, min_distance("acbbd", "aabcd"))


class TestMinDistanceDP(unittest.TestCase):
    def test_min_distance(self):
        self.assertEqual(2, min_distance_dp("sea", "eat"))
        self.assertEqual(6, min_distance_dp("abAlgocrithmf", "Algorithmmd"))
        self.assertEqual(4, min_distance("acbbd", "aabcd"))


class TestLongestCommonPrefix(unittest.TestCase):
    def test_longest_common_prefix(self):
        # Test first solution
        self.assertEqual("fl", longest_common_prefix_v1(["flower", "flow", "flight"]))
        self.assertEqual("", longest_common_prefix_v1(["dog", "racecar", "car"]))
        # Test second solution
        self.assertEqual("fl", longest_common_prefix_v2(["flower", "flow", "flight"]))
        self.assertEqual("", longest_common_prefix_v2(["dog", "racecar", "car"]))
        # Test third solution
        self.assertEqual("fl", longest_common_prefix_v3(["flower", "flow", "flight"]))
        self.assertEqual("", longest_common_prefix_v3(["dog", "racecar", "car"]))


class TestLongestPalindromicSubstring(unittest.TestCase):
    """[summary]
    Test for the file longest_palindromic_substring.py
    Arguments:
        unittest {[type]} -- [description]
    """

    def test_longest_palindromic_substring(self):
        self.assertEqual("bb", longest_palindrome("cbbd"))
        self.assertEqual("abba", longest_palindrome("abba"))
        self.assertEqual("asdadsa", longest_palindrome("dasdasdasdasdasdadsa"))
        self.assertEqual("abba", longest_palindrome("cabba"))
        self.assertEqual("a#a", longest_palindrome("a#a"))
        self.assertEqual("##", longest_palindrome("##"))


class TestKnuthMorrisPratt(unittest.TestCase):
    """[summary]
    Test for the file knuth_morris_pratt.py


    Arguments:
        unittest {[type]} -- [description]
    """

    def test_knuth_morris_pratt(self):
        self.assertEqual([0, 1, 2, 3, 4], knuth_morris_pratt("aaaaaaa", "aaa"))
        self.assertEqual([0, 4], knuth_morris_pratt("abcdabc", "abc"))
        self.assertEqual([], knuth_morris_pratt("aabcdaab", "aba"))
        self.assertEqual([0, 4], knuth_morris_pratt([0, 0, 1, 1, 0, 0, 1, 0], [0, 0]))
