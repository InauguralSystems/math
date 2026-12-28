"""A318. Classify the exact two polygonal limits, including singular cells."""
from collections import Counter
from fractions import Fraction
import unittest

from components import _cells
from itinerary import _at


def classify(k):
    # Extra closing edges make the end parameters distinct in the cyclic
    # solver. Retain only cells on the first seven segments, including ends.
    p = [(0, -10), (0, -1), (1, -1), (1, 0), (-k, 0), (-k, k),
         (0, k), (0, 10), (20, 10), (20, -10), (0, -10)]
    shapes = set()
    for indices, vertices, _ in _cells(p, Counter()):
        if max(indices) >= 7:
            continue
        # A nontrivial parameter segment would also count as a failure.
        assert len(vertices) == 1
        corners = [_at(p, t) for t in vertices[0]]
        assert all(isinstance(v, (int, Fraction)) for xy in corners for v in xy)
        shapes.add(frozenset(corners))
    return shapes


def intended(k):
    return {frozenset([(0, 0), (1, 0), (1, -1), (0, -1)]),
            frozenset([(0, 0), (-k, 0), (-k, k), (0, k)])}


class SharedSlot(unittest.TestCase):
    def test_extra_diamond_at_equal_sizes(self):
        extra = frozenset([(1, 0), (0, 1), (-1, 0), (0, -1)])
        self.assertEqual(classify(1), intended(1) | {extra})

    def test_only_two_at_unequal_sizes(self):
        self.assertEqual(classify(2), intended(2))
