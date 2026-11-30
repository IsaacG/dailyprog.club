"""The Best Vantage Point

A wildlife photographer is scouting a marsh for a new hide.
The marsh is an `n` by `n` grid of cells, given flat in `board`: `board[r * n + c]` is 1 if the cell at row r, column c is a reed bed and 0 if it is open water.
Rows are counted from the top and columns from the left, both starting at 0.
Reed beds joined along shared edges form one stand, and this carries along chains, so two reed beds linked through other edge-sharing reed beds are in the same stand.
From an open-water cell, its reach is the number of distinct reed stands that touch it, counting only the cells directly above, below, left and right (a stand touching in two places still counts once, and the edge of the marsh adds nothing).
The photographer wants the open-water cell with the greatest reach.
Return that cell as an object with integer fields `row` and `col`.
If several cells tie, choose the one in the smallest row, and among those the smallest column.

### Constraints

* `n` is an integer from 3 to 6 inclusive.
* `board` has between 9 and 36 entries.
* every entry of `board` is 0 or 1.
* at least one entry of `board` is 0.
"""
import unittest

def add_to_disjoint_sets(sets: list[set[int]], new: set[int]):
    """Add in-place a new set to a list of disjoint sets.."""
    for a in list(sets):
        if a & new:
            sets.remove(a)
            a |= new
            return add_to_disjoint_sets(sets, a)
    sets.append(new)


def bestCrossroads(n, board):
    reed_groups = []
    reeds = set()
    for row in range(n):
        for col, val in enumerate(board[row * n:(row + 1) * n]):
            if val:
                reeds.add((col, row))
                add_to_disjoint_sets(reed_groups, {(col, row)})
                if (col - 1, row) in reeds:
                    add_to_disjoint_sets(reed_groups, {(col, row), (col - 1, row)})
                if (col, row - 1) in reeds:
                    add_to_disjoint_sets(reed_groups, {(col, row), (col, row - 1)})

    best_count = 0
    best_pos = None
    for row in range(n):
        for col, val in enumerate(board[row * n:(row + 1) * n]):
            if val:
                continue
            adjacent_reeds = {(col + dc, row + dr) for dc, dr in [(-1, 0), (1, 0), (0, -1), (0, 1)] if (col + dc, row + dr) in reeds}
            count = sum(not group.isdisjoint(adjacent_reeds) for group in reed_groups)
            if count > best_count:
                best_count = count
                best_pos = (col, row)

    col, row = best_pos or (0, 0)
    return {"row": row, "col": col}

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(bestCrossroads(4, [0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0]), {"row": 1, "col": 1})
        self.assertEqual(bestCrossroads(3, [1, 0, 0, 1, 1, 0, 0, 0, 1]), {"row": 1, "col": 2})
        self.assertEqual(bestCrossroads(3, [1, 1, 1, 1, 0, 1, 1, 1, 1]), {"row": 1, "col": 1})
        self.assertEqual(bestCrossroads(3, [0, 1, 0, 1, 0, 0, 0, 0, 1]), {"row": 0, "col": 0})
        self.assertEqual(bestCrossroads(3, [1, 0, 0, 0, 1, 0, 1, 0, 1]), {"row": 1, "col": 0})
        self.assertEqual(bestCrossroads(3, [1, 1, 0, 0, 0, 1, 1, 0, 0]), {"row": 0, "col": 2})
        self.assertEqual(bestCrossroads(3, [0, 1, 0, 0, 0, 0, 0, 0, 0]), {"row": 0, "col": 0})
        self.assertEqual(bestCrossroads(3, [0, 0, 0, 0, 0, 0, 0, 0, 0]), {"row": 0, "col": 0})
        self.assertEqual(bestCrossroads(5, [0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1]), {"row": 1, "col": 2})
        self.assertEqual(bestCrossroads(6, [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1]), {"row": 2, "col": 2})

if __name__ == "__main__":
    unittest.main()
