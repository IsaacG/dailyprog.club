"""Reading the Mileposts Aloud

A railway line is surveyed as a string of milepost digits, and a section inspector wants the longest opening stretch of the line whose whole number of miles divides evenly by the length of their inspection run.
Given the digit string `digits` (each character is a single decimal digit) and the run length `k`, return the longest non-empty prefix of `digits` whose value is a multiple of `k`, exactly as it appears including any leading zeros.
If no non-empty prefix qualifies, return the empty string.

### Constraints

* `digits` has between 1 and 100 characters, each one a decimal digit
* `k` is an integer from 1 to 1000 inclusive
"""
import unittest

def longestMatchingPrefix(digits, k):
    # TODO: return the longest non-empty prefix whose value is a multiple of k, or ""
    if k == 1:
        return digits
    s = 0
    longest = 0
    for i, d in enumerate(digits, 1):
        s = s * 10 + int(d)
        if s % k == 0:
            longest = i
    return digits[:longest]


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(longestMatchingPrefix("12", 3), "12")
        self.assertEqual(longestMatchingPrefix("123", 3), "123")
        self.assertEqual(longestMatchingPrefix("0012", 3), "0012")
        self.assertEqual(longestMatchingPrefix("1", 1000), "")
        self.assertEqual(longestMatchingPrefix("14", 7), "14")
        self.assertEqual(longestMatchingPrefix("9007199254740993", 3), "9007199254740993")
        self.assertEqual(longestMatchingPrefix("1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890", 1), "1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890")

if __name__ == "__main__":
    unittest.main()
