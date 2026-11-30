"""The Encore in the Reel

A projectionist splices a strip of film frames and later finds that a run of frames has been copied again somewhere further along the same strip.

Given `frames`, where `frames[i]` is the value of frame i, return the longest run of consecutive frames that appears a second time at a different position in the strip.
The two copies may overlap, as long as both fit inside the strip and match frame for frame.
If several runs tie for longest, take the one that starts earliest, and report that first copy, not its echo.
Return an object with exactly two fields: `lo`, the 0-based position of the run's first frame, and `hi`, the 0-based position of its last frame, inclusive.
A run of a single frame has `lo` equal to `hi`.

### Constraints

* the strip has between 5 and 15 frames
* every frame value is an integer from 1 to 4 inclusive
"""
import unittest

def longestRepeat(frames):
    """Work out which stretch the story asks for, then set lo and hi to its first and last positions."""
    n = len(frames)
    best, lo, hi = 0, 0, 0
    for first in range(n - 1):
        for second in range(first + 1, n):
            run = 0
            while second + run < n and frames[first + run] == frames[second + run]:
                run += 1
            if run > best:
                best, lo, hi = run, first, first + run - 1
                if run == n - first:
                    return {"lo": lo, "hi": hi}
    return {"lo": lo, "hi": hi}

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(longestRepeat([3, 1, 2, 4, 1, 2, 3]), {"lo": 1, "hi": 2})
        self.assertEqual(longestRepeat([2, 3, 4, 4, 4, 1]), {"lo": 2, "hi": 3})
        self.assertEqual(longestRepeat([1, 2, 3, 4, 1, 2, 4, 3, 4]), {"lo": 0, "hi": 1})
        self.assertEqual(longestRepeat([2, 3, 1, 2, 4, 3, 1, 2, 4]), {"lo": 1, "hi": 4})
        self.assertEqual(longestRepeat([3, 1, 4, 1, 2]), {"lo": 1, "hi": 1})
        self.assertEqual(longestRepeat([2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]), {"lo": 0, "hi": 13})
        self.assertEqual(longestRepeat([4, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1]), {"lo": 1, "hi": 10})

if __name__ == "__main__":
    unittest.main()
