"""The Reading Room's Shared Table

A library keeps one standing table reservation that every incoming reader must agree to share.
Each request asks for a closed stretch of shelving, from a start shelf to an end shelf, and `starts[i]` and `ends[i]` are the shelves bounding request i, where the start shelf comes before the end shelf.

The librarian handles the requests in the order listed, beginning with request 0.
The standing table begins undefined.

For each request:

* If no table stands yet, or the request's stretch covers the whole of the standing table, it is admitted and the table is unchanged.
The verdict is `keep` (for the first request, the table becomes that request's stretch).
* Otherwise, if the request's stretch and the table overlap along a stretch of positive length, it is admitted and the table shrinks to the part they share.
The verdict is `merge`.
* Otherwise (they touch at most at a single shelf, or not at all), it is set aside and the table is unchanged.
The verdict is `drop`.

Return an object with three fields: `answer`, the length of the final table (its end shelf minus its start shelf); `order`, the index of the request handled at each step in turn; and `status`, the verdict at each step, parallel to `order`.

### Constraints

* `starts` and `ends` have the same length, between 1 and 8
* each start shelf and end shelf is an integer from 0 to 100
"""
import unittest

def commonWindow(starts, ends):
    # TODO: visit the requests in the world's order, recording each verdict; set answer
    status = ["keep"]
    (start, end), *rest = zip(starts, ends)
    for a, b in rest:
        if a >= end or b <= start:
            status.append("drop")
        elif a <= start and b >= end:
            status.append("keep")
        else:
            status.append("merge")
            start = max(start, a)
            end = min(end, b)

    return {"answer": end - start, "order": list(range(len(starts))), "status": status}

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(commonWindow([0, 20, 30, 95], [50, 60, 45, 100]), {"answer": 15, "order": [0, 1, 2, 3], "status": ["keep", "merge", "merge", "drop"]})
        self.assertEqual(commonWindow([7], [12]), {"answer": 5, "order": [0], "status": ["keep"]})
        self.assertEqual(commonWindow([0, 10], [10, 20]), {"answer": 10, "order": [0, 1], "status": ["keep", "drop"]})
        self.assertEqual(commonWindow([20, 10], [30, 50]), {"answer": 10, "order": [0, 1], "status": ["keep", "keep"]})
        self.assertEqual(commonWindow([5, 5], [15, 15]), {"answer": 10, "order": [0, 1], "status": ["keep", "keep"]})
        self.assertEqual(commonWindow([0, 20, 40], [5, 25, 45]), {"answer": 5, "order": [0, 1, 2], "status": ["keep", "drop", "drop"]})
        self.assertEqual(commonWindow([0, 60, 40, 45, 70], [50, 70, 80, 60, 75]), {"answer": 5, "order": [0, 1, 2, 3, 4], "status": ["keep", "drop", "merge", "merge", "drop"]})
        self.assertEqual(commonWindow([0, 40, 20, 60, 10, 55, 30, 90], [80, 90, 70, 75, 65, 70, 35, 95]), {"answer": 5, "order": [0, 1, 2, 3, 4, 5, 6, 7], "status": ["keep", "merge", "merge", "merge", "merge", "keep", "drop", "drop"]})

if __name__ == "__main__":
    unittest.main()
