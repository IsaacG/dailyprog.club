"""The Feud at the Long Table

At a village feast, the hosts seat guests around one long table, and some guests refuse to sit anywhere near certain others.
Each guest's dislikes are recorded as a bitmask: bit j of `adj[i]` is set when guest i and guest j cannot both be seated.
The dislike is mutual, and no guest dislikes themselves.

Given `adj`, return the largest number of guests that can be seated at the table with no two of them disliking each other.

### Constraints

* 1 <= n <= 30, where `n` is the number of guests (the length of `adj`)
* each entry of `adj` is an integer from 0 to 1073741823 inclusive
"""
import unittest
import itertools


def add_to_disjoint_sets(sets: list[set[int]], new: set[int]):
    """Add in-place a new set to a list of disjoint sets.."""
    for a in list(sets):
        if a & new:
            sets.remove(a)
            a |= new
            return add_to_disjoint_sets(sets, a)
    sets.append(new)


def bits(n: int):
    """Yield bit positions for int n."""
    i = 0
    while n:
        if n & 1:
            yield i
        n >>= 1
        i += 1


def largestSet(adj):
    """Return the size of the largest conflict-free set."""
    n = len(adj)

    # Split into disjoint groups, with disliked clustered inside a group.
    # People in one group have no issues with people in other groups.
    # Each group can be solved independently for the max attendees.
    groups = [{i} for i in range(n)]
    for i, j in enumerate(adj):
        for bit in bits(j):
            add_to_disjoint_sets(groups, {i, bit})

    def largestSubset(group):
        """Solve a sub-group. Try to find a solution for decreasing group sizes, starting with everyone."""
        n = len(group)
        for i in range(n + 1)[::-1]:
            # With n people and trying to seat i, anyone with more than `n - i` issues cannot sit in a group of n.
            max_exclude = n - i
            options = [j for j in group if adj[j].bit_count() <= max_exclude]
            # Try all combinations of people from this group.
            for included in itertools.combinations(options, r=i):
                included = set(included)
                # Combined exclude mask.
                bitmask = 0
                for j in included:
                    bitmask |= adj[j]
                if bitmask.bit_count() <= max_exclude and included.isdisjoint(bits(bitmask)):
                    return i

    return sum(largestSubset(group) for group in groups)



class TestSolution(unittest.TestCase):
    def test_data(self):
        self.assertEqual(largestSet([6, 5, 3, 0]), 2)
        self.assertEqual(largestSet([2, 5, 10, 4]), 2)
        self.assertEqual(largestSet([0]), 1)
        self.assertEqual(largestSet([6, 5, 3]), 1)
        self.assertEqual(largestSet([30, 1, 1, 1, 1]), 4)
        self.assertEqual(largestSet([0, 0, 0]), 3)
        self.assertEqual(largestSet([1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 1073709056, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767, 32767]), 15)

if __name__ == "__main__":
    unittest.main()
