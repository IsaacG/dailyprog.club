"""Ledger of the Old Mint

An archivist at the old mint keeps a drawer of tally slips, each one a run of the mint's stamped symbols.
A slip's worth is read left to right: a symbol that sits just before a heavier one is struck off the running total, and every other symbol adds its full weight.
The weights are I=1, V=5, X=10, L=50, C=100, D=500, M=1000.

Given `numerals`, an array of non-empty tally slips, return the slip worth the most.

### Constraints

* `numerals` holds between 1 and 5 slips
* every slip is a non-empty run of the symbols I, V, X, L, C, D, and M
"""
import unittest

SYMBOLS = dict(zip("IVXLCDM", [1, 5, 10, 50, 100, 500, 1000]))

def weightiestSlip(numerals):
    # TODO: return the numeral with the greatest value
    def value(s):
        stack = []
        for i in s:
            v = SYMBOLS[i]
            while stack and stack[-1] < SYMBOLS[i]:
                v -= stack.pop()
            stack.append(v)
        return sum(stack)

    return max(numerals, key=value)


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(weightiestSlip(["X", "V", "III"]), "X")
        self.assertEqual(weightiestSlip(["IX"]), "IX")
        self.assertEqual(weightiestSlip(["IV", "VI"]), "VI")
        self.assertEqual(weightiestSlip(["VX", "X"]), "X")
        self.assertEqual(weightiestSlip(["IX", "X", "III"]), "X")
        self.assertEqual(weightiestSlip(["X", "V"]), "X")
        self.assertEqual(weightiestSlip(["MCMXCIV", "MMXXIV", "XL", "L", "I"]), "MMXXIV")

if __name__ == "__main__":
    unittest.main()
