"""Counting the Ledger's Posting Sets

A bookkeeper is reconciling a column of single-digit postings and wants to know how many different selections of them land on a given total.

Given the string `digits`, where `digits[i]` is the value of the posting at position i, and an integer `target`, count the subsets of positions whose digits add up to exactly `target`.
Each position may be chosen at most once, and the order of chosen positions does not matter.
A position holding 0 may be chosen or skipped like any other, and choosing it leaves the sum unchanged but counts as a different selection.
The empty selection is allowed and totals 0.
Return the number of such subsets.

### Constraints

* the length of `digits` is from 0 to 30 inclusive
* `target` is from 0 to 45 inclusive
* every character of `digits` is a decimal digit
"""
import unittest
import functools

def countPostingSets_(digits, target):
    # TODO: count subsets of positions whose digits sum to target
    digits = [int(i) for i in digits]
    n = len(digits)
    
    @functools.cache
    def count(idx, target):
        if idx == n:
            return target == 0
        return count(idx + 1, target) + count(idx + 1, target - digits[idx])

    return count(0, target)

import collections


def countPostingSets(digits, target):
    # TODO: count subsets of positions whose digits sum to target
    ways = collections.defaultdict(int)
    ways[0] = 1
    for i in digits:
        for way, count in list(ways.items()):
            ways[way + int(i)] += count
    return ways[target]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(countPostingSets("1", 1), 1)
        self.assertEqual(countPostingSets("01", 1), 2)
        self.assertEqual(countPostingSets("123", 1), 1)
        self.assertEqual(countPostingSets("123", 3), 2)
        self.assertEqual(countPostingSets("112", 3), 2)
        self.assertEqual(countPostingSets("2", 4), 0)
        self.assertEqual(countPostingSets("12", 3), 1)
        self.assertEqual(countPostingSets("12", 2), 1)
        self.assertEqual(countPostingSets("00", 0), 4)
        self.assertEqual(countPostingSets("101", 1), 4)
        self.assertEqual(countPostingSets("", 0), 1)
        self.assertEqual(countPostingSets("123", 0), 1)
        self.assertEqual(countPostingSets("123", 6), 1)
        self.assertEqual(countPostingSets("111111111111111111111111111111", 15), 155117520)

if __name__ == "__main__":
    unittest.main()
