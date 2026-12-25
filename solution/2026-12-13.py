"""Tracing the Constellation

A stargazer sketches constellations by joining stars that sit side by side in the sky chart, where the chart is a rectangle of sky read row by row and each entry is a star's spectral letter.

Given `cells`, a string of lowercase letters filling the rectangle row by row, `width`, the number of entries in each row, and `word`, a sequence of spectral letters, return true if the letters can be joined in order: one cell per letter, each holding the matching letter, every consecutive pair sharing an edge (up, down, left, right, never diagonal), and no cell used twice.
Return false otherwise.

### Constraints

* 1 <= length of `cells` <= 25
* 1 <= `width` <= 5
* the length of `cells` is divisible by `width`
* 1 <= length of `word` <= 9
* `cells` and `word` contain only lowercase letters
"""
import unittest

OFFSET = [(1,0), (-1,0), (0,-1), (0,1)]

def canTrace(cells, width, word):
    # TODO: return True if the word can be traced, False otherwise
    n = len(word)
    cells = {
        (x, y): cells[x + y * width] for x in range(width) for y in range(len(cells) // width)
    }
    def solve(idx, used, pos):
        if idx == n:
            return True
        for dx, dy in OFFSET:
            npos = pos[0] + dx, pos[1] + dy
            if npos not in used and cells.get(npos) == word[idx] and solve(idx + 1, used | {npos}, npos):
                return True
        return False

    return any(solve(1, {pos}, pos) for pos, char in cells.items() if char == word[0])


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(canTrace("abcdefghi", 3, "abed"), True)
        self.assertEqual(canTrace("xbxbabcxx", 3, "abc"), True)
        self.assertEqual(canTrace("aba", 3, "abab"), False)
        self.assertEqual(canTrace("abcd", 2, "ad"), False)
        self.assertEqual(canTrace("abcd", 2, "cd"), True)
        self.assertEqual(canTrace("abcd", 2, "ac"), True)
        self.assertEqual(canTrace("a", 1, "a"), True)
        self.assertEqual(canTrace("ab", 1, "ab"), True)
        self.assertEqual(canTrace("abcd", 2, "z"), False)
        self.assertEqual(canTrace("aaaa", 2, "aaa"), True)
        self.assertEqual(canTrace("abcdefghijklmnopqrstuvwxy", 5, "abcdejihg"), True)

if __name__ == "__main__":
    unittest.main()
