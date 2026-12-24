"""
Polynomial and Monomial Arithmetic

A symbolic algebra system for polynomials and monomials supporting addition,
subtraction, multiplication, division, substitution, and polynomial long
division with Fraction-based exact arithmetic.

Reference: https://en.wikipedia.org/wiki/Polynomial

Complexity:
    Time:  Varies by operation
    Space: O(number of monomials)
"""

from __future__ import annotations

from collections.abc import Iterable
from fractions import Fraction
from itertools import chain


class Monomial:
    """A monomial represented by a coefficient and variable-to-power mapping."""

    def __init__(
        self, variables: dict[int, int], coeff: int | float | Fraction | None = None
    ) -> None:
        """Create a monomial with the given variables and coefficient.

        Args:
            variables: Dictionary mapping variable indices to their powers.
            coeff: The coefficient (defaults to 0 if empty, 1 otherwise).

        Examples:
            >>> _ = Monomial({1: 1})  # (a_1)^1
            >>> _ = Monomial({1: 3, 2: 2}, 12)  # 12(a_1)^3(a_2)^2
        """
        if coeff is None:
            coeff = 1 if variables else 0
        self.coeff = self._rationalize_if_possible(coeff)
        self.variables = {
            var: power for var, power in variables.items() if power and self.coeff
        }

    @staticmethod
    def _rationalize_if_possible(
        num: int | float | Fraction,
    ) -> Fraction | float:
        """Convert numbers to Fraction when possible.

        Args:
            num: A numeric value.

        Returns:
            A Fraction if the input is Rational, otherwise the original value.
        """
        return num if isinstance(num, float) else Fraction(num)

    def equal_upto_scalar(self, other: object) -> bool:
        """Check if other is a monomial equivalent to self up to scalar multiple.

        Args:
            other: Another Monomial to compare.

        Returns:
            True if both have the same variables with the same powers.

        Raises:
            ValueError: If other is not a Monomial.
        """
        if not isinstance(other, Monomial):
            raise ValueError("Can only compare monomials.")
        return other.variables == self.variables

    def __add__(self, other: int | float | Fraction | Monomial) -> Monomial:
        """Add two monomials or a monomial with a scalar.

        Args:
            other: A Monomial, int, float, or Fraction to add.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If monomials have different variables.
        """
        if isinstance(other, (int, float, Fraction)):
            other = Monomial({}, other)
        if not isinstance(other, Monomial) or self.variables != other.variables:
            raise ValueError("Can only add like monomials")
        return Monomial(self.variables, self.coeff + other.coeff)

    def __eq__(self, other: object) -> bool:
        """Check equality of two monomials.

        Args:
            other: Another Monomial to compare.

        Returns:
            True if both monomials are equal.
        """
        if not isinstance(other, Monomial):
            return NotImplemented
        return self.equal_upto_scalar(other) and self.coeff == other.coeff

    def __mul__(self, other: int | float | Fraction | Monomial) -> Monomial:
        """Multiply two monomials or a monomial with a scalar.

        Args:
            other: A Monomial, int, float, or Fraction to multiply.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction)):
            return Monomial(self.variables, self.coeff * other)
        if not isinstance(other, Monomial):
            raise ValueError("Can only multiply monomials, ints, floats, or Fractions.")
        powers = self.variables.copy()
        for variable, power in other.variables.items():
            powers[variable] = powers.get(variable, 0) + power
        return Monomial(powers, self.coeff * other.coeff)

    def inverse(self) -> Monomial:
        """Compute the multiplicative inverse of this monomial.

        Returns:
            The inverse Monomial.

        Raises:
            ValueError: If the coefficient is zero.
        """
        if self.coeff == 0:
            raise ValueError("Coefficient must not be 0.")
        powers = {var: -power for var, power in self.variables.items()}
        return Monomial(powers, 1 / self.coeff)

    def __truediv__(self, other: int | float | Fraction | Monomial) -> Monomial:
        """Divide this monomial by another monomial or scalar.

        Args:
            other: A Monomial, int, float, or Fraction divisor.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If dividing by zero.
        """
        if isinstance(other, (int, float, Fraction)):
            if other == 0:
                raise ValueError("Cannot divide by 0.")
            return Monomial(self.variables, self.coeff / other)
        return self * other.inverse()

    def __floordiv__(self, other: int | float | Fraction | Monomial) -> Monomial:
        """Floor division (same as true division for monomials).

        Args:
            other: A Monomial, int, float, or Fraction divisor.

        Returns:
            The resulting Monomial.
        """
        return self.__truediv__(other)

    def clone(self) -> Monomial:
        """Create a deep copy of this monomial.

        Returns:
            A new Monomial with the same variables and coefficient.
        """
        return Monomial(self.variables, self.coeff)

    def clean(self) -> Monomial:
        """Remove variables with zero power.

        Returns:
            A cleaned Monomial.
        """
        return self.clone()

    def __sub__(self, other: int | float | Fraction | Monomial) -> Monomial:
        """Subtract a value from this monomial.

        Args:
            other: A Monomial, int, float, or Fraction to subtract.

        Returns:
            The resulting Monomial.

        Raises:
            ValueError: If monomials have different variables.
        """
        if isinstance(other, (int, float, Fraction)):
            other = Monomial({}, other)
        if not isinstance(other, Monomial):
            raise ValueError("Can only subtract monomials")
        return self + other * -1

    def __hash__(self) -> int:
        """Hash based on the underlying variables.

        Returns:
            An integer hash value.
        """
        return hash(frozenset(self.variables.items()))

    def all_variables(self) -> set[int]:
        """Get the set of all variable indices in this monomial.

        Returns:
            A set of variable indices.
        """
        return set(self.variables)

    def substitute(
        self,
        substitutions: int | float | Fraction | dict[int, int | float | Fraction],
    ) -> Fraction | float:
        """Evaluate the monomial by substituting values for variables.

        Args:
            substitutions: A single value applied to all variables, or a
                dict mapping variable indices to values.

        Returns:
            The evaluated result.

        Raises:
            ValueError: If some variables are not given values.
        """
        if isinstance(substitutions, (int, float, Fraction)):
            substitutions = {
                v: Monomial._rationalize_if_possible(substitutions)
                for v in self.all_variables()
            }
        else:
            if not self.all_variables().issubset(set(substitutions.keys())):
                raise ValueError("Some variables didn't receive their values.")
        if self.coeff == 0:
            return Fraction(0, 1)
        ans = Monomial._rationalize_if_possible(self.coeff)
        for k in self.variables:
            ans *= Monomial._rationalize_if_possible(
                substitutions[k] ** self.variables[k]
            )
        return Monomial._rationalize_if_possible(ans)

    def __str__(self) -> str:
        """Get a string representation of the monomial.

        Returns:
            A human-readable string.
        """
        if len(self.variables) == 0:
            return str(self.coeff)

        result = str(self.coeff)
        result += "("
        for i in self.variables:
            temp = f"a_{str(i)}"
            if self.variables[i] > 1:
                temp = "(" + temp + f")**{self.variables[i]}"
            elif self.variables[i] < 0:
                temp = "(" + temp + f")**(-{-self.variables[i]})"
            elif self.variables[i] == 0:
                continue
            else:
                temp = "(" + temp + ")"
            result += temp
        return result + ")"


class Polynomial:
    """A polynomial represented as a set of Monomial terms."""

    def __init__(self, monomials: Iterable[int | float | Fraction | Monomial]) -> None:
        """Create a polynomial from an iterable of monomials or scalars.

        Args:
            monomials: An iterable of Monomial, int, float, or Fraction values.

        Raises:
            ValueError: If an element is not a valid type.
        """
        # Combine equal powers before building the set, including repeated terms.
        coefficients: dict[tuple[tuple[int, int], ...], Fraction | float] = {}
        for term in monomials:
            if isinstance(term, (int, float, Fraction)):
                term = Monomial({}, term)
            if not isinstance(term, Monomial):
                raise ValueError("Expected monomials or numbers")
            key = tuple(sorted(term.variables.items()))
            coefficients[key] = coefficients.get(key, Fraction(0)) + term.coeff
        self.monomials = {
            Monomial(dict(key), coeff) for key, coeff in coefficients.items() if coeff
        }

    @staticmethod
    def _terms(
        value: int | float | Fraction | Monomial | Polynomial,
    ) -> Iterable[Monomial]:
        if isinstance(value, Polynomial):
            return value.monomials
        if isinstance(value, Monomial):
            return (value,)
        if isinstance(value, (int, float, Fraction)):
            return (Monomial({}, value),)
        raise ValueError("Expected a polynomial, monomial or number")

    def __add__(
        self, other: int | float | Fraction | Monomial | Polynomial
    ) -> Polynomial:
        """Add a polynomial, monomial, or scalar to this polynomial.

        Args:
            other: Value to add.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        return Polynomial(chain(self.monomials, self._terms(other)))

    def __sub__(
        self, other: int | float | Fraction | Monomial | Polynomial
    ) -> Polynomial:
        """Subtract a polynomial, monomial, or scalar from this polynomial.

        Args:
            other: Value to subtract.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        negatives = (term * -1 for term in self._terms(other))
        return Polynomial(chain(self.monomials, negatives))

    def __mul__(
        self, other: int | float | Fraction | Monomial | Polynomial
    ) -> Polynomial:
        """Multiply this polynomial by another polynomial, monomial, or scalar.

        Args:
            other: Value to multiply by.

        Returns:
            The resulting Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        terms = self._terms(other)
        return Polynomial(left * right for left in self.monomials for right in terms)

    def __floordiv__(
        self, other: int | float | Fraction | Monomial | Polynomial
    ) -> Polynomial:
        """Floor division (same as true division for polynomials).

        Args:
            other: Divisor value.

        Returns:
            The resulting Polynomial.
        """
        return self.__truediv__(other)

    def __truediv__(
        self, other: int | float | Fraction | Monomial | Polynomial
    ) -> Polynomial:
        """Divide this polynomial by another value.

        Args:
            other: Divisor (int, float, Fraction, Monomial, or Polynomial).

        Returns:
            The quotient Polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, Polynomial):
            return self.poly_long_division(other)[0]
        if isinstance(other, (int, float, Fraction)):
            other = Monomial({}, other)
        if not isinstance(other, Monomial):
            raise ValueError("Expected a polynomial, monomial or number")
        return self * other.inverse()

    def clone(self) -> Polynomial:
        """Create a deep copy of this polynomial.

        Returns:
            A new Polynomial with cloned monomials.
        """
        return Polynomial(self.monomials)

    def variables(self) -> set[int]:
        """Get all variable indices present in this polynomial.

        Returns:
            A set of variable indices.
        """
        return {key for term in self.all_monomials() for key in term.variables}

    def all_monomials(self) -> set[Monomial]:
        """Get all non-zero monomials in this polynomial.

        Returns:
            A set of Monomial terms.
        """
        return self.monomials.copy()

    def __eq__(self, other: object) -> bool:
        """Check equality of two polynomials.

        Args:
            other: Another Polynomial, Monomial, or scalar.

        Returns:
            True if both represent the same polynomial.

        Raises:
            ValueError: If other is not a valid type.
        """
        if isinstance(other, (int, float, Fraction, Monomial)):
            other = Polynomial([other])
        if not isinstance(other, Polynomial):
            raise ValueError("Expected a polynomial, monomial or number")
        return self.monomials == other.monomials

    def subs(
        self,
        substitutions: int | float | Fraction | dict[int, int | float | Fraction],
    ) -> int | float | Fraction:
        """Evaluate the polynomial by substituting values for variables.

        Args:
            substitutions: A single value applied to all variables, or a
                dict mapping variable indices to values.

        Returns:
            The evaluated result.

        Raises:
            ValueError: If some variables are not given values.
        """
        if isinstance(substitutions, (int, float, Fraction)):
            substitutions = dict.fromkeys(self.variables(), substitutions)
        if not isinstance(substitutions, dict):
            raise ValueError("The substitutions should be a dictionary.")
        if not self.variables() <= substitutions.keys():
            raise ValueError("Some variables didn't receive their values.")

        ans: Fraction | float = Fraction(0)
        for m in self.all_monomials():
            ans += Monomial._rationalize_if_possible(m.substitute(substitutions))
        return Monomial._rationalize_if_possible(ans)

    def __str__(self) -> str:
        """Get a formatted string representation of the polynomial.

        Returns:
            A human-readable string.
        """
        sorted_monos = sorted(
            self.all_monomials(),
            key=lambda m: sorted(m.variables.items(), reverse=True),
            reverse=True,
        )
        return " + ".join(str(m) for m in sorted_monos if m.coeff != Fraction(0, 1))

    def poly_long_division(self, other: Polynomial) -> tuple[Polynomial, Polynomial]:
        """Perform polynomial long division.

        Args:
            other: The divisor Polynomial.

        Returns:
            A tuple (quotient, remainder).

        Raises:
            ValueError: For zero divisors, non-polynomials or negative powers.
        """
        if not isinstance(other, Polynomial):
            raise ValueError("Can only divide by another Polynomial.")

        if not other.monomials:
            raise ValueError("Cannot divide by zero polynomial.")
        if any(
            power < 0
            for poly in (self, other)
            for term in poly.monomials
            for power in term.variables.values()
        ):
            raise ValueError("Long division requires nonnegative powers")

        def order(term: Monomial) -> list[tuple[int, int]]:
            return sorted(term.variables.items(), reverse=True)

        lead = max(other.monomials, key=order)
        tail = other - lead
        pending = self.clone()
        quotient = []
        remainder = []
        while pending.monomials:
            term = max(pending.monomials, key=order)
            # Cancel the leading term explicitly, even with floating coefficients.
            pending.monomials.remove(term)
            if all(
                term.variables.get(v, 0) >= power for v, power in lead.variables.items()
            ):
                factor = term / lead
                quotient.append(factor)
                pending -= tail * factor
            else:
                remainder.append(term)
        return Polynomial(quotient), Polynomial(remainder)
