"""Stringing the Lantern Booth

Before the night market opens, the stallholders string paper lanterns in a line, and each lantern carries a single letter on its shade.
The lanterns in `words` are to be strung end to end so that the last letter on each shade matches the first letter of the next, using every word exactly once and never breaking the line into separate runs.
Return true if the whole set can be strung as one continuous line, or false otherwise.

### Constraints

* 1 <= number of words <= 12
* every word is a non-empty string of lowercase letters
"""
import unittest

def canStringLanterns(words):
    # TODO: return True if the words can form one chain
    compressed = []
    for word in words:
        if word[0] == word[-1]:
            word = word[0]
            if word not in compressed:
                compressed.append(word)
        else:
            word = word[0] + word[-1]
            compressed.append(word)

    def canSolve(letter, words):
        if len(words) == 0:
            return True
        for i, word in enumerate(words):
            if word[0] == letter and canSolve(word[-1], words[:i] + words[i + 1:]):
                return True
        return False

    for i, word in enumerate(words):
        if canSolve(word[-1], words[:i] + words[i + 1:]):
            return True
    return False



class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(canStringLanterns(["ab", "bc", "cd"]), True)
        self.assertEqual(canStringLanterns(["a"]), True)
        self.assertEqual(canStringLanterns(["cd", "ab", "bc"]), True)
        self.assertEqual(canStringLanterns(["ab", "ba", "cd", "dc"]), False)
        self.assertEqual(canStringLanterns(["aa", "aa"]), True)
        self.assertEqual(canStringLanterns(["ab", "bc", "cd", "de", "ef", "fa", "gh", "hi", "ij", "jk", "kl", "lg"]), False)

if __name__ == "__main__":
    unittest.main()
