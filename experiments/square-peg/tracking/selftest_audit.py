"""Hand-checked positive, negative, singular and endpoint controls for audit.py."""
import unittest
from audit import check, polygon, independent


def case(xy):
    return dict(id='test',scale=1,xy=xy,times=[f'{i}/{len(xy)}' for i in range(len(xy))])


class TestReader(unittest.TestCase):
    triangle=case([(0,0),(1,0),(0,1)])
    first=[[0,0],[0,'1/2'],[1,'1/2'],[2,'1/2']]
    second=[[0,'1/3'],[1,'1/3'],[1,'2/3'],[2,'2/3']]

    def test_endpoints_same_edge_and_opposite_distances(self):
        r=check(self.triangle,[self.first,self.second],0)
        self.assertEqual((r['count'],r['max_diag_squared'],r['max_traversal_exact']),
                         (2,'1/2','1/2'))
        self.assertTrue(r['independently_enumerated'])

    def test_wrong_vertex_or_order(self):
        for row in ([self.first[0], [0,'1/3'],*self.first[2:]], self.first[::-1]):
            with self.assertRaises(ValueError):
                check(self.triangle,[row],0)

    def test_incomplete_list(self):
        with self.assertRaisesRegex(ValueError,'1 missing'):
            check(self.triangle,[self.first],0)

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,'Repeated square'):
            check(self.triangle,[self.first,self.first[1:]+self.first[:1]],0)

    def test_homogeneous_scale(self):
        r=check(dict(self.triangle,scale=2),[self.first,self.second],0)
        self.assertEqual((r['max_diag_squared'],r['max_traversal_exact']),('1/8','1/2'))

    def test_noncanonical(self):
        with self.assertRaisesRegex(ValueError,'out of range'):
            check(self.triangle,[[[2,1],*self.first[1:]]],0)

    def test_continuous(self):
        for width in (1,2):
            with self.assertRaisesRegex(ValueError,'Continuous positive square family'):
                independent(polygon(case([(0,0),(width,0),(width,1),(0,1)])))

    def test_crossing(self):
        with self.assertRaisesRegex(ValueError,'meet'):
            polygon(case([(0,0),(1,1),(1,0),(0,1)]))


if __name__=='__main__': unittest.main()
