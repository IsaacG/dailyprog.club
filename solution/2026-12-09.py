"""The Symmetric Bench

A jeweller lines up finished beads on a felt bench, one colour per bead.
A run of neighbouring beads is balanced when the beads in it can be laid out in some order that reads the same from both ends.
The jeweller wants the longest balanced run on the bench, and, when two or more runs are equally long, the one sitting furthest toward the start.

Given `values`, where `values[i]` is the colour of the bead at position i, return an object with two fields: `lo`, the 0-based position of the run's first bead, and `hi`, the 0-based position of its last bead, inclusive.
A run of one bead has `lo` equal to `hi`, and some balanced run always exists.

### Constraints

* the bench has between 2 and 15 beads
* every colour is a whole number from 1 to 4
"""
import unittest
import collections

def longestMirrorStretch(values):
    # TODO: work out which stretch the story asks for, then set lo and hi to its first and last positions
    n = len(values)
    len_b, start_b, end_b = 1, 0, 0
    for start in range(n):
        for end in range(start, n):
            c = collections.Counter(values[start:end + 1])
            if sum(v % 2 == 1 for v in c.values()) <= 1 and end - start + 1 > len_b:
                len_b = end - start + 1
                start_b, end_b = start, end
    return {"lo": start_b, "hi": end_b}


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(longestMirrorStretch([1, 2, 2, 1]), {"lo": 0, "hi": 3})
        self.assertEqual(longestMirrorStretch([1, 1, 2]), {"lo": 0, "hi": 2})
        self.assertEqual(longestMirrorStretch([1, 2, 1, 3, 1]), {"lo": 0, "hi": 2})
        self.assertEqual(longestMirrorStretch([1, 2]), {"lo": 0, "hi": 0})
        self.assertEqual(longestMirrorStretch([1, 2, 3, 1, 1]), {"lo": 2, "hi": 4})
        self.assertEqual(longestMirrorStretch([1, 1, 1, 2]), {"lo": 0, "hi": 2})
        self.assertEqual(longestMirrorStretch([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]), {"lo": 0, "hi": 14})

if __name__ == "__main__":
    unittest.main()
