"""Setting Each Letter Once

A small-press compositor has pulled a run of type from the job case, some letters more than once.
She wants to set every distinct letter of the run exactly once, keeping the letters in the order they were pulled, and she wants the finished line to read as early in the alphabet as possible.
Given `pulled`, the string of lowercase letters in the order they came out of the case, return the alphabetically smallest line that keeps every kept letter in its pulled order and uses each distinct letter of `pulled` exactly once.
If `pulled` is empty, return the empty string.

### Constraints

* the length of `pulled` is from 0 to 16 inclusive, and every character is a lowercase English letter
"""
import unittest

def smallestDistinctSubsequence(pulled):
    # TODO: return the alphabetically smallest subsequence containing each distinct letter exactly once

    def solve(idx, need):
        if not need:
            return ""
        seen, supplies = set(), {}
        for char in reversed(pulled[idx:]):
            if char in need:
                supplies[char] = len(seen)
                seen.add(char)
        pick = min(char for char, count in supplies.items() if count >= len(need) - 1)
        return pick + solve(idx + pulled[idx:].index(pick), need - {pick})

    return solve(0, set(pulled))


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(smallestDistinctSubsequence("bcabc"), "abc")
        self.assertEqual(smallestDistinctSubsequence("cbacdcbc"), "acdb")
        self.assertEqual(smallestDistinctSubsequence("abac"), "abc")
        self.assertEqual(smallestDistinctSubsequence("bac"), "bac")
        self.assertEqual(smallestDistinctSubsequence("a"), "a")
        self.assertEqual(smallestDistinctSubsequence("aaaa"), "a")
        self.assertEqual(smallestDistinctSubsequence(""), "")
        self.assertEqual(smallestDistinctSubsequence("cbacdcbcaaaaaaaa"), "acdb")

if __name__ == "__main__":
    unittest.main()
