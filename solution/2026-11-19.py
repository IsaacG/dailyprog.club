"""Reading the Fleet's Hull Numbers

A dry dock stamps every hull with a build number: whole-number blocks in a fixed order, each block separated by a single period, so block one matters most and later blocks only break ties.
A hull whose number is strictly later in that ordering is the newer build.

Given two hull numbers `a` and `b`, return true if `a` is strictly newer than `b`, and false otherwise (including when the two are the same build).

Where one number has fewer blocks than the other, the missing blocks count as zero.

### Constraints

* `a` and `b` are each between 1 and 20 characters long
* every block is a non-negative whole number written without leading zeros, at most 9 digits
* blocks are separated by single periods
"""
import unittest
import itertools

def isNewerHull(a, b):
    # return True if a is strictly newer than b, False otherwise
    a, b = next(
        (
            (a, b)
            for a, b in itertools.zip_longest(*[i.split(".") for i in [a, b]], fillvalue=0)
            if a != b
        ),
        ("0", "0"),
    )
    return int(a) > int(b)


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(isNewerHull("1.2", "1.3"), False)
        self.assertEqual(isNewerHull("1.2.1", "1.2"), True)
        self.assertEqual(isNewerHull("1.10", "1.9"), True)
        self.assertEqual(isNewerHull("1.0", "1"), False)
        self.assertEqual(isNewerHull("10.0", "9.9"), True)
        self.assertEqual(isNewerHull("0", "0.0"), False)
        self.assertEqual(isNewerHull("1.2.3.4.5.6.7.8.9.10", "1.2.3.4.5.6.7.8.9.11"), False)

if __name__ == "__main__":
    unittest.main()
