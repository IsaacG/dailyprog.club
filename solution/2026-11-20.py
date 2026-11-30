"""Between the Sets at the Amphitheatre

A stage crew has a list of acts booked into the amphitheatre, each act holding the stage from the minute it starts to the minute it stops.
Two acts that overlap or meet at the same minute count as one continuous block of stage time, and the acts may be written down in any order.

Given `starts` and `ends`, where `starts[i]` is the minute act i begins and `ends[i]` is the minute it stops (the stage is free again at that minute), return the lengths of the free stretches that fall between one block of booked stage time and the next, in the order they occur.
If the bookings leave no free stretch between blocks, return an empty array.

### Constraints

* 0 <= n <= 100, where `n` is the number of acts in each list
* every start minute is an integer from 0 to 1000000 inclusive
* every stop minute is an integer from 0 to 1000000 inclusive
* for each act, its start minute is less than its stop minute
"""
import unittest

def gapLengths(starts, ends):
    # return the lengths of the unoccupied stretches, in order
    if not starts:
        return []
    out, last = [], min(ends)
    for a, b in sorted(zip(starts, ends)):
        if a > last:
            out.append(a - last)
        last = max(last, b)
    return out


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(gapLengths([1, 4, 10], [3, 8, 12]), [1, 2])
        self.assertEqual(gapLengths([0, 1, 3], [10, 2, 5]), [])
        self.assertEqual(gapLengths([0, 2, 6], [2, 5, 8]), [1])
        self.assertEqual(gapLengths([5, 0], [7, 2]), [3])
        self.assertEqual(gapLengths([0, 5, 11], [1, 10, 12]), [4, 1])
        self.assertEqual(gapLengths([], []), [])
        self.assertEqual(gapLengths([2], [5]), [])
        self.assertEqual(gapLengths([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60, 62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100, 102, 104, 106, 108, 110, 112, 114, 116, 118, 120, 122, 124, 126, 128, 130, 132, 134, 136, 138, 140, 142, 144, 146, 148, 150, 152, 154, 156, 158, 160, 162, 164, 166, 168, 170, 172, 174, 176, 178, 180, 182, 184, 186, 188, 190, 192, 194, 196, 198], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99, 101, 103, 105, 107, 109, 111, 113, 115, 117, 119, 121, 123, 125, 127, 129, 131, 133, 135, 137, 139, 141, 143, 145, 147, 149, 151, 153, 155, 157, 159, 161, 163, 165, 167, 169, 171, 173, 175, 177, 179, 181, 183, 185, 187, 189, 191, 193, 195, 197, 199]), [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])

if __name__ == "__main__":
    unittest.main()
