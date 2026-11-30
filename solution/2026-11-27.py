"""The Probe's Quiet Stretch

A deep-space probe logs its attitude drift once an hour on two axes: `pitch[i]` and `yaw[i]` are the signed nudges it picked up during hour `i`.
Mission control is hunting the log for its longest calm, a run of consecutive hours at the end of which the probe pointed exactly where it had pointed when the run began.

A run of one or more consecutive hours is quiet when its pitch nudges add up to zero and its yaw nudges add up to zero.
Return the number of hours in the longest quiet run, or 0 if the log has none.

### Constraints

* `pitch` and `yaw` have the same length, from 0 to 50 hours
* every nudge in `pitch` and `yaw` is an integer from -50 to 50
"""
import unittest

import collections
import itertools

def longestQuietStretch(pitch, yaw):
    # TODO: return the length of the longest quiet run of hours
    best = 0
    prior_pitch = collections.defaultdict(set)
    prior_yaw = collections.defaultdict(set)
    prior_pitch[0].add(-1)
    prior_yaw[0].add(-1)
    for i, (p, y) in enumerate(zip(itertools.accumulate(pitch), itertools.accumulate(yaw))):
        if overlap := prior_pitch[p] & prior_yaw[y]:
            best = max(best, i - min(overlap))
        prior_pitch[p].add(i)
        prior_yaw[y].add(i)
    return best




class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(longestQuietStretch([2, -1, 3, -4, 1, 0, 2], [1, 1, -2, 0, 3, -3, 0]), 4)
        self.assertEqual(longestQuietStretch([1, -1, 2, 2, -2, -2], [3, 0, -1, -2, 0, 1]), 0)
        self.assertEqual(longestQuietStretch([3, -3, 1, 4], [-2, 2, 5, 1]), 2)
        self.assertEqual(longestQuietStretch([4, 0, -1], [2, 0, 3]), 1)
        self.assertEqual(longestQuietStretch([1, 2, 3], [0, 0, 1]), 0)
        self.assertEqual(longestQuietStretch([], []), 0)
        self.assertEqual(longestQuietStretch([5, -5, 5, -5], [1, 1, 1, 1]), 0)
        self.assertEqual(longestQuietStretch([1, -1, 1, -1, 2, -2], [2, -2, 0, 0, 1, -1]), 6)

if __name__ == "__main__":
    unittest.main()
