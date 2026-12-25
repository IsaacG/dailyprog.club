"""Reading the Orchard Rows

A nursery plants its saplings in numbered beds, and the planting chart records which lettered variety sits where: position 0 holds the first sapling, and the sapling at position i has its two children at positions 2i+1 and 2i+2.
A value of -1 means that bed was left empty, and nothing below an empty bed is planted either.
Every other value is a variety number from 1 to 26, where 1 is A and 26 is Z.

Given the chart `nodes`, return the letters of the varieties growing in the deepest planted row, read from left to right.
If nothing is planted at all, return the empty string.

### Constraints

* `nodes` holds between 0 and 20 entries
* every entry in `nodes` is an integer from -1 to 26 inclusive
"""
import unittest

import string

def deepestLetters(nodes):
    # TODO: return the letters at the deepest level
    n = len(nodes)

    def readNodes(depth, i):
        l, r = 2 * i + 1, 2 * i + 2
        has_l, has_r = (l < n and nodes[l] != -1), (r < n and nodes[r] != -1)
        if not has_l and not has_r:
            return depth, string.ascii_uppercase[nodes[i] - 1]
        if has_l:
            ld, ls = readNodes(depth + 1, l)
        else:
            return readNodes(depth + 1, r)
        if has_r:
            rd, rs = readNodes(depth + 1, r)
        else:
            return ld, ls

        if ld > rd:
            return ld, ls
        if ld < rd:
            return rd, rs
        return ld, ls + rs


    if not nodes or nodes[0] == -1:
        return ""
    return readNodes(0, 0)[1]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(deepestLetters([5, 3, 8, 1, 4, 7, 9]), "ADGI")
        self.assertEqual(deepestLetters([5, -1, 8, 1, 4, 7, 9]), "GI")
        self.assertEqual(deepestLetters([5, 3, 8, 1, 4, -1, -1, -1, -1]), "AD")
        self.assertEqual(deepestLetters([-1, 2, 3]), "")
        self.assertEqual(deepestLetters([7]), "G")
        self.assertEqual(deepestLetters([]), "")
        self.assertEqual(deepestLetters([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]), "PQRST")

if __name__ == "__main__":
    unittest.main()
