"""Setting the Prep Board

The kitchen passes plates out in whatever order the cooks can manage, but some components have to be ready before others can be plated.
The board holds `tasks`, a list of distinct prep ticket numbers, and `deps` is a list of pairs: `deps[i]` is `[a, b]`, meaning ticket `a` must be finished before ticket `b` can start.
Return the order to work the tickets so every prerequisite is honored, choosing the smallest available ticket number first at each step, with every ticket appearing exactly once.
If the tickets cannot all be worked because the prerequisites loop back on themselves, return an empty list.

### Constraints

* the number of prep tickets is from 0 to 40
* every prep ticket number is an integer from 0 to 1000000 inclusive
* the number of prerequisite pairs is from 0 to 10
* every ticket number inside a prerequisite pair is an integer from 0 to 1000000 inclusive
"""
import unittest
import collections

def prepOrder(tasks, deps):
    """Return the task identifiers in the required order."""
    reqs = collections.defaultdict(set)
    for a, b in deps:
        reqs[b].add(a)

    todo = set(tasks)
    done = set()
    order = []
    while todo:
        cando = [i for i in todo if done >= reqs[i]]
        if not cando:
            return []
        pick = min(cando)
        order.append(pick)
        todo.remove(pick)
        done.add(pick)

    return order


class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(prepOrder([0, 1, 2, 3], [[0, 1], [1, 2], [2, 3]]), [0, 1, 2, 3])
        self.assertEqual(prepOrder([0, 1, 2, 3], [[0, 3], [1, 2]]), [0, 1, 2, 3])
        self.assertEqual(prepOrder([3, 1, 2], []), [1, 2, 3])
        self.assertEqual(prepOrder([5, 1, 4, 2], [[1, 2]]), [1, 2, 4, 5])
        self.assertEqual(prepOrder([0, 1, 2], [[1, 0]]), [1, 0, 2])
        self.assertEqual(prepOrder([4, 7, 9, 1], [[4, 7], [7, 9], [9, 4]]), [])
        self.assertEqual(prepOrder([], []), [])
        self.assertEqual(prepOrder([42], []), [42])
        self.assertEqual(prepOrder([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [[1, 0], [3, 2], [5, 4], [7, 6], [9, 8], [0, 2], [2, 4], [4, 6], [6, 8], [0, 9]]), [1, 0, 3, 2, 5, 4, 7, 6, 9, 8])
        self.assertEqual(prepOrder([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39], [[1, 0], [2, 3], [4, 5], [6, 7], [8, 9]]), [1, 0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39])

if __name__ == "__main__":
    unittest.main()
