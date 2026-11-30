"""Staking Out the Community Plot

A community garden's plot is marked by posts driven at its corners, and the deed records each post by its coordinates on the survey grid.
The posts are listed in the order a walker meets them going once around the boundary, and the boundary is allowed to bend inward where a shed or a tree pushed it in.

Given `xs` and `ys`, where post i stands at (`xs[i]`, `ys[i]`), return the area of ground the plot encloses.

### Constraints

* 3 <= n <= 12, where `n` is the number of posts
* `xs` and `ys` both have exactly `n` entries
* every coordinate is an integer from 0 to 1000 inclusive
* the posts form a simple closed boundary, with no two edges crossing
"""
import unittest

def plotArea(xs, ys):
    """Return the enclosed area."""
    n = len(xs)
    # Shoelace algorithm.
    return abs(
        sum(
            xs[i] * ys[(i + 1) % n] - xs[(i + 1) % n] * ys[i]
            for i in range(n)
        ) / 2
    )


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(plotArea([0, 4, 4, 0], [0, 0, 4, 4]), 16)
        self.assertEqual(plotArea([1, 7, 1], [1, 1, 4]), 9)
        self.assertEqual(plotArea([1, 1, 6, 6], [1, 5, 5, 1]), 20)
        self.assertEqual(plotArea([0, 4, 4, 2, 0], [0, 0, 4, 1, 4]), 10)
        self.assertEqual(plotArea([2, 4, 4, 6, 6, 4, 4, 2, 2, 0, 0, 2], [0, 0, 2, 2, 4, 4, 6, 6, 4, 4, 2, 2]), 20)

if __name__ == "__main__":
    unittest.main()
