"""The Land Registry Plot

A surveyor's office keeps each land parcel as a chain of corner posts, listed in order with the last post joined back to the first.
Given the corner posts of one parcel in the arrays `xs` and `ys` (corner i stands at `xs[i]`, `ys[i]`) and a proposed well site at `(qx, qy)`, return `"inside"` if the well site lies within the parcel or on its boundary, and `"outside"` otherwise.
The parcel's outline never crosses itself, but it need not be convex.

### Constraints

* `xs` and `ys` each hold between 3 and 12 entries, one per corner post
* every corner coordinate is an integer from 0 to 1000000000 inclusive
* `qx` and `qy` are each an integer from 0 to 1000000000 inclusive
"""
import unittest
import itertools

def classifyPoint(xs, ys, qx, qy):
    """Return "inside" or "outside".

    Ray casting algorithm.
    However, sitting on the boundary is counted as inside the boundary.
    That means a boundary case can put us "inside" but cannot put us "outside".
    We need to know the inside/outside state to evaluate that condition.
    This means we need to handle the lines in order. Which means sorting them.
    Collect all the x-values of each boundary line that crosses y=qy. Sort and count.
    """
    points = list(zip(xs, ys))
    x_values = []
    # Iterate through all the boundary lines.
    for (ax, ay), (bx, by) in itertools.pairwise(points + points[:1]):
        # Skip if qy is not along the line (between the top and bottom).
        if not (ay <= qy <= by or by <= qy <= ay):
            continue
        # Find the x-value for the line at y = qy.
        if ax == bx:  # infinite slope; do not compute slope
            x_values.append(ax)
        else:
            slope = (by - ay) / (bx - ax)
            if slope == 0:  # no one x-value. Use x = qx as qx,qy sits on this bounary line.
                x = qx
            else:
                x = (qy - ay + slope * ax) / slope
            x_values.append(x)

    crossings = 0
    x_values.sort()
    # Count the crossings until we pass qx. Include boundary cases only if it puts us inside.
    for x in x_values:
        if x > qx or x == qx and crossings % 2:
            break
        crossings += 1
    return "inside" if crossings % 2 else "outside"

# m = (y2 - y1) / (x2 - x1)
# y - y1 = m(x - x1)
# qy - ay = m(x - ax)
# qy - ay = m*x - m*ax
# qy - ay + m*ax = m*x
# x = (qy - ay + m*ax) / m


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(classifyPoint([0, 10, 10, 0], [0, 0, 10, 10], 5, 5), "inside")
        self.assertEqual(classifyPoint([0, 10, 10, 0], [0, 0, 10, 10], 15, 5), "outside")
        self.assertEqual(classifyPoint([0, 10, 10, 0], [0, 0, 10, 10], 10, 5), "inside")
        self.assertEqual(classifyPoint([0, 10, 10, 0], [0, 0, 10, 10], 0, 0), "inside")
        self.assertEqual(classifyPoint([0, 10, 0], [0, 5, 10], 2, 5), "inside")
        self.assertEqual(classifyPoint([0, 4, 4, 2, 2, 0], [0, 0, 4, 4, 2, 2], 3, 3), "inside")
        self.assertEqual(classifyPoint([0, 4, 4, 2, 2, 0], [0, 0, 4, 4, 2, 2], 1, 3), "outside")
        self.assertEqual(classifyPoint([0, 8, 0], [0, 0, 8], 4, 4), "inside")
        self.assertEqual(classifyPoint([10, 0, 0, 10], [0, 0, 10, 10], 5, 5), "inside")
        self.assertEqual(classifyPoint([0, 10, 10, 8, 8, 6, 6, 4, 4, 2, 2, 0], [0, 0, 2, 2, 4, 4, 6, 6, 8, 8, 10, 10], 1, 5), "inside")

if __name__ == "__main__":
    unittest.main()
