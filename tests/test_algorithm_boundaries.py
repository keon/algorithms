"""Boundary cases and comparisons against small, independent reference results."""

from itertools import combinations_with_replacement, product
from math import prod

import pytest

from algorithms.array.merge_intervals import Interval, merge_intervals
from algorithms.array.rotate import rotate_v1, rotate_v2, rotate_v3
from algorithms.backtracking.combination_sum import combination_sum
from algorithms.bit_manipulation.binary_gap import binary_gap
from algorithms.bit_manipulation.count_flips_to_convert import count_flips_to_convert
from algorithms.bit_manipulation.count_ones import count_ones_iter, count_ones_recur
from algorithms.bit_manipulation.flip_bit_longest_sequence import flip_bit_longest_seq
from algorithms.bit_manipulation.gray_code import gray_to_binary
from algorithms.bit_manipulation.has_alternative_bit import has_alternative_bit_fast
from algorithms.compression.huffman_coding import HuffmanCoding
from algorithms.compression.rle_compression import decode_rle, encode_rle
from algorithms.dynamic_programming.job_scheduling import Job, schedule
from algorithms.dynamic_programming.longest_increasing import (
    longest_increasing_subsequence,
    longest_increasing_subsequence_optimized,
    longest_increasing_subsequence_optimized2,
)
from algorithms.dynamic_programming.max_product_subarray import (
    subarray_with_max_product,
)
from algorithms.heap.sliding_window_max import max_sliding_window as heap_window
from algorithms.queue.max_sliding_window import max_sliding_window
from algorithms.queue.zigzagiterator import ZigZagIterator
from algorithms.searching.find_min_rotate import find_min_rotate_recur
from algorithms.searching.first_occurrence import first_occurrence
from algorithms.searching.interpolation_search import interpolation_search
from algorithms.searching.jump_search import jump_search
from algorithms.searching.search_range import search_range
from algorithms.searching.search_rotate import search_rotate, search_rotate_recur
from algorithms.set.set_covering import greedy_set_cover, optimal_set_cover
from algorithms.sorting.bucket_sort import bucket_sort
from algorithms.sorting.counting_sort import counting_sort
from algorithms.sorting.meeting_rooms import can_attend_meetings
from algorithms.sorting.pigeonhole_sort import pigeonhole_sort
from algorithms.sorting.quick_sort import quick_sort
from algorithms.sorting.radix_sort import radix_sort
from algorithms.stack.is_consecutive import first_is_consecutive, second_is_consecutive
from algorithms.string.knuth_morris_pratt import knuth_morris_pratt
from algorithms.string.manacher import manacher


def test_sorted_searches_with_duplicates():
    for size in range(7):
        for values in combinations_with_replacement(range(3), size):
            items = list(values)
            for key in range(-1, 4):
                hits = [i for i, value in enumerate(items) if key == value]
                assert first_occurrence(items, key) == (hits or [-1])[0]
                bounds = [hits[0], hits[-1]] if hits else [-1, -1]
                assert search_range(items, key) == bounds
                for search in (jump_search, interpolation_search):
                    assert search(items, key) in (hits or [-1])
                for offset in range(size):
                    rotated = items[offset:] + items[:offset]
                    indices = [i for i, x in enumerate(rotated) if x == key] or [-1]
                    assert search_rotate(rotated, key) in indices
                    assert search_rotate_recur(rotated, 0, size - 1, key) in indices


def test_two_element_rotation():
    assert find_min_rotate_recur([2, 1], 0, 1) == 1
    for rotate in (rotate_v1, rotate_v2, rotate_v3):
        assert rotate([], 3) == []
        assert rotate([1, 2, 3], -1) == [2, 3, 1]


def test_sorting_boundaries():
    for sort in (bucket_sort, counting_sort, pigeonhole_sort, radix_sort):
        assert sort([]) == []
    assert counting_sort([100002, 100001]) == [100001, 100002]
    assert quick_sort([1] * 1200) == [1] * 1200


def test_max_product_includes_a_matching_slice():
    for size in range(1, 5):
        for values in product(range(-2, 3), repeat=size):
            items = list(values)
            slices = [items[i:j] for i in range(size) for j in range(i + 1, size + 1)]
            best, segment = subarray_with_max_product(items)
            assert segment in slices
            assert prod(segment) == best == max(map(prod, slices))


def test_increasing_subsequence_over_sparse_integers():
    for lis in (
        longest_increasing_subsequence,
        longest_increasing_subsequence_optimized,
        longest_increasing_subsequence_optimized2,
    ):
        assert lis([]) == 0
        assert lis([-4, -3, -3, 0, -1, 100000]) == 4
        assert lis([0]) == 1


