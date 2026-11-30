"""Patching the Cistern Line

The crew keeps a stock of spare pipe segments in the yard, and segment `i` reaches from `starts[i]` to `ends[i]` along the run.
A leak has opened along the run from `targetStart` to `targetEnd`, and the foreman wants the fewest spare segments laid end to end so that every point of that stretch sits under one of them.
Segments that meet exactly at an end join with no gap; even the smallest uncovered sliver is a leak left running.
Return that smallest number of segments, or `-1` if the stock cannot span the stretch at all.

### Constraints

* `starts` and `ends` both hold between 0 and 100 entries, and they always hold the same number
* every start and end coordinate is an integer from -1000000 to 1000000 inclusive
* `targetStart` and `targetEnd` are integers from -1000000 to 1000000 inclusive, with `targetStart` less than `targetEnd`
"""
import unittest
import functools

def minCover(starts, ends, targetStart, targetEnd):
    # TODO: return the fewest intervals whose union covers the whole target segment, or -1
    n = len(starts)
    segments = sorted(zip(starts, ends), key=lambda x: (x[0], -x[1]))

    @functools.cache
    def fewest(idx: int, pos: int) -> int:
        # The leak is covered. No more segments needed.
        if pos >= targetEnd:
            return 0
        # Skip segments that end before this position.
        while idx < n and segments[idx][1] <= pos:
            idx += 1
        # No segments left, or they start after the leak. No solution to cover the leak.
        if idx == n or segments[idx][0] > pos:
            return -1
        # Options: skip segment or use segment.
        skip_segment = fewest(idx + 1, pos)
        use_segment = fewest(idx + 1, segments[idx][1])
        # Add to the segment count if using it can cover the leak.
        if use_segment != -1:
            use_segment += 1
        options = {skip_segment, use_segment}
        # If one solution covers the leak and the other does not, discard the latter.
        if len(options) == 2 and -1 in options:
            options.remove(-1)
        return min(options)

    return fewest(0, targetStart)



class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(minCover([0, 2, 4], [2, 4, 6], 0, 6), 3)
        self.assertEqual(minCover([], [], 0, 5), -1)
        self.assertEqual(minCover([0], [10], 2, 5), 1)
        self.assertEqual(minCover([0, 2], [2, 4], 0, 4), 2)
        self.assertEqual(minCover([0, 6], [2, 10], 0, 10), -1)
        self.assertEqual(minCover([0, 0, 2], [2, 10, 12], 0, 10), 1)
        self.assertEqual(minCover([0, 4, 5], [5, 10, 6], 0, 10), 2)
        self.assertEqual(minCover([0, 2], [1, 3], 0, 3), -1)
        self.assertEqual(minCover([-10], [-2], -7, -3), 1)
        self.assertEqual(minCover([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100], 0, 100), 100)

if __name__ == "__main__":
    unittest.main()
