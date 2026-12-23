import math

import pytest

from algorithms.math.chinese_remainder_theorem import solve_chinese_remainder
from algorithms.math.factorial import factorial, factorial_recur
from algorithms.math.fft import fft
from algorithms.math.gcd import gcd_bit
from algorithms.math.krishnamurthy_number import krishnamurthy_number
from algorithms.math.modular_exponential import modular_exponential
from algorithms.math.num_digits import num_digits
from algorithms.math.polynomial import Monomial, Polynomial
from algorithms.math.power import power, power_recur
from algorithms.math.sqrt_precision_factor import square_root
from algorithms.math.symmetry_group_cycle_index import (
    cycle_product,
    cycle_product_for_two_polynomials,
    get_cycle_index_sym,
)
from algorithms.matrix.matrix_exponentiation import matrix_exponentiation
from algorithms.matrix.matrix_inversion import invert_matrix
from algorithms.matrix.sparse_dot_vector import dot_product


def test_modular_identities():
    for function in (power, power_recur, modular_exponential):
        assert function(10, 0, 1) == 0
        with pytest.raises(ValueError):
            function(2, -1, 3)
    for function in (factorial, factorial_recur):
        assert function(0, 1) == function(1, 1) == 0
    with pytest.raises(ValueError):
        matrix_exponentiation([[1]], -1)


def test_congruences():
    assert solve_chinese_remainder([3, 5], [0, 0]) == 15
    assert solve_chinese_remainder([11, 13], [10, 12]) == 142
    with pytest.raises(ValueError):
        solve_chinese_remainder([3], [3])


def test_integer_limits():
    assert gcd_bit(0, 12) == gcd_bit(12, 0) == 12
    assert not krishnamurthy_number(-1)
    for exponent in (16, 100, 1000):
        assert num_digits(10**exponent - 1) == exponent
        assert num_digits(10**exponent) == exponent + 1


def test_newton_stopping_condition():
    assert abs(square_root(0.0001) - 0.01) <= 0.001
    assert square_root(2, 1e-20) == pytest.approx(math.sqrt(2))
    with pytest.raises(ValueError):
        square_root(-1)
    with pytest.raises(ValueError):
        square_root(math.inf)


def test_invalid_fft_lengths():
    for values in ([], [1, 2, 3]):
        with pytest.raises(ValueError):
            fft(values)


def test_two_color_orbits():
    for n in range(7):
        polynomial = get_cycle_index_sym(n)
        assert sum(term.substitute(2) for term in polynomial.monomials) == n + 1
    index = get_cycle_index_sym(2)
    assert cycle_product_for_two_polynomials(index, index, 2) == 7


def test_inverse_with_floating_point_determinant():
    matrix = [[0.5, 1, 0], [0, 2, 0], [0, 0, 4]]
    assert invert_matrix(matrix) == [[2, -1, 0], [0, 0.5, 0], [0, 0, 0.25]]


def test_sparse_dot_product_skips_unmatched_high_indices():
    a = [(0, 1.5), (2, 4.0)]
    b = [(0, 2.0), (1, 3.0), (3, 6.0)]
    assert dot_product(a, b) == dot_product(b, a) == 3.0


def test_polynomial_fractional_coefficients():
    term = Monomial({1: 1}, 0.5)
    assert cycle_product(term, term).substitute(2) == 0.5
    polynomial = Polynomial([term, 1])
    assert (polynomial * polynomial).subs(2) == 4


def test_geometry_degenerate_and_negative_radii():
    from math import pi

    from algorithms.math.distance_between_two_points import distance_between_two_points
    from algorithms.math.surface_area_of_torus import surface_area_of_torus

    assert distance_between_two_points(-2, 1, 1, -3) == 5
    assert surface_area_of_torus(2, 1) == 8 * pi**2
    with pytest.raises(ValueError):
        surface_area_of_torus(-1, 1)


