r"""The Deepest Hold

A salvage crew has mapped a sunken ship's deck as a grid, and wants to know which spot lies deepest inside the wreck, farthest from any hatch they could swim out through.

`board` holds `n*n` values read row by row, top row first: `board[r*n + c]` describes the cell in row `r`, column `c`, counting rows from the top and columns from the left, both 0-based.
A value of 0 is open water inside the hull, 1 is a sealed bulkhead that cannot be entered, and 2 is a hatch.
At least one hatch and at least one open cell exist, and every open cell connects to some hatch through open cells.

A cell's depth is the fewest up, down, left or right steps from it to a hatch, where every cell along the way except the hatch itself is open.
Return the open cell with the greatest depth as an object with integer fields `row` and `col`.
If several open cells share that greatest depth, return the one in the smallest row; among those, the one in the largest column.

### Constraints

* 3 <= n <= 6
* `board` has at least 9 and at most 36 entries, exactly n\*n of them
* every entry of `board` is an integer from 0 to 2 inclusive
"""
import unittest

def farthestCell(n, board):
    """Work out which cell the story asks for, then set row and col to it."""
    todo = []
    opened = set()
    row, col = 0, 0
    for row in range(n):
        for col, val in enumerate(board[n * row:n * (row + 1)]):
            if val == 0:
                opened.add((col, row))
            elif val == 2:
                todo.append((col, row, 0))

    deepest = 0
    candidates = set()
    seen = set()
    while todo:
        col, row, dist = todo.pop(0)
        if dist > deepest:
            deepest = dist
            candidates = set()
        if dist == deepest:
            candidates.add((col, row))
        for dc, dr in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            p = (col + dc, row + dr)
            if p in seen or p not in opened:
                continue
            todo.append((*p, dist + 1))
            seen.add(p)
    solution = min(candidates, key=lambda x: (-x[0], x[1]))
    return {"row": solution[1], "col": solution[0]}


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(farthestCell(4, [2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]), {"row": 0, "col": 3})
        self.assertEqual(farthestCell(4, [2, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]), {"row": 3, "col": 0})
        self.assertEqual(farthestCell(5, [2, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]), {"row": 0, "col": 4})
        self.assertEqual(farthestCell(4, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0]), {"row": 0, "col": 3})
        self.assertEqual(farthestCell(3, [2, 0, 0, 0, 0, 1, 0, 0, 0]), {"row": 2, "col": 2})
        self.assertEqual(farthestCell(6, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0]), {"row": 0, "col": 5})

if __name__ == "__main__":
    unittest.main()
