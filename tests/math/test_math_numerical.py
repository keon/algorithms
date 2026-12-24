import unittest

import pytest

from algorithms.math import (
    chebyshev_distance,
    cosine_similarity,
    fft,
    geometric_mean,
    geometric_mean_logarithm,
    power,
    power_recur,
    pythagoras,
)


class TestPower(unittest.TestCase):
    """
    Test for the file power.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_power(self):
        self.assertEqual(8, power(2, 3))
        self.assertEqual(1, power(5, 0))
        self.assertEqual(0, power(10, 3, 5))
        self.assertEqual(280380, power(2265, 1664, 465465))

    def test_power_recur(self):
        self.assertEqual(8, power_recur(2, 3))
        self.assertEqual(1, power_recur(5, 0))
        self.assertEqual(0, power_recur(10, 3, 5))
        self.assertEqual(280380, power_recur(2265, 1664, 465465))


class TestPythagoras(unittest.TestCase):
    """[summary]
    Test for the file pythagoras.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_pythagoras(self):
        self.assertEqual("Hypotenuse = 3.605551275463989", pythagoras(3, 2, "?"))


class TestCosineSimilarity(unittest.TestCase):
    """[summary]
    Test for the file cosine_similarity.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_cosine_similarity(self):
        vec_a = [1, 1, 1]
        vec_b = [-1, -1, -1]
        vec_c = [1, 2, -1]
        self.assertAlmostEqual(cosine_similarity(vec_a, vec_a), 1)
        self.assertAlmostEqual(cosine_similarity(vec_a, vec_b), -1)
        self.assertAlmostEqual(cosine_similarity(vec_a, vec_c), 0.4714045208)


class TestFFT(unittest.TestCase):
    """[summary]
    Test for the file fft.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_real_numbers(self):
        x = [1.0, 1.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0]
        y = [4.000, 2.613, 0.000, 1.082, 0.000, 1.082, 0.000, 2.613]
        # abs(complex) returns the magnitude
        result = [float(f"{abs(f):.3f}") for f in fft.fft(x)]
        self.assertEqual(result, y)

    def test_all_zero(self):
        x = [0.0, 0.0, 0.0, 0.0]
        y = [0.0, 0.0, 0.0, 0.0]
        result = [float(f"{abs(f):.1f}") for f in fft.fft(x)]
        self.assertEqual(result, y)

    def test_all_ones(self):
        x = [1.0, 1.0, 1.0, 1.0]
        y = [4.0, 0.0, 0.0, 0.0]
        result = [float(f"{abs(f):.1f}") for f in fft.fft(x)]
        self.assertEqual(result, y)

    def test_complex_numbers(self):
        x = [2.0 + 2j, 1.0 + 3j, 3.0 + 1j, 2.0 + 2j]
        real = [8.0, 0.0, 2.0, -2.0]
        imag = [8.0, 2.0, -2.0, 0.0]
        real_result = [float(f"{f.real:.1f}") for f in fft.fft(x)]
        imag_result = [float(f"{f.imag:.1f}") for f in fft.fft(x)]
        self.assertEqual(real, real_result)
        self.assertEqual(imag, imag_result)


class TestChebyshevDistance(unittest.TestCase):
    """[summary]
    Test for the file chebyshev_distance.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_chebyshev_distance(self):
        self.assertEqual(3, chebyshev_distance([1, 2, 3], [4, 5, 6]))
        self.assertEqual(0, chebyshev_distance([1, 2], [1, 2]))
        self.assertEqual(5, chebyshev_distance([-1, -2], [4, 3]))


class TestGeometricMean(unittest.TestCase):
    """
    Test for the file geometric_mean.py

    Arguments:
        unittest {[type]} -- [description]
    """

    def test_geometric_mean_basic(self):
        self.assertAlmostEqual(4.0, geometric_mean([2, 8]), places=10)
        self.assertAlmostEqual(100.0, geometric_mean([100, 100, 100]), places=10)

    def test_geometric_mean_list(self):
        result = geometric_mean([1, 2, 3, 4, 5])
        self.assertAlmostEqual(result, 2.605171084697352, places=5)

    def test_geometric_mean_single(self):
        self.assertEqual(5.0, geometric_mean([5]))

    def test_geometric_mean_logarithm_basic(self):
        self.assertAlmostEqual(4.0, geometric_mean_logarithm([2, 8]), places=10)
        self.assertAlmostEqual(
            100.0, geometric_mean_logarithm([100, 100, 100]), places=10
        )

    def test_geometric_mean_logarithm_list(self):
        result = geometric_mean_logarithm([1, 2, 3, 4, 5])
        self.assertAlmostEqual(result, 2.605171084697352, places=5)

    def test_geometric_mean_empty_list(self):
        with pytest.raises(ValueError, match=r"List cannot be empty"):
            geometric_mean([])

    def test_geometric_mean_negative_numbers(self):
        with pytest.raises(ValueError, match=r"All numbers must be positive"):
            geometric_mean([-1, 2, 3])

    def test_geometric_mean_zero(self):
        with pytest.raises(ValueError, match=r"All numbers must be positive"):
            geometric_mean([0, 1, 2])

    def test_geometric_mean_logarithm_empty_list(self):
        with pytest.raises(ValueError, match=r"List cannot be empty"):
            geometric_mean_logarithm([])

    def test_geometric_mean_logarithm_negative_numbers(self):
        with pytest.raises(ValueError, match=r"All numbers must be positive"):
            geometric_mean_logarithm([-1, 2, 3])
