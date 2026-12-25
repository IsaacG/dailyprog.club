"""Matching the Stencil Run

A print shop runs a long strip of fabric through a stencil press, and the strip is cut into identical panels afterward. `data` is the strip as a string of `0` and `1` characters, and `width` is the length of each panel, so the strip splits into consecutive panels of that many characters.
The shop wants every panel to come out identical, but the press can only be corrected by flipping one character at a time, changing a single `0` to `1` or a single `1` to `0` anywhere on the strip.
Return the smallest number of single-character flips that makes all the panels exactly the same string.

The shared panel need not match any panel the strip already has; any string of `width` characters is allowed.

### Constraints

* the length of `data` is between 1 and 80 characters
* `width` is between 1 and 8 and divides the length of `data` evenly
"""
import unittest

import collections
import itertools

def minFlips(data, width):
    # TODO: return the minimum total number of single-character changes to make all blocks identical
    return sum(
        collections.Counter(i).most_common(2)[1][1]
        for i in zip(*itertools.batched(data, width))
        if len(set(i)) > 1
    )


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(minFlips("010010110", 3), 1)
        self.assertEqual(minFlips("011101110", 3), 3)
        self.assertEqual(minFlips("101001", 2), 2)
        self.assertEqual(minFlips("00011011", 2), 4)
        self.assertEqual(minFlips("0110", 2), 2)
        self.assertEqual(minFlips("0", 1), 0)
        self.assertEqual(minFlips("10101010", 8), 0)
        self.assertEqual(minFlips("01010101010101010101010101010101010101010101010101010101010101010101010101010101", 8), 0)

if __name__ == "__main__":
    unittest.main()
