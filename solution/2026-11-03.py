"""Reading the Felled Oak's Rings

A dendrochronologist has a young oak's growth recorded as a row of cells: the first cell is the trunk, and every cell further along is a branch tip or an empty gap.
Walking the tree from the trunk outward, always taking a branch's left side fully before its right, the readings come out in a different order than they sit in the row.

Given the string `cells`, where position 0 is the trunk and the cells at positions 2i+1 and 2i+2 are the left and right children of position i, return the readings in that trunk-first, left-before-right order, skipping empty gaps.
A `.` marks a gap, and positions past the end of the string are gaps too.

### Constraints

* 1 <= the length of `cells` <= 10
* every character of `cells` is a lowercase letter or a `.`
* the row is a valid encoding of a single tree
"""
import unittest
import collections.abc

def growthOrder(cells):
    # TODO: return the preorder traversal of the level-order encoding
    n = len(cells)

    def nodes(i: int) -> collections.abc.Iterable[str]:
        yield cells[i]
        for j in [2 * i + 1, 2 * i + 2]:
            if j < n and cells[j] != ".":
                yield from nodes(j)

    return "".join(nodes(0))

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(growthOrder("ab.c..."), "abc")
        self.assertEqual(growthOrder("abc..de"), "abcde")
        self.assertEqual(growthOrder("aba"), "aba")
        self.assertEqual(growthOrder("a"), "a")
        self.assertEqual(growthOrder("a.c..d."), "acd")
        self.assertEqual(growthOrder("abcd..e..."), "abdce")

if __name__ == "__main__":
    unittest.main()
