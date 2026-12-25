"""The Catwalk Billing

A stage manager keeps a board of every performer who has walked on tonight, written in the order they appeared.
The director wants one unbroken run of the board that accounts for each name on the short list, as many times as the short list names it, so the run can be printed as the night's billing.

Given `items` (the board, in order) and `required` (the short list, non-empty), return the shortest contiguous stretch of `items` that contains every name in `required` at least as many times as `required` names it.
If two stretches are equally short, return the one that starts earliest.
Return an empty array if no stretch covers the short list.

### Constraints

* 0 <= number of entries on the board <= 60
* 1 <= number of names on the short list <= 12
"""
import unittest
import collections

def shortestCoveringRun(items, required):
    # return the shortest contiguous stretch covering every required string
    n = len(items)
    required = collections.Counter(required)
    best, start, end = None, 0, 0
    contains = collections.defaultdict(int)
    i, j = 0, 0
    while i < n:
        while any(contains[char] < count for char, count in required.items()) and j < n:
            contains[items[j]] += 1
            j += 1
        if all(contains[char] >= count for char, count in required.items()):
            if best is None or j - i < best:
                best = j - i
                start, end = i, j
        contains[items[i]] -= 1
        i += 1
    return items[start:end]






class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(shortestCoveringRun(["red", "blue", "green", "blue", "red"], ["red", "blue"]), ["red", "blue"])
        self.assertEqual(shortestCoveringRun(["a", "b"], ["c"]), [])
        self.assertEqual(shortestCoveringRun(["x"], ["x"]), ["x"])
        self.assertEqual(shortestCoveringRun([], ["a"]), [])
        self.assertEqual(shortestCoveringRun(["b", "a"], ["a", "b"]), ["b", "a"])
        self.assertEqual(shortestCoveringRun(["a", "x", "b"], ["a", "b"]), ["a", "x", "b"])
        self.assertEqual(shortestCoveringRun(["x", "a", "x", "a"], ["a", "a"]), ["a", "x", "a"])
        self.assertEqual(shortestCoveringRun(["a", "x", "y", "b", "c", "a", "b"], ["a", "b"]), ["a", "b"])
        self.assertEqual(shortestCoveringRun(["a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a"], ["a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a"]), ["a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a", "a"])

if __name__ == "__main__":
    unittest.main()
