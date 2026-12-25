"""The Closest Two Stars

An observatory catalogue lists stars by name, each with a position on the sky plane.
Star `i` is named `names[i]` and sits at `(xs[i], ys[i])`.
Return the names of the two stars that lie closest together in straight-line distance, listed in the order they appear in `names`.

### Constraints

* `names` has between 2 and 40 entries, all distinct.
* `xs` and `ys` each have the same length as `names`, between 2 and 40.
* Every x coordinate and every y coordinate is an integer from 0 to 1000000000 inclusive.
* No two stars share the same position, and exactly one pair is closest.
"""
import unittest

import itertools
def closestStars(names, xs, ys):
    # TODO: return the names of the closest pair of points
    return min(
        (((xs[a]-xs[b])**2+(ys[a]-ys[b])**2), [names[a], names[b]])
        for a, b in itertools. combinations(range(len(names)), r=2)
    )[1]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(closestStars(["alpha", "beta", "gamma", "delta"], [0, 1, 10, 20], [0, 0, 0, 0]), ["alpha", "beta"])
        self.assertEqual(closestStars(["a", "b", "c"], [0, 1, 2], [0, 100, 0]), ["a", "c"])
        self.assertEqual(closestStars(["p", "q", "r"], [0, 100, 0], [0, 1, 2]), ["p", "r"])
        self.assertEqual(closestStars(["zoe", "amy", "bob"], [0, 1, 10], [0, 0, 10]), ["zoe", "amy"])
        self.assertEqual(closestStars(["A", "B", "C", "D"], [0, 2, 5, 8], [0, 2, 0, 0]), ["A", "B"])
        self.assertEqual(closestStars(["u", "v", "w"], [0, 2, 5], [0, 100, 0]), ["u", "w"])
        self.assertEqual(closestStars(["p", "q", "r", "s"], [0, 10, 11, 20], [0, 10, 10, 20]), ["q", "r"])
        self.assertEqual(closestStars(["one", "two"], [5, 5], [0, 3]), ["one", "two"])
        self.assertEqual(closestStars(["p0", "p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8", "p9", "p10", "p11", "p12", "p13", "p14", "p15", "p16", "p17", "p18", "p19", "p20", "p21", "p22", "p23", "p24", "p25", "p26", "p27", "p28", "p29", "p30", "p31", "p32", "p33", "p34", "p35", "p36", "p37", "p38", "p39"], [0, 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78, 91, 105, 120, 136, 153, 171, 190, 210, 231, 253, 276, 300, 325, 351, 378, 406, 435, 465, 496, 528, 561, 595, 630, 666, 703, 741, 780], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]), ["p0", "p1"])

if __name__ == "__main__":
    unittest.main()
