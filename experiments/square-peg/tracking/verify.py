"""Check supplied output files without repeating the slow enumeration. Run from root."""
from pathlib import Path
from collections import Counter
import csv,json,math
def verify(folder,counts):
    R=Path(folder)
    def load(f):return json.loads((R/f).read_text())
    def table(f):
        with (R/f).open() as stream:return list(csv.DictReader(stream))
    cases=load('inputs.json')
    by={p['id']:p for p in cases}
    W=load('witnesses.json')
    audit={x['id']:x for x in load('audit.json')}
    curves={x['id']:x for x in table('curves.csv')}
    assert set(by)==set(W)==set(audit)==set(curves)
    assert len(cases)==len(by)==counts[0] and sum(len(v) for v in W.values())==counts[1]
    for r in table('coverage.csv'):
        k=r['id'];n=len(by[k]['xy'])
        assert n*(n+1)//2==int(r['pairs'])
        assert audit[k]['independently_enumerated']
        assert len(W[k])==audit[k]['count']==int(curves[k]['squares'])==int(r['squares'])
        assert math.isclose(float(curves[k]['max_diag']),audit[k]['max_diag'],rel_tol=1e-12)
        assert math.isclose(float(curves[k]['max_gap']),audit[k]['max_traversal'],rel_tol=1e-12)
    first=table('first.csv');matched=table('certified.csv')
    assert len(first)==len(by)*7 and len(matched)==len(by)*2
    for x in first+matched:assert 0<=int(x['index'])<len(W[x['id']])
    assert all(float(x['ratio'])>=.5 for x in matched if x['method']=='certified')
    for m in ['previous_history','certified']:
        rows=[r for r in matched if r['method']==m]
        print(folder,m,len(rows),'pair tests',sum(int(p['pairs']) for p in rows),'worst',round(min(float(p['ratio']) for p in rows),6))
    sweep=table('seed_sweep.csv')
    assert len(sweep)==counts[2]
    flags=table('bounds.csv')
    assert len(flags)==len(by)+len(sweep)
    assert all(x['large']=='1' or x['certified_8']=='0' for x in flags)
    print('Reports agree for',len(by),'polygons with',counts[1],'squares.')
if __name__=='__main__':
    verify('results',(57,4025,2033));verify('check/results',(30,5768,2956))
