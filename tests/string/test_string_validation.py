import unittest

from algorithms.string import (
    check_pangram,
    domain_name_1,
    domain_name_2,
    is_valid_coordinates_0,
    panagram,
    strip_url_params1,
    strip_url_params2,
    strip_url_params3,
    strong_password,
)


class TestDomainExtractor(unittest.TestCase):
    """[summary]
    Test for the file domain_extractor.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_valid(self):
        self.assertEqual(domain_name_1("https://github.com/SaadBenn"), "github")

    def test_invalid(self):
        self.assertEqual(domain_name_2("http://google.com"), "google")


class TestStripUrlParams(unittest.TestCase):
    """Tests for strip_url_params.py — all three implementations."""

    def test_strip_url_params1(self):
        self.assertEqual(
            strip_url_params1("www.saadbenn.com?a=1&b=2&a=2"),
            "www.saadbenn.com?a=1&b=2",
        )
        self.assertEqual(
            strip_url_params1("www.saadbenn.com?a=1&b=2", ["b"]),
            "www.saadbenn.com?a=1",
        )

    def test_strip_url_params2(self):
        self.assertEqual(
            strip_url_params2("www.saadbenn.com?a=1&b=2&a=2"),
            "www.saadbenn.com?a=1&b=2",
        )
        self.assertEqual(
            strip_url_params2("www.saadbenn.com?a=1&b=2", ["b"]),
            "www.saadbenn.com?a=1",
        )
        self.assertEqual(
            strip_url_params2("https://x.test?ab=1&ac=2&ab=3"),
            "https://x.test?ab=1&ac=2",
        )
        self.assertEqual(
            strip_url_params2("https://x.test?ab=1&ac=2", ["ab"]),
            "https://x.test?ac=2",
        )

    def test_strip_url_params3(self):
        self.assertEqual(
            strip_url_params3("www.saadbenn.com?a=1&b=2&a=2"),
            "www.saadbenn.com?a=1&b=2",
        )
        self.assertEqual(
            strip_url_params3("www.saadbenn.com?a=1&b=2", ["b"]),
            "www.saadbenn.com?a=1",
        )


class TestValidateCoordinates(unittest.TestCase):
    """[summary]
    Test for the file validate_coordinates.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_valid(self):
        valid_coordinates = ["-23, 25", "4, -3", "90, 180", "-90, -180"]
        for coordinate in valid_coordinates:
            self.assertTrue(is_valid_coordinates_0(coordinate))

    def test_invalid(self):
        invalid_coordinates = [
            "23.234, - 23.4234",
            "99.234, 12.324",
            "6.325624, 43.34345.345",
            "0, 1,2",
            "23.245, 1e1",
        ]
        for coordinate in invalid_coordinates:
            self.assertFalse(is_valid_coordinates_0(coordinate))


class TestStrongPassword(unittest.TestCase):
    def test_strong_password(self):
        self.assertEqual(3, strong_password(3, "Ab1"))
        self.assertEqual(1, strong_password(11, "#Algorithms"))


class TestCheckPangram(unittest.TestCase):
    def test_check_pangram(self):
        self.assertTrue(check_pangram("The quick brown fox jumps over the lazy dog"))
        self.assertFalse(check_pangram("The quick brown fox"))


class TestPanagram(unittest.TestCase):
    """[summary]
    Test for the file panagram.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_empty_string(self):
        # Arrange
        string = ""

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(False, res)

    def test_single_word_non_panagram(self):
        # Arrange
        string = "sentence"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(False, res)

    def test_fox_panagram_no_spaces(self):
        # Arrange
        string = "thequickbrownfoxjumpsoverthelazydog"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(True, res)

    def test_fox_panagram_mixed_case(self):
        # Arrange
        string = "theqUiCkbrOwnfOxjUMPSOVErThELAzYDog"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(True, res)

    def test_whitespace_punctuation(self):
        # Arrange
        string = "\n\t\r,.-_!?"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(False, res)

    def test_fox_panagram(self):
        # Arrange
        string = "the quick brown fox jumps over the lazy dog"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(True, res)

    def test_swedish_panagram(self):
        # Arrange
        string = "Yxmördaren Julia Blomqvist på fäktning i Schweiz"

        # Act
        res = panagram(string)

        # Assert
        self.assertEqual(True, res)
