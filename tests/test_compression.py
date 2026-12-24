import unittest
from io import BytesIO
from pathlib import Path
from random import Random

from algorithms.compression.elias import elias_delta, elias_gamma
from algorithms.compression.huffman_coding import HuffmanCoding, HuffmanWriter
from algorithms.compression.lzw_compression import lzw_decode, lzw_encode
from algorithms.compression.rle_compression import decode_rle, encode_rle


def test_huffman_writer_emits_eight_bits_per_character() -> None:
    output = BytesIO()
    writer = HuffmanWriter(output)
    for code in (0, 65, 255):
        writer.write_char(chr(code))
    assert output.getvalue() == bytes([0, 65, 255])


def test_huffman_coding(tmp_path: Path) -> None:
    source = tmp_path / "input.txt"
    encoded = tmp_path / "encoded.bin"
    decoded = tmp_path / "decoded.txt"
    rng = Random(1951)
    data = bytes(rng.randrange(256) for _ in range(10000))
    source.write_bytes(data)

    HuffmanCoding.encode_file(str(source), str(encoded))
    HuffmanCoding.decode_file(str(encoded), str(decoded))

    assert decoded.read_bytes() == data


class TestRLECompression(unittest.TestCase):
    def test_encode_rle(self):
        self.assertEqual(
            "12W1B12W3B24W1B14W",
            encode_rle(
                "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW"
            ),
        )

    def test_decode_rle(self):
        self.assertEqual(
            "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW",
            decode_rle("12W1B12W3B24W1B14W"),
        )


class TestEliasCoding(unittest.TestCase):
    def test_elias_gamma(self):
        correct_result = [
            "1",
            "010",
            "011",
            "00100",
            "00101",
            "00110",
            "00111",
            "0001000",
            "0001001",
            "0001010",
        ]

        result = [elias_gamma(i) for i in range(1, 11)]

        self.assertEqual(correct_result, result)
        with self.assertRaises(ValueError):
            elias_gamma(0)

    def test_elias_delta(self):
        correct_result = [
            "1",
            "0100",
            "0101",
            "01100",
            "01101",
            "01110",
            "01111",
            "00100000",
            "00100001",
            "00100010",
        ]

        result = [elias_delta(i) for i in range(1, 11)]

        self.assertEqual(correct_result, result)
        with self.assertRaises(ValueError):
            elias_delta(0)


class TestLZWCompression(unittest.TestCase):
    def test_lzw_encode(self):
        codes, dictionary = lzw_encode("ABABABA")
        self.assertEqual([0, 1, 2, 4], codes)
        self.assertEqual({0: "A", 1: "B"}, dictionary)

    def test_lzw_decode(self):
        self.assertEqual("ABABABA", lzw_decode([0, 1, 2, 4], {0: "A", 1: "B"}))

    def test_lzw_roundtrip(self):
        data = "TOBEORNOTTOBEORTOBEORNOT"
        encoded, dictionary = lzw_encode(data)
        decoded = lzw_decode(encoded, dictionary)
        self.assertEqual(data, decoded)

    def test_lzw_empty(self):
        self.assertEqual(([], {}), lzw_encode(""))
        self.assertEqual("", lzw_decode([], {}))


if __name__ == "__main__":
    unittest.main()
