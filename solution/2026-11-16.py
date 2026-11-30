"""Sequencing the Kiln Run

A small pottery studio has one kiln and a stack of pieces waiting to be fired.
Each piece takes a set number of minutes in the kiln, and the studio's order book values some pieces more than others.
The kiln runs one piece at a time with no gaps, starting at time 0, and the studio is charged for each piece by the piece's value multiplied by the minute it comes out of the kiln.
Return the piece names in the firing order that keeps the total charge as low as possible.
There is exactly one such order.

`names[i]`, `durations[i]` and `weights[i]` describe piece i: its name, its kiln time in minutes, and its value.

### Constraints

* 1 <= number of pieces <= 20, the same for all three lists
* every duration is an integer from 1 to 10000
* every weight is an integer from 1 to 10000
"""
import unittest
import itertools
import functools

def orderJobs(names, durations, weights):
    # return the job names in the order that makes the total weighted finish time smallest
    order = sorted(zip(names, durations, weights), key=lambda x: x[1] / x[2])
    return [name for name, *_ in order]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(orderJobs(["big", "small"], [100, 1], [2, 1]), ["small", "big"])
        self.assertEqual(orderJobs(["a", "b", "c", "d"], [4, 2, 6, 1], [1, 2, 1, 3]), ["d", "b", "a", "c"])
        self.assertEqual(orderJobs(["solo"], [5], [2]), ["solo"])
        self.assertEqual(orderJobs(["brief", "long"], [1, 10], [1, 100]), ["long", "brief"])
        self.assertEqual(orderJobs(["alpha", "beta"], [2, 10], [1, 9]), ["beta", "alpha"])
        self.assertEqual(orderJobs(["x", "y", "z"], [5, 5, 5], [1, 3, 2]), ["y", "z", "x"])
        self.assertEqual(orderJobs(["r", "s", "t"], [3, 1, 2], [1, 1, 1]), ["s", "t", "r"])
        self.assertEqual(orderJobs(["u", "v"], [10000, 5000], [1, 2]), ["v", "u"])
        self.assertEqual(orderJobs(["n0", "n1", "n2", "n3", "n4", "n5", "n6", "n7", "n8", "n9", "n10", "n11", "n12", "n13", "n14", "n15", "n16", "n17", "n18", "n19"], [5, 3, 9, 1, 7, 2, 8, 4, 6, 10, 15, 12, 20, 11, 14, 13, 19, 16, 18, 17], [2, 5, 1, 9, 3, 7, 4, 10, 6, 8, 2, 5, 1, 9, 3, 7, 4, 10, 6, 8]), ["n3", "n5", "n7", "n1", "n8", "n13", "n9", "n17", "n15", "n6", "n19", "n4", "n11", "n0", "n18", "n14", "n16", "n10", "n2", "n12"])

if __name__ == "__main__":
    unittest.main()
