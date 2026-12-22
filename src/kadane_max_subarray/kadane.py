"""Kadane's algorithm, built from scratch: finds the maximum sum of
any contiguous subarray in O(n) time and O(1) space, rather than
the O(n^2) or O(n^3) a brute-force scan of every possible subarray
would need - by tracking, at each position, the best sum of a
subarray *ending exactly there*, and resetting that running sum
whenever it would otherwise drag the total below starting fresh."""

from __future__ import annotations

__all__ = ["KadaneError", "max_subarray_sum", "max_subarray"]


class KadaneError(ValueError):
    pass


def max_subarray_sum(values: list[float]) -> float:
    """Returns the maximum possible sum of a contiguous, non-empty
    subarray of `values`.

    `best_ending_here` tracks the maximum sum of a subarray ending
    at the current position - either extending the subarray that
    ended at the previous position (if that's still worth carrying
    forward) or starting fresh at the current element alone. A
    negative running sum is never worth carrying into the next
    element: continuing it can only make any future sum smaller
    than if that next element started its own subarray instead,
    which is exactly what `max(value, best_ending_here + value)`
    captures - falling back to starting fresh whenever the carried
    sum has gone net-negative.
    """
    if not values:
        raise KadaneError("values must be non-empty")

    best_ending_here = values[0]
    best_overall = values[0]

    for value in values[1:]:
        best_ending_here = max(value, best_ending_here + value)
        best_overall = max(best_overall, best_ending_here)

    return best_overall


def max_subarray(values: list[float]) -> list[float]:
    """Returns the actual contiguous subarray (not just its sum)
    that achieves the maximum sum - the leftmost one, if several
    subarrays tie for the maximum sum."""
    if not values:
        raise KadaneError("values must be non-empty")

    best_ending_here = values[0]
    best_overall = values[0]
    start_of_current = 0
    best_start, best_end = 0, 0

    for i in range(1, len(values)):
        if values[i] > best_ending_here + values[i]:
            best_ending_here = values[i]
            start_of_current = i
        else:
            best_ending_here += values[i]

        if best_ending_here > best_overall:
            best_overall = best_ending_here
            best_start, best_end = start_of_current, i

    return values[best_start : best_end + 1]
