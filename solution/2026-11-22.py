"""Carousel Horses Coming Home

A fairground carousel has one painted horse on each of its numbered places, and the ride always turns the same way: whatever stands at place `i` is at place `p[i]` when the music comes round again.

Given `p`, return the fewest turns after which every horse is back on the place it started from.

`p` is a rearrangement of the places `0` through `n-1`, where `n` is the number of places, and `p[i]` is the place the horse at place `i` moves to on each turn.

### Constraints

* 1 <= `n` <= 20, where `n` is the number of places
* every entry of `p` is an integer from 0 to 19 inclusive
"""
import unittest

def countRounds(p):
    # TODO: return the smallest positive number of rounds until every item returns
    pos = list(range(len(p)))
    start, steps = pos.copy(), 0
    while not steps or pos != start:
        steps += 1
        pos = [p[i] for i in pos]
    return steps

            



class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(countRounds([0]), 1)
        self.assertEqual(countRounds([1, 2, 0]), 3)
        self.assertEqual(countRounds([0, 1, 2, 3]), 1)
        self.assertEqual(countRounds([1, 0, 3, 4, 2]), 6)
        self.assertEqual(countRounds([1, 2, 0, 4, 5, 6, 3, 8, 9, 10, 11, 7, 13, 14, 15, 16, 17, 18, 12, 19]), 420)

if __name__ == "__main__":
    unittest.main()
