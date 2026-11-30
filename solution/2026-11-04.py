"""Hanging the Lantern Strand

A festival crew strings lanterns at uneven heights along the lane and wants to know how high the whole strand can be raised before the gaps between lanterns get too wide to hang paper garlands across.

At any chosen height, a lantern still counts as a post if it reaches that height, and the two ends of the lane always count as posts.
The garland can be hung only if no two neighbouring posts are more than `stride` positions apart, counting the ends as posts too.
Given the lantern heights `heights`, where `heights[i]` is the height of the lantern at position i, and the reach `stride`, return an object with a single field `level` holding the greatest height at which the garland can still be hung.

### Constraints

* 1 <= n <= 12, where `n` is the number of lanterns
* every height in `heights` is an integer from 0 to 20 inclusive, and at least one is above 0
* 1 <= `stride` <= n
"""
import unittest
import itertools

def garlandLevel(heights, stride):
    """Work out the height the story asks for, then set level to it."""
    for level in range(min(heights[0], heights[-1]) + 1)[::-1]:
        reaches = [idx for idx, ht in enumerate(heights) if ht >= level]
        for a, b in itertools.pairwise(reaches):
            if b - a > stride:
                break
        else:
            return {"level": level}


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(garlandLevel([8, 3, 5, 3, 8], 2), {"level": 5})
        self.assertEqual(garlandLevel([1, 1, 9, 1, 1], 1), {"level": 1})
        self.assertEqual(garlandLevel([5, 1, 5], 1), {"level": 1})
        self.assertEqual(garlandLevel([4, 4, 4, 4], 1), {"level": 4})
        self.assertEqual(garlandLevel([1, 1, 9, 1], 2), {"level": 1})
        self.assertEqual(garlandLevel([3], 1), {"level": 3})
        self.assertEqual(garlandLevel([0, 5, 0], 1), {"level": 0})
        self.assertEqual(garlandLevel([5, 2, 0, 0, 2, 5], 3), {"level": 2})
        self.assertEqual(garlandLevel([12, 3, 7, 1, 9, 2, 5, 11, 4, 8, 6, 10], 2), {"level": 5})

if __name__ == "__main__":
    unittest.main()
