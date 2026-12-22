# kadane-max-subarray

Kadane's algorithm, built entirely from scratch: finds the maximum
sum of any contiguous subarray in O(n) time and O(1) extra space,
by tracking the best sum of a subarray ending at each position and
resetting whenever carrying it forward would only make things worse.

## Decisions worth knowing

- **`best_ending_here = max(value, best_ending_here + value)` is
  the entire algorithm.** A running sum that's gone net-negative is
  never worth carrying forward - continuing it can only shrink any
  future sum compared to letting the next element start its own
  subarray instead. This single comparison, applied once per
  element, is what replaces an O(n²) scan of every possible
  (start, end) pair.
- **`max_subarray` (returning the actual elements, not just the
  sum) tracks the start index of the current running subarray
  separately**, resetting it exactly when the running sum itself
  resets - so the start and end indices recorded whenever a new
  best sum is found always correspond to a genuinely contiguous
  slice, confirmed directly in the tests by checking the result
  against the original array with `in`-style slice matching.
- **An empty input is rejected rather than silently returning 0 or
  `-inf`** - "the maximum sum of a non-empty contiguous subarray"
  is undefined for an empty array, so raising is more honest than
  picking an arbitrary convention.

## Usage

```python
from kadane_max_subarray import max_subarray_sum, max_subarray

max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])  # 6
max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])      # [4, -1, 2, 1]
```

## Tests

`pytest` (11 tests) plus an end-to-end demo: a daily-P&L best-
stretch scenario, degenerate cases (all-negative, all-positive,
single element), rejecting empty input, a direct performance
comparison against brute force on 20,000 elements (roughly 7000x
faster), and 300 random lists checked against both the brute-force
sum and that the returned subarray is a genuine contiguous slice.

- `test_many_random_lists_match_a_brute_force_scan` and
  `test_max_subarray_is_always_an_actual_contiguous_slice_with_the_right_sum`
  are the strongest available correctness checks - confirming the
  reset-when-negative logic never misses a better subarray that
  starts partway through a run which briefly dipped negative.

## Known limitations

- On ties (multiple subarrays with the same maximum sum),
  `max_subarray` returns the leftmost one, as a natural consequence
  of only updating the best-so-far on a strict improvement - this
  isn't configurable.
- This solves the one-dimensional version of the problem; the
  2D "maximum sum submatrix" variant is a related but more involved
  problem, not provided here.
