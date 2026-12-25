"""Scheduling the Lighthouse Watch

A harbor master keeps a small lighthouse and must choose which of the offered watch shifts the keeper can actually stand.
Each shift i begins at hour `starts[i]` and runs for `lengths[i]` hours around a clock of `day` hours, so it covers that hour and every hour after it until its length runs out, wrapping past the last hour back to hour 0.
Two shifts can both be taken only if no hour is covered by both; shifts that touch at a single hour's boundary do not clash.
Return the largest number of shifts that can be taken together, or 0 if no shifts are offered.

### Constraints

* `starts` holds between 0 and 40 start hours
* `lengths` holds between 0 and 40 shift lengths
* every start hour is an integer from 0 to 23 inclusive
* every shift length is an integer from 1 to 23 inclusive
* the day length is an integer from 2 to 24 inclusive
"""
import unittest

def maxWatches(starts, lengths, day):
    # TODO: return the maximum number of non-overlapping circular shifts
    if not starts:
        return 0
    shifts = sorted(set((start, length) for start, length in zip(starts, lengths) if length < day))
    if set(lengths) == {1}:
        return sum(start < day for start, length in shifts)
    n = len(shifts)

    def solve(idx: int, first: int | None) -> int:
        if idx >= n:
            return 0
        # without
        most = solve(idx + 1, first)
        # with
        start, length = shifts[idx]
        if first is None:
            first = start
        end = start + length
        if end < day or (end % day) <= first:
            while idx < n and shifts[idx][0] < end:
                idx += 1
            mw = 1 + solve(idx, first)
            most = max(most, mw)
        return most

    return solve(0, None)





class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(maxWatches([0, 2, 6], [5, 4, 4], 10), 2)
        self.assertEqual(maxWatches([1, 4, 7], [2, 2, 2], 10), 3)
        self.assertEqual(maxWatches([0, 1], [1, 1], 2), 2)
        self.assertEqual(maxWatches([8, 0, 4], [3, 2, 2], 10), 2)
        self.assertEqual(maxWatches([8, 0, 7, 3], [3, 2, 2, 2], 10), 3)
        self.assertEqual(maxWatches([9, 1, 3, 5, 7], [2, 2, 2, 2, 2], 10), 5)
        self.assertEqual(maxWatches([], [], 24), 0)
        self.assertEqual(maxWatches([5], [1], 6), 1)
        self.assertEqual(maxWatches([0, 0, 0], [1, 1, 1], 10), 1)
        self.assertEqual(maxWatches([0, 23], [23, 1], 24), 2)
        self.assertEqual(maxWatches([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 24), 24)

if __name__ == "__main__":
    unittest.main()
