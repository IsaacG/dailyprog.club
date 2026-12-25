"""The Marquee Around the Corner

A theatre's light board is a ring of panels, each with its own width and height, and the crew hangs one marquee banner across a run of neighbouring panels.
The banner spans those panels side by side, so its width is the sum of their widths, and it stands no taller than the shortest panel it covers.
A run may wrap past the last panel back to the first, but no panel is covered twice.

Given `panels`, where `panels[i]` is the pair `[width, height]` of panel i, return the largest area (width times height) a banner can have.

### Constraints

* 1 <= the number of panels <= 8
* every panel width is an integer from 1 to 10000 inclusive
* every panel height is an integer from 1 to 10000 inclusive
"""
import unittest

def maxRingRectangle(panels):
    n = len(panels)
    doubled = panels * 2

    best = 0
    for start in range(n):
        panels = doubled[start:start + n]
        min_height = panels[0][1]
        cum_width = 0
        for width, height in panels:
            cum_width += width
            min_height = min(min_height, height)
            best = max(best, cum_width * min_height)
    return best


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(maxRingRectangle([[1, 2], [2, 5], [3, 4], [1, 3]]), 20)
        self.assertEqual(maxRingRectangle([[1, 5], [1, 2], [1, 5]]), 10)
        self.assertEqual(maxRingRectangle([[10, 5], [1, 2], [1, 2]]), 50)
        self.assertEqual(maxRingRectangle([[1, 5], [1, 1], [1, 5], [1, 1]]), 5)
        self.assertEqual(maxRingRectangle([[7, 3]]), 21)
        self.assertEqual(maxRingRectangle([[1, 10], [9, 1]]), 10)
        self.assertEqual(maxRingRectangle([[5, 5], [5, 5]]), 50)
        self.assertEqual(maxRingRectangle([[1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1]]), 8)

if __name__ == "__main__":
    unittest.main()
