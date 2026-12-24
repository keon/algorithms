"""
RSA Encryption Algorithm

Implements RSA key generation, encryption, and decryption. RSA uses separate
public and private keys where ((x^e)^d) % n == x % n.

Warning:
    This is a textbook implementation for education. It does not implement
    secure padding, hardened prime generation, side-channel protections, or
    safe message encoding. Do not use it to protect real data.

Reference: https://en.wikipedia.org/wiki/RSA_(cryptosystem)

Complexity:
    Time:  O(2^(k/2)) trial divisions per k-bit candidate in the worst case
    Space: O(k) bits for the working integers
"""

from __future__ import annotations

import secrets


def _extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def _modinv(a: int, m: int) -> int:
    g, x, _ = _extended_gcd(a, m)
    if g != 1:
        raise ValueError(f"Modular inverse does not exist: gcd({a}, {m}) = {g}")
    return x % m


def generate_key(k: int, seed: int | None = None) -> tuple[int, int, int]:
    """Generate an RSA key triplet (n, e, d).

    Args:
        k: The number of bits in the modulus n, at least 5.
        seed: Optional random seed for reproducibility
            (ignored, kept for API compatibility).

    Returns:
        A tuple (n, e, d) where n is the modulus, e is the encryption
        exponent, and d is the decryption exponent.

    Examples:
        >>> n, e, d = generate_key(16)
    """

    if k < 5:
        raise ValueError("Expected at least 5 bits for two distinct odd primes")

    def _gen_prime(k: int, seed: int | None = None) -> int:
        """Generate a random prime with k bits.

        Args:
            k: The number of bits.
            seed: Unused, kept for API compatibility.

        Returns:
            A prime number.
        """

        def _is_prime(num: int) -> bool:
            if num == 2:
                return True
            return all(
                num % i != 0
                for i in range(2, int(num**0.5) + 1)
            )

        while True:
            key = secrets.randbelow(int(2**k) - int(2 ** (k - 1))) + int(2 ** (k - 1))
            if _is_prime(key):
                return key

    p_size = k // 2
    q_size = k - p_size

    e = _gen_prime(k, seed)

    # The totient below requires distinct primes. Retry both candidates
    # because their product can also be one bit shorter than requested.
    while True:
        p = _gen_prime(p_size, seed)
        q = _gen_prime(q_size, seed)
        n = p * q
        if p != q and n.bit_length() == k:
            break

    totient = (p - 1) * (q - 1)
    d = _modinv(e, totient)

    return int(n), int(e), int(d)


def encrypt(data: int, e: int, n: int) -> int:
    """Encrypt data using RSA public key.

    Args:
        data: The plaintext integer.
        e: The encryption exponent.
        n: The modulus.

    Returns:
        The encrypted integer.

    Examples:
        >>> encrypt(7, 23, 143)
        2
    """
    return pow(int(data), int(e), int(n))


def decrypt(data: int, d: int, n: int) -> int:
    """Decrypt data using RSA private key.

    Args:
        data: The encrypted integer.
        d: The decryption exponent.
        n: The modulus.

    Returns:
        The decrypted plaintext integer.

    Examples:
        >>> decrypt(2, 47, 143)
        7
    """
    return pow(int(data), int(d), int(n))
