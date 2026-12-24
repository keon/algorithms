"""Edge cases for text transformations and word segmentation."""

from importlib import import_module

import pytest

from algorithms.string.encode_decode import decode, encode
from algorithms.string.repeat_string import repeat_string
from algorithms.string.repeat_substring import repeat_substring
from algorithms.string.rotate import rotate, rotate_alt
from algorithms.string.strip_url_params import (
    strip_url_params1,
    strip_url_params2,
    strip_url_params3,
)
from algorithms.string.word_squares import word_squares


def test_sentence_counts_belong_to_one_call():
    module = import_module("algorithms.string.make_sentence")
    words = ["", "a", "aa", "a"]
    assert module.make_sentence("aaa", words)
    assert module.count == 3
    assert not module.make_sentence("aaab", words)
    assert module.count == 0
    assert module.make_sentence("", [])
    assert module.count == 1


def test_query_filter_preserves_raw_values_and_fragment():
    url = "https://x.test/?name=a%20b&limit=10&%6Eame=c&empty=&id=2#tab"
    for strip in (strip_url_params1, strip_url_params2, strip_url_params3):
        assert strip(url, ["limit", "id"]) == "https://x.test/?name=a%20b&empty=#tab"
        assert strip("x?a=1#f", ["a"]) == "x#f"
        assert strip("x#f?name=a") == "x#f?name=a"


def test_length_prefix_must_advance_and_fit():
    assert decode(encode("a:b c")) == ["a:b", "c"]
    assert decode("0:1:a") == ["", "a"]
    for malformed in ("00", "-3:ab", "2:x", "1:a4:bc"):
        with pytest.raises(ValueError):
            decode(malformed)


def test_empty_words_and_large_rotations():
    for transform in (rotate, rotate_alt):
        assert transform("", 1) == ""
        assert transform("abc", -1) == transform("abc", 10**20 + 1) == "cab"
    assert repeat_string("", "ab") == -1
    assert repeat_string("ab", "") == 0
    assert repeat_string("abcd", "dabcda") == 3
    assert not repeat_substring("")
    assert word_squares([]) == []
    with pytest.raises(ValueError):
        word_squares(["a", "ab"])


def test_binary_carry_across_unequal_lengths():
    from algorithms.string.add_binary import add_binary

    assert add_binary("1" * 1000, "1") == "1" + "0" * 1000
    with pytest.raises(ValueError):
        add_binary("21", "1")
