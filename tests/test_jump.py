import unittest
from scripts.jump import rank

def candidate(name='a', **kw):
    return dict(name=name, fit=.5, utility=.5, feasibility=.5, novelty=.5, uncertainty=.5, cost=.5, violates_constraints=False) | kw

class TestRank(unittest.TestCase):
    def test_constraints(self):
        self.assertEqual(rank([candidate(violates_constraints=True)]), [])
    def test_fit(self):
        self.assertEqual(rank([candidate('low',fit=.1),candidate('high',fit=.9)])[0]['name'],'high')
    def test_cost(self):
        self.assertEqual(rank([candidate('high',cost=.9),candidate('low',cost=.1)])[0]['name'],'low')
    def test_invalid(self):
        with self.assertRaises(ValueError): rank([candidate(fit=float('nan'))])
    def test_tie(self):
        self.assertEqual(rank([candidate('b'),candidate('a')])[0]['name'],'a')
    def test_empty(self):
        self.assertEqual(rank([]), [])