def test_decimal_transitions():
    from algorithms.math.next_bigger import next_bigger
    from algorithms.math.nth_digit import find_nth_digit
    from algorithms.math.summing_digits import sum_dig_pow

    assert next_bigger(1221) == 2112
    assert next_bigger(321) == -1
    assert [find_nth_digit(i) for i in range(189, 193)] == [9, 1, 0, 0]
    assert sum_dig_pow(88, 89) == [89]


def test_recursive_binomial_matches_integer_reference():
    from math import comb

    from algorithms.math.recursive_binomial_coefficient import (
        recursive_binomial_coefficient,
    )

    for n in (0, 13, 60):
        for k in range(n + 1):
            assert recursive_binomial_coefficient(n, k) == comb(n, k)
    with pytest.raises(ValueError):
        recursive_binomial_coefficient(3, -1)


def test_polynomial_division_handles_leading_zeros_and_short_dividends():
    from algorithms.math.polynomial_division import polynomial_division

    assert polynomial_division([2, 3], [1, 0, 1, 2]) == ([], [2, 3])
    assert polynomial_division([1, -1], [0, 1, -1]) == ([1], [0])


def test_textbook_key_round_trip():
    from algorithms.math.rsa import decrypt, encrypt, generate_key

    n, e, d = generate_key(16)
    assert n.bit_length() == 16
    assert decrypt(encrypt(42, e, n), d, n) == 42


def test_textbook_key_retries_equal_primes(monkeypatch):
    from algorithms.math.rsa import decrypt, encrypt, generate_key

    # The first pair is 13 and 13. The next pair is 11 and 13.
    draws = iter([3, 5, 5, 3, 5])
    monkeypatch.setattr("secrets.randbelow", lambda bound: next(draws))
    n, e, d = generate_key(8)
    assert n == 143
    assert all(decrypt(encrypt(i, e, n), d, n) == i for i in range(n))
    with pytest.raises(ValueError):
        generate_key(4)


def test_geometry_invalid_inputs_and_missing_legs():
    from algorithms.math.chebyshev_distance import chebyshev_distance
    from algorithms.math.pythagoras import pythagoras

    with pytest.raises(ValueError):
        chebyshev_distance((1, 2), (1,))
    assert pythagoras("?", 4, 5) == "Opposite = 3.0"
    assert pythagoras(3, "?", 5) == "Adjacent = 4.0"
    assert pythagoras(3, 4, 5) == "You already know the answer!"
    for sides in [("?", 5, 3), (5, "?", 3), ("?", "?", 5), (-1, 2, "?")]:
        with pytest.raises(ValueError):
            pythagoras(*sides)


def test_signed_base_conversion_and_large_binary_codes():
    from algorithms.compression.elias import elias_delta, elias_gamma
    from algorithms.math.base_conversion import base_to_int, int_to_base

    for base in range(2, 37):
        assert base_to_int(int_to_base(-12345, base), base) == -12345
    for invalid in (1, 37):
        with pytest.raises(ValueError):
            int_to_base(1, invalid)
    with pytest.raises(ValueError):
        base_to_int("2", 2)
    value = 2**100 - 1
    assert elias_gamma(value) == "0" * 99 + "1" * 100
    assert elias_delta(value) == elias_gamma(100) + "1" * 99


def test_square_checks_use_exact_integer_arithmetic():
    from algorithms.math.next_perfect_square import find_next_square, find_next_square2
    from algorithms.math.num_perfect_squares import num_perfect_squares

    root = 10**20 + 1
    for next_square in (find_next_square, find_next_square2):
        assert next_square(root**2) == (root + 1) ** 2
        assert next_square(root**2 + 1) == -1
        assert next_square(-1) == -1
    assert num_perfect_squares(0) == 0
    assert num_perfect_squares(root**2) == 1


