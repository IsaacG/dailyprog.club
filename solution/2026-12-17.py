"""One Possible Firing Order

A potter is loading the kiln and has a list of pieces, `tasks`, each of which must be fired.
Some pieces must go into the kiln before others, and those pairings are given in `before` and `after`: for each index i, the piece named `before[i]` must be fired earlier than the piece named `after[i]`.
A firing order is any list containing every piece from `tasks` exactly once, including pieces that appear in no pairing at all, that respects every such pairing.

Return `true` if exactly one firing order satisfies all the pairings, and `false` if there are none or more than one.

### Constraints

* the number of pieces in `tasks` is from 2 to 20 inclusive
* `before` has from 1 to 19 entries
* `after` has from 1 to 19 entries
"""
import unittest
import collections

def hasUniqueFiringOrder(tasks, before, after):
    # TODO: return True if exactly one valid order exists, False otherwise
    prereqs = collections.defaultdict(set)
    for i, j in zip(before, after):
        prereqs[j].add(i)
    todo = set(tasks)
    done = set()
    while todo:
        options = [i for i in todo if prereqs[i] <= done]
        if len(options) != 1:
            return False
        i = options[0]
        done.add(i)
        todo.remove(i)
    return True


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c"], ["a", "b"], ["b", "c"]), True)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c"], ["a", "a"], ["b", "c"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b"], ["a"], ["b"]), True)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c"], ["a", "b", "a"], ["b", "c", "c"]), True)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c", "d"], ["a", "a", "b", "c"], ["b", "c", "d", "d"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c", "d"], ["a", "a", "b"], ["b", "c", "d"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c"], ["a"], ["b"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b"], ["a", "b"], ["b", "a"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c", "d"], ["a", "c"], ["b", "d"]), False)
        self.assertEqual(hasUniqueFiringOrder(["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t"], ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s"], ["b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t"]), True)

if __name__ == "__main__":
    unittest.main()
