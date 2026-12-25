"""Rehearsal Block Counts

A touring stage crew marks each platform on a rolling set with one arrow to the platform it rolls to next, and each night they run the set for a fixed number of moves. `nxt` is an array of platform numbers where `nxt[i]` is the platform reached after one move from platform i, `steps` is the number of moves to run, and `starts` is an array of starting platforms.
For each platform in `starts`, in the same order, return how many distinct platforms the set passes through during the run of exactly `steps` moves from that starting platform.
The starting platform counts as visited, and so does the platform reached after each move; a platform passed through more than once is counted once.
When `steps` is 0, only the starting platform is visited.

### Constraints

* `nxt` has between 0 and 50 entries.
* every entry of `nxt` is an integer from 0 up to one less than the number of entries in `nxt`.
* `steps` is an integer from 0 to 1000000000000 inclusive.
* `starts` has between 0 and 4 entries.
* every entry of `starts` is an integer from 0 up to one less than the number of entries in `nxt`.
"""
import unittest

def finalPositions(nxt, steps, starts):
    # TODO: return the number of distinct positions visited from each start
    out = []
    for i in starts:
        seen = {i}
        for _ in range(steps):
            i = nxt[i]
            if i in seen:
                break
            seen.add(i)
        out.append(len(seen))
    return out



class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(finalPositions([1, 2, 3, 2, 5, 4], 4, [0, 4]), [4, 2])
        self.assertEqual(finalPositions([1, 2, 3, 2, 5, 4], 0, [3, 5]), [1, 1])
        self.assertEqual(finalPositions([1, 2, 3, 3], 1, [0]), [2])
        self.assertEqual(finalPositions([1, 2, 3, 3], 3, [0, 1, 2, 3]), [4, 3, 2, 1])
        self.assertEqual(finalPositions([0], 7, [0]), [1])
        self.assertEqual(finalPositions([1, 0], 7, [0, 1]), [2, 2])
        self.assertEqual(finalPositions([0, 0, 0], 5, [2, 1]), [2, 2])
        self.assertEqual(finalPositions([1, 0], 1, [0, 0]), [2, 2])
        self.assertEqual(finalPositions([], 5, []), [])
        self.assertEqual(finalPositions([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 10], 1000000000000, [0, 5, 10, 49]), [50, 45, 40, 40])

if __name__ == "__main__":
    unittest.main()