def test_input_validation_and_large_vectors():
    from algorithms.math.combination import combination, combination_memo
    from algorithms.math.cosine_similarity import cosine_similarity
    from algorithms.math.decimal_to_binary_ip import decimal_to_binary_ip
    from algorithms.math.is_strobogrammatic import (
        is_strobogrammatic,
        is_strobogrammatic2,
    )
    from algorithms.math.manhattan_distance import manhattan_distance

    for choose in (combination, combination_memo):
        with pytest.raises(ValueError):
            choose(2, 3)
    for ip in ("1.2.3", "0.0.0.256", "-1.0.0.0"):
        with pytest.raises(ValueError):
            decimal_to_binary_ip(ip)
    for check in (is_strobogrammatic, is_strobogrammatic2):
        assert not check("22")
        assert check("609")
    assert cosine_similarity([1e200], [1e200]) == 1
    with pytest.raises(ValueError):
        cosine_similarity([0], [1])
    with pytest.raises(ValueError):
        manhattan_distance((1, 2), (3,))


def test_repeated_polynomial_terms_and_division_with_remainder():
    x, y = Monomial({1: 1}), Monomial({2: 1})
    assert Polynomial([x, x, 3, 3]) == Polynomial([x * 2, 6])
    assert Polynomial([x, x * -1]) == 0
    assert Polynomial([x, 1]) * Polynomial([x, 1]) == Polynomial([x * x, x * 2, 1])
    dividend = Polynomial([y, x * 3, 1])
    divisor = Polynomial([x, 1])
    quotient, remainder = dividend.poly_long_division(divisor)
    assert quotient == 3 and remainder == Polynomial([y, -2])
    assert divisor * quotient + remainder == dividend
    with pytest.raises(ValueError):
        dividend.poly_long_division(Polynomial([]))


def test_decompositions_preserve_fractional_pivots_and_check_symmetry():
    from algorithms.matrix.cholesky_matrix_decomposition import cholesky_decomposition
    from algorithms.matrix.crout_matrix_decomposition import crout_matrix_decomposition

    lower, upper = crout_matrix_decomposition([[0.5, 1], [2, 5]])
    assert lower == [[0.5, 0], [2, 1]]
    assert upper == [[1, 2], [0, 1]]
    with pytest.raises(ValueError):
        crout_matrix_decomposition([[0, 1], [1, 0]])
    assert cholesky_decomposition([[1, 5], [0, 1]]) is None


def test_empty_rectangular_and_ragged_matrix_inputs():
    from algorithms.matrix.copy_transform import (
        rotate_clockwise,
        rotate_counterclockwise,
    )
    from algorithms.matrix.multiply import multiply
    from algorithms.matrix.rotate_image import rotate
    from algorithms.matrix.sum_sub_squares import sum_sub_squares

    matrix = [[1, 2, 3], [4, 5, 6]]
    assert rotate_counterclockwise(rotate_clockwise(matrix)) == matrix
    with pytest.raises(ValueError):
        rotate(matrix)
    assert matrix == [[1, 2, 3], [4, 5, 6]]
    assert multiply([], []) == []
    assert multiply([[], []], []) == [[], []]
    with pytest.raises(ValueError):
        multiply([[1, 2]], [[1], []])
    with pytest.raises(ValueError):
        matrix_exponentiation(matrix, 0)
    with pytest.raises(ValueError):
        sum_sub_squares([[1]], 0)


def test_clean_monomial_normalizes_a_copy_and_keeps_the_input():
    term = Monomial({2: 3}, 2)
    term.variables[1] = 0
    cleaned = term.clean()
    assert cleaned == Monomial({2: 3}, 2)
    assert term.variables == {2: 3, 1: 0}
    assert str(cleaned) == "2((a_2)**3)"
    assert str(Polynomial([cleaned, 3])) == "2((a_2)**3) + 3"
    with pytest.raises(ValueError):
        Polynomial([term]) / 0
    with pytest.raises(ValueError):
        Polynomial([term]).poly_long_division(Polynomial([Monomial({1: -1})]))
