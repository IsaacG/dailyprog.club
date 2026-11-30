"""The Archivist's Shelf Run

A rare-books archivist is reshelving a row of volumes, some of which are flagged for the reading room.
A single swap can exchange any two volumes in the row, wherever they sit.

Given the row `s`, where each character is `1` for a flagged volume and `0` for an ordinary one, return the fewest swaps needed so that every flagged volume ends up together in one unbroken block, with none left stranded elsewhere in the row.
The block may sit anywhere in the row.
If nothing is flagged, return 0.

### Constraints

* 0 <= the number of characters in `s` <= 40
* every character of `s` is `0` or `1`
"""
import unittest

def flaggedRunSwaps(s):
    # TODO: return the minimum number of swaps
    if not s: return 0
    n = s.count("1")
    return n - max(s[i:i+n].count("1") for i in range(len(s) - n + 1))


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(flaggedRunSwaps("11101"), 1)
        self.assertEqual(flaggedRunSwaps("0011100"), 0)
        self.assertEqual(flaggedRunSwaps("00100"), 0)
        self.assertEqual(flaggedRunSwaps(""), 0)
        self.assertEqual(flaggedRunSwaps("0000"), 0)
        self.assertEqual(flaggedRunSwaps("1111"), 0)
        self.assertEqual(flaggedRunSwaps("1001"), 1)
        self.assertEqual(flaggedRunSwaps("10001"), 1)
        self.assertEqual(flaggedRunSwaps("00111"), 0)
        self.assertEqual(flaggedRunSwaps("1011010"), 1)
        self.assertEqual(flaggedRunSwaps("010000011"), 1)
        self.assertEqual(flaggedRunSwaps("0000000000111111111100000000001111111111"), 10)

if __name__ == "__main__":
    unittest.main()
