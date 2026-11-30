"""Two Pillars, One Span

A stone bridge crew sets pillars of given heights along a riverbank, one per site, and wants to know whether any pair of sites can carry a spanning deck between them.

The deck between sites i and j (with i before j) sits at the shorter of the two pillar heights, and it reaches across the gap between them.
Its carrying score is that shorter height multiplied by the number of sites between and including the two ends, that is, by j - i.
Given the pillar heights `heights` and a required score `target`, return true if some pair of sites scores at least `target`, and false otherwise.

### Constraints

* the number of sites is from 0 to 9
* every pillar height is an integer from 0 to 1000 inclusive
* `target` is an integer from 1 to 100000 inclusive
"""
import unittest

def canSpanRiver(heights, target):
    # return True if some pair of positions satisfies min(heights[i], heights[j]) * (j - i) >= target
    left, right = 0, len(heights) - 1
    while left < right:
        if (right - left) * min(heights[left], heights[right]) >= target:
            return True
        if heights[left] < heights[right]:
            cur = heights[left]
            while heights[left] <= cur:
                left += 1
        else:
            cur = heights[right]
            while heights[right] <= cur and left < right:
                right -= 1
    return False


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(canSpanRiver([4, 3, 2, 1, 4], 16), True)
        self.assertEqual(canSpanRiver([2, 1, 5, 1, 2], 8), True)
        self.assertEqual(canSpanRiver([10, 1], 5), False)
        self.assertEqual(canSpanRiver([1, 9, 9, 1], 9), True)
        self.assertEqual(canSpanRiver([0, 5, 0], 1), False)
        self.assertEqual(canSpanRiver([3, 3, 3], 6), True)
        self.assertEqual(canSpanRiver([], 3), False)
        self.assertEqual(canSpanRiver([5], 1), False)
        self.assertEqual(canSpanRiver([1, 8, 6, 2, 5, 4, 8, 3, 7], 49), True)

if __name__ == "__main__":
    unittest.main()
