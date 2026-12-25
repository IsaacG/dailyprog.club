"""Night Watering Rota

A garden bed is marked off in whole-numbered plots, and the watering rota lists its shifts in the order they are run.
Each shift covers every plot from `starts[i]` through `ends[i]`, both ends included, and a later shift waters over any earlier one it meets, so a plot ends up watered by the latest shift that reaches it.
A shift is worth keeping if it is still the one watering at least one plot when the rota is done.
Given `starts` and `ends`, return an object with a single field `keep` holding the numbers of the kept shifts in ascending order, the order they were given.

### Constraints

* `starts` and `ends` each have the same length n, with 1 <= n <= 8
* every start and every end is an integer from 0 to 100 inclusive
"""
import unittest

def nightWateringRota(starts, ends):
    keep = []
    intervals = [(start, end, idx) for idx, (start, end) in enumerate(zip(starts, ends))]
    no_overlap = []
    for s, e, i in intervals:
        merged = []
        for ps, pe, pi in no_overlap:
            # No overlap. Nothing to do.
            if s > pe or e < ps:
                merged.append((ps, pe, pi))
                continue
            # Pre-overlap section
            if s < ps:
                merged.append((s, ps - 1, i))
            elif ps < s:
                merged.append((ps, s - 1, pi))
            # Overlap
            merged.append((max(s, ps), min(e, pe), max(i, pi)))
            # Post-overlap
            if pe < e:
                s = pe + 1
            else:
                if e < pe:
                    merged.append((e + 1, pe, pi))
                s = e = -1
        if s >= 0:
            merged.append((s, e, i))
        no_overlap = sorted(merged)

    return {"keep": sorted({i[2] for i in no_overlap})}

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(nightWateringRota([2, 0, 3, 1], [5, 8, 4, 2]), {"keep": [1, 2, 3]})
        self.assertEqual(nightWateringRota([0, 0, 5], [10, 6, 10]), {"keep": [1, 2]})
        self.assertEqual(nightWateringRota([0, 0, 5], [10, 4, 10]), {"keep": [1, 2]})
        self.assertEqual(nightWateringRota([2, 0, 3], [4, 2, 4]), {"keep": [1, 2]})
        self.assertEqual(nightWateringRota([0, 2], [5, 3]), {"keep": [0, 1]})
        self.assertEqual(nightWateringRota([0, 0], [5, 2]), {"keep": [0, 1]})
        self.assertEqual(nightWateringRota([0, 0, 8], [10, 2, 10]), {"keep": [0, 1, 2]})
        self.assertEqual(nightWateringRota([5, 0, 2], [8, 3, 6]), {"keep": [0, 1, 2]})
        self.assertEqual(nightWateringRota([3], [3]), {"keep": [0]})
        self.assertEqual(nightWateringRota([0, 0, 0], [4, 4, 4]), {"keep": [2]})
        self.assertEqual(nightWateringRota([0, 5], [2, 7]), {"keep": [0, 1]})
        self.assertEqual(nightWateringRota([0, 3], [10, 4]), {"keep": [0, 1]})
        self.assertEqual(nightWateringRota([0, 3, 6], [2, 5, 8]), {"keep": [0, 1, 2]})
        self.assertEqual(nightWateringRota([0, 5, 10, 15, 0, 4, 8, 20], [30, 9, 14, 19, 3, 9, 12, 25]), {"keep": [0, 2, 3, 4, 5, 6, 7]})

if __name__ == "__main__":
    unittest.main()
