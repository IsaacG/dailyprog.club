"""The Understudy's Route

A repertory theatre keeps a list of approved understudies, each written as a three-letter code for the role they can cover.
To move a production from one cast code to another, the company swaps a single letter at a time, and every intermediate code on the way must be one the theatre has approved.

Given `start`, `finish`, `words` and `limit`, return true if the production can get from `start` to `finish` in at most `limit` single-letter swaps, using only approved codes in between, and false otherwise.
If `start` equals `finish`, no swaps are needed and the answer is true.

### Constraints

* `words` holds between 0 and 50 approved codes.
* `start`, `finish` and every approved code have the same length.
* `0 <= limit <= 100000`.
"""
import unittest
import collections

def canStage(start, finish, words, limit):
    # return True if finish can be reached in at most limit steps
    words = set(words) | {finish}
    todo = collections.deque([(start, 0)])
    while todo:
        current, count = todo.popleft()
        if current == finish and count <= limit:
            return True
        for option in list(words):
            if sum(a != b for a, b in zip(current, option)) == 1:
                words.remove(option)
                todo.append((option, count + 1))
    return False
    

class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(canStage("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 4), True)
        self.assertEqual(canStage("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 3), False)
        self.assertEqual(canStage("abc", "abc", [], 0), True)
        self.assertEqual(canStage("aaa", "zzz", [], 3), False)
        self.assertEqual(canStage("abc", "abd", [], 1), True)
        self.assertEqual(canStage("aaa", "abb", ["aab"], 2), True)
        self.assertEqual(canStage("aaa", "aaz", ["aaa", "aba", "aca", "ada", "aea", "afa", "aga", "aha", "aia", "aja", "aka", "ala", "ama", "ana", "aoa", "apa", "aqa", "ara", "asa", "ata", "aua", "ava", "awa", "axa", "aya", "aza", "baa", "bba", "bca", "bda", "bea", "bfa", "bga", "bha", "bia", "bja", "bka", "bla", "bma", "bna", "boa", "bpa", "bqa", "bra", "bsa", "bta", "bua", "bva", "bwa", "bxa"], 1), True)

if __name__ == "__main__":
    unittest.main()
