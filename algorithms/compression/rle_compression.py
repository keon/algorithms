"""
Run-Length Encoding (RLE)

A simple lossless compression algorithm that encodes consecutive repeated
characters as a count followed by the character. Decompression fully recovers
the original data. Digit runs use the form :count:digit.

Reference: https://en.wikipedia.org/wiki/Run-length_encoding

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from itertools import groupby


def encode_rle(data: str) -> str:
    """Compress a string using run-length encoding.

    Args:
        data: The input string to compress.

    Returns:
        The RLE-encoded string.

    Examples:
        >>> encode_rle("aaabbc")
        '3a2b1c'
        >>> encode_rle("")
        ''
    """
    runs = []
    for char, group in groupby(data):
        count = sum(1 for _ in group)
        # Prefix digit runs so their final digit is unambiguously the payload.
        marker = ":" if char.isdigit() else ""
        runs.append(f"{marker}{count}{marker}{char}")
    return "".join(runs)


def decode_rle(data: str) -> str:
    """Decompress a run-length encoded string.

    Args:
        data: The RLE-encoded string.

    Returns:
        The decoded original string.

    Examples:
        >>> decode_rle("3a2b1c")
        'aaabbc'
        >>> decode_rle("")
        ''
    """
    runs = []
    i = 0
    while i < len(data):
        digit_run = data[i] == ":"
        if digit_run:
            i += 1
        start = i
        while i < len(data) and "0" <= data[i] <= "9":
            i += 1
        if start == i or i == len(data):
            raise ValueError("Incomplete RLE run")
        count = int(data[start:i])
        if digit_run:
            if data[i] != ":" or i + 1 == len(data) or not data[i + 1].isdigit():
                raise ValueError("Invalid RLE digit run")
            i += 1
        runs.append(data[i] * count)
        i += 1
    return "".join(runs)
