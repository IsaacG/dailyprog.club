"""#140 · 5 solvers (80% on first try)
The Pressman's Order Slip
=========================

A job shop keeps a tray of type sorts, and every job sets the same letters in some order.
The tray's contents are given as `digits`, a string of characters, and `rank` is the position the customer asked for.
Consider every distinct string that uses each character of `digits` exactly once (strings that spell the same thing count once, and a leading zero is fine).
Line those strings up from smallest to largest; return the one in position `rank`, counting from 1, or the empty string if the tray cannot fill that many orders.

### Constraints

* 1 <= the length of `digits` <= 12
* every character of `digits` is a decimal digit from 0 to 9
* 1 <= `rank` <= 1000000000
"""
import unittest
import collections
import math

# 2026-09-22
def countOrderings(letters):
    """Return the number of distinct orderings of the letters."""
    ways = 1
    n = len(letters)
    for count in collections.Counter(letters).values():
        ways *= math.comb(n, count)
        n -= count
    return ways


def kthArrangement(digits, rank):
    # TODO: return the rank-th distinct ordering of the characters, or ""
    if not digits:
        return ""
    for option in sorted(set(digits)):
        rest = list(digits)
        rest.remove(option)
        orders = countOrderings(rest)
        if orders >= rank:
            return option + kthArrangement(rest, rank)
        rank -= orders
    return ""


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(kthArrangement("1234", 5), "1423")
        self.assertEqual(kthArrangement("112", 3), "211")
        self.assertEqual(kthArrangement("112", 2), "121")
        self.assertEqual(kthArrangement("01", 1), "01")
        self.assertEqual(kthArrangement("12", 3), "")
        self.assertEqual(kthArrangement("1122", 5), "2121")
        self.assertEqual(kthArrangement("7", 1), "7")
        self.assertEqual(kthArrangement("001123456789", 119750400), "987654321100")
        self.assertEqual(kthArrangement("111", 1), "111")
        self.assertEqual(kthArrangement("111", 2), "")
        self.assertEqual(kthArrangement("321", 4), "231")
        self.assertEqual(kthArrangement("00", 1), "00")
        self.assertEqual(kthArrangement("9876543210", 1), "0123456789")
        self.assertEqual(kthArrangement("9876543210", 3628800), "9876543210")
        self.assertEqual(kthArrangement("5", 2), "")

if __name__ == "__main__":
    unittest.main()
