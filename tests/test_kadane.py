import random

import pytest

from kadane_max_subarray import KadaneError, max_subarray, max_subarray_sum


def _brute_force_sum(values: list[float]) -> float:
    best = values[0]
    for i in range(len(values)):
        running = 0
        for j in range(i, len(values)):
            running += values[j]
            best = max(best, running)
    return best


class TestMaxSubarraySum:
    def test_the_classic_leetcode_example(self):
        assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6

    def test_a_single_negative_element(self):
        assert max_subarray_sum([-5]) == -5

    def test_all_negative_elements_returns_the_least_negative_one(self):
        assert max_subarray_sum([-1, -2, -3]) == -1

    def test_a_single_positive_element(self):
        assert max_subarray_sum([5]) == 5

    def test_all_positive_elements_sums_everything(self):
        assert max_subarray_sum([1, 2, 3, 4]) == 10

    def test_an_empty_list_is_rejected(self):
        with pytest.raises(KadaneError):
            max_subarray_sum([])


class TestMaxSubarray:
    def test_returns_the_actual_subarray_achieving_the_maximum_sum(self):
        assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == [4, -1, 2, 1]

    def test_an_empty_list_is_rejected(self):
        with pytest.raises(KadaneError):
            max_subarray([])

    def test_the_returned_subarray_sum_matches_max_subarray_sum(self):
        values = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        assert sum(max_subarray(values)) == max_subarray_sum(values)


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_a_brute_force_scan(self):
        """The core correctness property for max_subarray_sum: the
        running-sum-with-reset approach must match a direct
        brute-force scan of every possible contiguous range's sum,
        across many random lists mixing positive and negative
        values - confirming the reset-when-negative logic never
        misses a better subarray that starts somewhere in the
        middle of a run that briefly dipped negative."""
        rng = random.Random(1)
        for _ in range(300):
            n = rng.randint(1, 20)
            values = [rng.randint(-10, 10) for _ in range(n)]
            assert max_subarray_sum(values) == _brute_force_sum(values)

    def test_max_subarray_is_always_an_actual_contiguous_slice_with_the_right_sum(self):
        rng = random.Random(2)
        for _ in range(300):
            n = rng.randint(1, 20)
            values = [rng.randint(-10, 10) for _ in range(n)]
            result = max_subarray(values)
            expected_sum = _brute_force_sum(values)
            assert sum(result) == expected_sum
            assert any(
                values[i : i + len(result)] == result
                for i in range(len(values) - len(result) + 1)
            )
