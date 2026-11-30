"""Counting the Ways Through the Warehouse Floor

A courier depot's floor plan is laid out as a grid of bays, and a runner may only move from one bay to the bay on its right or the bay directly below it, never left or up.
The floor is given as a flat list `cells`, read row by row with `width` columns, so `cells[i]` is 1 for a bay that is open and 0 for one that is blocked.
A route starts at the very first bay and ends at the very last bay.
Return how many routes exist that step only on open bays, modulo 1,000,000,007.

### Constraints

* 1 <= n <= 324, where `n` is the number of bays in `cells`
* every value in `cells` is 0 or 1
* 1 <= width <= 18
* the length of `cells` is a multiple of `width`
"""
import unittest

import collections
import itertools

def countRoutes(cells, width):
    # TODO: return the number of right/down paths modulo 1000000007
    bays = {(x, y) for y, row in enumerate(itertools.batched(cells, n=width)) for x, val in enumerate(row) if val}
    start = (0, 0)
    end = (width - 1, len(cells) // width - 1)
    routes = {start: int(start in bays)}
    todo = {start}
    while todo:
        if end in routes:
            return routes[end] % 1_000_000_007
        next_round = set()
        next_routes = collections.defaultdict(int)
        for x, y in todo:
            for dx, dy in [(1, 0), (0, 1)]:
                next_cell = (x + dx, y + dy)
                if next_cell not in bays:
                    continue
                next_routes[next_cell] += routes[x, y]
                next_round.add(next_cell)
        todo = next_round
        routes = next_routes
    return 0


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(countRoutes([1, 1, 1, 1], 2), 2)
        self.assertEqual(countRoutes([1, 1, 1, 1, 0, 1], 3), 1)
        self.assertEqual(countRoutes([1, 0, 1, 1, 0, 1, 1, 1, 1], 3), 1)
        self.assertEqual(countRoutes([1], 1), 1)
        self.assertEqual(countRoutes([0], 1), 0)
        self.assertEqual(countRoutes([0, 1, 1, 1], 2), 0)
        self.assertEqual(countRoutes([1, 1, 1, 0], 2), 0)
        self.assertEqual(countRoutes([1, 0, 1, 1, 1, 1], 3), 1)
        self.assertEqual(countRoutes([1, 1, 1], 1), 1)
        self.assertEqual(countRoutes([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 18), 333606206)

if __name__ == "__main__":
    unittest.main()