def test_empty_schedule_and_unprofitable_jobs():
    assert schedule([]) == 0
    assert schedule([Job(0, 2, -5), Job(3, 4, 1)]) == 1
    with pytest.raises(ValueError):
        combination_sum([0, 1], 2)


def test_alternating_bits_across_word_sizes():
    for n in [*range(1024), int("10" * 50, 2)]:
        bits = bin(n)[2:]
        assert has_alternative_bit_fast(n) == ("00" not in bits and "11" not in bits)


def test_unsigned_bit_operations_reject_negative_values():
    for operation in (
        binary_gap,
        count_ones_iter,
        count_ones_recur,
        flip_bit_longest_seq,
        gray_to_binary,
    ):
        with pytest.raises(ValueError):
            operation(-1)
    with pytest.raises(ValueError):
        count_flips_to_convert(-1, 0)


def test_stack_checks_preserve_input():
    for check in (first_is_consecutive, second_is_consecutive):
        for values in ([1, 2, 3], [1, 3, 4]):
            original = values.copy()
            assert check(values) == (original == [1, 2, 3])
            assert values == original


def test_window_sizes_and_iterator_ownership():
    for window in (heap_window, max_sliding_window):
        assert window([2, 2, 1], 2) == [2, 2]
        assert window([1], 2) == []
        with pytest.raises(ValueError):
            window([1], 0)
    values = [1, 2]
    iterator = ZigZagIterator(values, values)
    assert [iterator.next() for _ in range(4)] == [1, 1, 2, 2]
    assert not iterator.has_next()
    assert values == [1, 2]


def test_special_characters_are_data():
    for text in ("123", "1:22a", "²²3", "a" * 12 + "11::", "1a2", ":::1"):
        assert decode_rle(encode_rle(text)) == text
    for text in ("$", "^", "^#$#^", "a$a"):
        assert manacher(text) == text
    assert knuth_morris_pratt("abc", "") == [0, 1, 2, 3]


def test_half_open_intervals():
    a, b = Interval(2, 5), Interval(5, 7)
    assert 2 in a and 5 not in a
    assert a[-1] == 4
    with pytest.raises(IndexError):
        _ = a[3]
    assert a.as_list() == [2, 3, 4]
    assert can_attend_meetings([b, a])
    assert not can_attend_meetings([a, Interval(3, 6)])
    assert merge_intervals([]) == []
    values = [[2, 4], [1, 3]]
    assert merge_intervals(values) == [[1, 4]]
    assert values == [[2, 4], [1, 3]]


def test_huffman_short_and_byte_aligned_files(tmp_path):
    source, encoded, restored = (tmp_path / name for name in ("src", "out", "raw"))
    for data in [b"", b"a", b"a" * 12, b"ab", b"ababababab", bytes(range(256))]:
        source.write_bytes(data)
        HuffmanCoding.encode_file(source, encoded)
        HuffmanCoding.decode_file(encoded, restored)
        assert restored.read_bytes() == data


def test_set_cover_compares_elements_not_cardinality():
    for cover in (greedy_set_cover, optimal_set_cover):
        assert cover({1, 2}, {"a": {1, 3}}, {"a": 1}) is None
        assert list(cover({1, 2}, {"a": {1, 2, 3}}, {"a": 1})) == ["a"]


def test_sequence_variants_with_repeats_and_boundaries():
    from algorithms.array.longest_non_repeat import get_longest_non_repeat_v3
    from algorithms.backtracking.palindrome_partitioning import (
        palindromic_substrings_iter,
    )
    from algorithms.string.fizzbuzz import fizzbuzz, fizzbuzz_with_helper_func
    from algorithms.string.validate_coordinates import (
        is_valid_coordinates_1,
        is_valid_coordinates_regular_expression,
    )
    from algorithms.string.z_algorithm import z_search

    assert z_search("a$a", "a") == [0, 2]
    assert z_search("$$$", "$$") == [0, 1]
    assert get_longest_non_repeat_v3("abba") == (2, "ab")
    assert sorted(palindromic_substrings_iter("aa")) == [["a", "a"], ["aa"]]
    assert fizzbuzz_with_helper_func(30) == fizzbuzz(30)
    for valid in is_valid_coordinates_1, is_valid_coordinates_regular_expression:
        assert valid("90, -180")
        assert valid("-90.0, 180.00")
        for invalid in ("91, 0", "90.1, 0", "0, 180.01", "0, 181", "0, e, 5"):
            assert not valid(invalid)
