"""Ferry Routes After the Storm

After the storm, the harbor master has a list of channels a pilot may take between islands, and each channel costs a fee to pass through.
Roads are given as three equal-length arrays: for each index i, a channel runs between island `fromCity[i]` and island `toCity[i]` and charges `toll[i]`, and any channel can be sailed in either direction.
Starting from island 0, a pilot may take as many channels as needed, paying each one's fee.
Return true if some way of reaching island `target` costs no more than `budget` in total, and false otherwise.

### Constraints

* `fromCity`, `toCity` and `toll` each have between 0 and 6 entries
* every `fromCity[i]` and `toCity[i]` is an integer from 0 to 1000000 inclusive
* every `toll[i]` is an integer from 1 to 1000000000 inclusive
* `target` is an integer from 0 to 1000000 inclusive
* `budget` is an integer from 0 to 1000000000000000 inclusive
"""
import unittest

import collections
import heapq

def canReachWithin(fromCity, toCity, toll, target, budget):
    graph = collections.defaultdict(lambda: collections.defaultdict(lambda: 1e20))
    for fromPos, toPos, toll in zip(fromCity, toCity, toll):
        graph[fromPos][toPos] = min(toll, graph[fromPos][toPos])
        graph[toPos][fromPos] = min(toll, graph[toPos][fromPos])

    best = {}
    todo = [(0, 0)]
    while todo:
        cost, fromPos = heapq.heappop(todo)
        if fromPos == target:
            return cost <= budget
        for toPos, dt in graph[fromPos].items():
            if toPos not in best or best[toPos] > cost + dt:
                best[toPos] = cost + dt
                heapq.heappush(todo, (cost + dt, toPos))
    return False


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(canReachWithin([0, 1, 0], [1, 2, 2], [2, 2, 10], 2, 10), True)
        self.assertEqual(canReachWithin([0, 0], [1, 1], [5, 3], 1, 4), True)
        self.assertEqual(canReachWithin([0, 1], [1, 2], [4, 4], 2, 8), True)
        self.assertEqual(canReachWithin([0, 0], [1, 2], [3, 4], 2, 7), True)
        self.assertEqual(canReachWithin([0, 1, 2], [1, 2, 3], [1, 2, 3], 3, 6), True)
        self.assertEqual(canReachWithin([], [], [], 0, 0), True)
        self.assertEqual(canReachWithin([0], [1], [10], 1, 5), False)
        self.assertEqual(canReachWithin([0, 1, 0], [1, 2, 2], [2, 2, 10], 2, 5), True)
        self.assertEqual(canReachWithin([1, 2], [0, 1], [1, 2], 2, 3), True)
        self.assertEqual(canReachWithin([0], [1], [5], 2, 100), False)
        self.assertEqual(canReachWithin([0, 0, 1, 2, 1, 3], [1, 2, 2, 3, 3, 4], [4, 4, 1, 1, 9, 2], 4, 8), True)

if __name__ == "__main__":
    unittest.main()
