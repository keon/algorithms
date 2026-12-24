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


def test_array_bounds_and_input_preservation():
    from algorithms.array import garage, missing_ranges, move_zeros, plus_one_v1, top_1

    for invalid in ([1, 2], [0, 1, 1], [0, 0]):
        with pytest.raises(ValueError):
            garage(invalid, invalid[::-1])
    assert missing_ranges([-3, 0, 0, 5, 12], 0, 6) == [(1, 4), (6, 6)]
    assert top_1([]) == []
    digits = [9, 9]
    assert plus_one_v1(digits) == [1, 0, 0]
    assert digits == [9, 9]
    moved = move_zeros([0, False, 0.0, "x"])
    assert moved[0] is False and type(moved[1]) is float
    assert moved[2:] == ["x", 0]


def test_n_sum_handles_arbitrary_comparator_signs_and_duplicates():
    from itertools import combinations

    from algorithms.array import n_sum

    values = [-3, -3, 0, 1, 2, 3, 3]
    for size in range(2, 6):
        expected = sorted({p for p in combinations(values, size) if sum(p) == 0})
        result = n_sum(size, values[::-1], 0, compare_pair=lambda a, b, t: a + b - t)
        assert result == [list(p) for p in expected]
    assert n_sum(1, [0], 0) == []


def test_n_sum_callbacks_apply_to_pairs_after_reducing_the_target():
    from algorithms.array import n_sum

    checked = []

    def compare_pair(a, b, remaining):
        checked.append((a, b, remaining))
        return a + b - remaining

    values = [3, 2, 1, 2]
    assert n_sum(3, values, 6, compare_pair=compare_pair) == [[1, 2, 3]]
    assert (2, 3, 5) in checked
    assert values == [1, 2, 2, 3]


def test_n_sum_can_group_records_by_the_value_used_for_comparison():
    from algorithms.array import n_sum

    items = [(2, "pen"), (8, "book"), (2, "pad"), (8, "mug")]
    assert n_sum(
        2,
        items,
        10,
        compare_pair=lambda a, b, target: a[0] + b[0] - target,
        same_closure=lambda a, b: a[0] == b[0],
    ) == [[(2, "pad"), (8, "mug")]]


@pytest.mark.parametrize("keyword", ["sum_closure", "compare_closure"])
def test_n_sum_rejects_removed_callbacks(keyword):
    from algorithms.array import n_sum

    with pytest.raises(TypeError, match=keyword):
        n_sum(2, [1, 2], 3, **{keyword: lambda a, b: a + b})


def test_zero_negative_and_repeated_terms():
    from algorithms.backtracking.array_sum_combinations import (
        array_sum_combinations,
        unique_array_sum_combinations,
    )
    from algorithms.backtracking.subsets_unique import subsets_unique

    args = ([3, 3], [0, -2], [0, -2], 1)
    triples = [[3, 0, -2], [3, -2, 0]]
    assert array_sum_combinations(*args) == triples * 2
    assert unique_array_sum_combinations(*args) == list(map(tuple, triples))
    assert sorted(subsets_unique([2, 1, 2])) == [
        (),
        (1,),
        (1, 2),
        (1, 2, 2),
        (2,),
        (2, 2),
    ]


def test_dynamic_programming_empty_and_impossible_inputs():
    from algorithms.dynamic_programming.bitmask import tsp
    from algorithms.dynamic_programming.coin_change import count
    from algorithms.dynamic_programming.combination_sum import (
        combination_sum_bottom_up,
        combination_sum_topdown,
    )
    from algorithms.dynamic_programming.count_paths_dp import (
        count_paths_dp,
        count_paths_memo,
        count_paths_recursive,
    )

    assert tsp([]) == 0
    with pytest.raises(ValueError):
        tsp([[0], [1]])
    assert count([1, 1, 2], 3) == 2
    for solve in (count, combination_sum_bottom_up, combination_sum_topdown):
        assert solve([1, 2], -1) == 0
        with pytest.raises(ValueError):
            solve([0, 1], 2)
    for paths in (count_paths_dp, count_paths_recursive, count_paths_memo):
        assert paths(0, 1) == paths(1, -1) == 0


def test_costs_and_counts_at_boundaries():
    from algorithms.dynamic_programming.egg_drop import egg_drop
    from algorithms.dynamic_programming.k_factor import find_k_factor
    from algorithms.dynamic_programming.planting_trees import planting_trees

    assert egg_drop(2, 0) == 0
    assert egg_drop(2, 500500) == 1000
    assert find_k_factor(0, 0) == 1
    assert find_k_factor(7, 2) == 1  # abbabba
    assert schedule([Job(2, 2, 5), Job(1, 2, 7), Job(2, 3, 9)]) == 21
    assert planting_trees([], 5, 10) == 0
    assert planting_trees([0, 3], 10, 4) == 5
    assert planting_trees([0, 0, 10, 10], 10, 3) == 6
    with pytest.raises(ValueError):
        planting_trees([3], 5, 10)


def test_signed_sorts_and_stream_frequencies():
    from algorithms.sorting import bucket_sort, radix_sort
    from algorithms.streaming import misras_gries, one_sparse

    for values in ([-7, -1, -9], [0, 0], [10**50, -2, -2, 0, -(10**50)]):
        for sort in (bucket_sort, radix_sort):
            assert sort(values.copy()) == sorted(values)
    assert misras_gries([1, 2, 2, 1], 2) == {"1": 2, "2": 2}
    assert one_sparse([(1 << 65, "+"), (0, "+"), (0, "-")]) == 1 << 65
    assert one_sparse([(1, "+"), (3, "+")]) is None
    with pytest.raises(ValueError):
        one_sparse([(1, "?")])
