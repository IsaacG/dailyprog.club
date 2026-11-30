"""Making Change at the Night Stall

At a night market the lamp stall will not break a note, so every purchase has to be paid with exact coins from the customer's pocket.
Given the denominations the stall accepts in `coins` and the prices the customers owe in `targets`, return an array holding, for each price in turn, the smallest number of coins that add up exactly to it, or `-1` when no combination of the accepted denominations can make that price.
A price of 0 is settled with no coins at all, and the answers come back in the same order as the prices.

### Constraints

* `coins` holds between 1 and 6 denominations
* each denomination is an integer from 1 to 50 inclusive
* `targets` holds between 1 and 12 prices
* each price is an integer from 0 to 2000 inclusive
"""
import unittest


def fewestCoins(coins, targets):
    """Return the fewest coins for each target, or -1 if impossible"""
    highest = max(targets)
    count = {0: 0}
    todo = {0}
    steps = 0
    while todo:
        steps += 1
        new = {i + j for i in coins for j in todo}
        new = {i for i in new if i not in count and i <= highest}
        count |= {i: steps for i in new}
        todo = new
    return [count.get(i, -1) for i in targets]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(fewestCoins([1, 2, 5], [11]), [3])
        self.assertEqual(fewestCoins([1, 3, 4], [6]), [2])
        self.assertEqual(fewestCoins([2, 4], [3]), [-1])
        self.assertEqual(fewestCoins([5, 7], [0]), [0])
        self.assertEqual(fewestCoins([2], [8]), [4])
        self.assertEqual(fewestCoins([1, 2, 5], [11, 3, 1]), [3, 2, 1])
        self.assertEqual(fewestCoins([1, 3, 4], [6, 6]), [2, 2])
        self.assertEqual(fewestCoins([1, 2, 5, 10, 20, 50], [37, 99]), [4, 6])
        self.assertEqual(fewestCoins([1, 7, 10], [2000]), [200])
        self.assertEqual(fewestCoins([1, 3, 4], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), [0, 1, 2, 1, 1, 2, 2, 2, 2, 3, 3, 3])

if __name__ == "__main__":
    unittest.main()
