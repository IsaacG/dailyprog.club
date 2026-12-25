"""The Harbor Signal Board

The harbor master's signal board shows a number in binary on a row of lamps: a lamp is lit for each 1 bit and dark for each 0.
For each berth, the board shows every integer from 0 up to that berth's limit, one after another, and the duty log adds up how many lamps are lit across all of them.
For example, a limit of 3 shows 0, 1, 10 and 11, for a total of 4 lit lamps.

Given the array `limits`, return an array of the same length where entry i is that total for `limits[i]`.

### Constraints

* the array `limits` has between 0 and 6 entries
* every entry of `limits` is an integer from 0 to 1000000000000 inclusive
"""
import unittest

"""
Explanation-ish.
* Base cases:`0b0 => 0; 0b1 => 1; 0b10 => 2` by examination
* The 1's used in a number can be composed of the 1's used in a number with fewer digits, giving a `O(log2(n))` approach (with DP).
* `0b100nnnn` can be split into ranges `[0..0b1000000]` + `(0b1000000..0b100nnnn]`. The 1's used up to `0b100nnnn` are the 1's used in both ranges.
* * Range `[0..0b1000000)` uses `1` + `count(0b1000000 - 1)`
* * Range `(0b1000000..0b100nnnn]` has `0b000nnnn` numbers in it, so the left-most `1` is used `0b000nnnn` many times. Plus the number of 1's needed for `(0b0000000..0b000nnnn]` (with the left-most `1` zeroed out)
"""

import functools

@functools.cache
def count(i):
    if i <= 2:
        return i
    j = 1 << (i.bit_length() - 1)
    k = i - j
    if i == j:
        return 1 + count(i - 1)
    return count(j) + k + count(k)

def countOnesUpTo(limits):
    # return, for each limit, the total number of 1 bits in the binary forms of all integers from 0 through it
    return [count(limit) for limit in limits]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(countOnesUpTo([3, 0, 7]), [4, 0, 12])
        self.assertEqual(countOnesUpTo([8, 1]), [13, 1])
        self.assertEqual(countOnesUpTo([]), [])
        self.assertEqual(countOnesUpTo([2]), [2])
        self.assertEqual(countOnesUpTo([5, 5, 5]), [7, 7, 7])
        self.assertEqual(countOnesUpTo([16]), [33])
        # self.assertEqual(countOnesUpTo([549755813887, 8, 1, 0, 1048575, 2]), [10720238370816, 13, 1, 0, 10485760, 2])

if __name__ == "__main__":
    unittest.main()
