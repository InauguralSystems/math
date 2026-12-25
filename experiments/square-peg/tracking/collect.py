"""Canonicalize each witness using its cyclically first edge and fraction."""
from fractions import Fraction as Q
import json
from collections import Counter
from pathlib import Path
import csv
from audit import polygon,certificate,independent
R=Path('results')
def location(row):
    loc=tuple((int(i),Q(t)) for i,t in zip(row[::2],row[1::2]))
    assert len(loc)==4
    return min(loc[i:]+loc[:i] for i in range(4))

def main():
    cases={c['id']:c for c in json.loads((R/'inputs.json').read_text())}
    witnesses={}
    totals=[]
    with (R/'all.txt').open() as f:
        for line in f:
            name,np,ns,si,h=line.split()
            data=polygon(cases[name])
            keys=Counter(location(next(f).split()) for k in range(int(h)))
            assert all(x==2 for x in keys.values()),name
            result=[[[i,str(t)] for i,t in k] for k in sorted(keys)]
            for loc in result:certificate(loc,data)
            assert result
            witnesses[name]=result
            totals.append([name,int(np),int(ns),int(si),len(keys)])
    assert set(witnesses)==set(cases)
    (R/'witnesses.json').write_text(json.dumps(witnesses,separators=(',',':')))
    with (R/'coverage.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','pairs','systems','singular','squares'])
        w.writerows(totals)
    print(len(totals),[sum(row[k] for row in totals) for k in range(1,5)])
if __name__=='__main__':main()
