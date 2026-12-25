"""Where the Flood Line Falls

A river gauge station reads the depth of water standing in each of the channel's cross-section columns, given in `heights`, where `heights[i]` is the depth in column i.
The station needs a single published flood line for the day.
A line drawn at an integer height L leaves min(heights[i], L) units of water in column i, and the line qualifies once the water left below it is at least half of all the water standing in the channel.
Of every height that qualifies, the station publishes the lowest one, since that is the earliest level at which the channel is already carrying half its load.
Return an object with a single field `level` holding that height, on the same scale as the depths.

### Constraints

* the number of columns in `heights` is between 1 and 12
* each depth is an integer from 0 to 20
* at least one depth is greater than 0
"""
import unittest

def balanceLevel(heights):
    half = sum(heights) / 2
    level = next(
        i for i in range(max(heights) + 1)
        if sum(min(i, h) for h in heights) >= half
    )
    return {"level": level}

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(balanceLevel([3, 1, 4, 1, 5]), {"level": 2})
        self.assertEqual(balanceLevel([2, 2]), {"level": 1})
        self.assertEqual(balanceLevel([10, 0, 0, 0]), {"level": 5})
        self.assertEqual(balanceLevel([2, 5]), {"level": 2})
        self.assertEqual(balanceLevel([4, 4, 4]), {"level": 2})
        self.assertEqual(balanceLevel([20]), {"level": 10})
        self.assertEqual(balanceLevel([0, 5, 0]), {"level": 3})
        self.assertEqual(balanceLevel([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]), {"level": 4})

if __name__ == "__main__":
    unittest.main()
