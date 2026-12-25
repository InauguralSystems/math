"""Re-test the saved examples against the filled-square parity proposal.
Run python3 test_hull.py in this directory. No nonstandard dependencies.
"""
import json,csv
from collections import Counter
from direct import independent, polygon, add, sub, cross, dot, norm2, Q
from edge import observe, Singular
from reader import observe as disk_observe
def diagonals(case):
    n=len(case["xy"])
    data=polygon(dict(scale=1,xy=case["xy"],times=[str(Q(i,n)) for i in range(n)]))
    for sol in sorted(independent(data)[0]):
        assert all(0<t<1 for i,t in sol)
        pts=[add(data[0][i],tuple(t*x for x in data[3][i][2])) for i,t in sol]
        c=tuple(sum(x)/4 for x in zip(*pts))
        v=sub(pts[0],c)
        assert norm2(v)>0 and all(norm2(sub(p,c))==norm2(v) for p in pts)
        yield c,v
def compare(o,square):
    c,v=square
    q=sub(o,c)
    # Coordinates along the two half-diagonals give the unit l1 ball.
    t=abs(dot(q,v))+abs(cross(q,v))-norm2(v)
    return (t>0)-(t<0)
cases={c['id']:c for c in json.load(open('curves.json'))}
tables={k:list(diagonals(c)) for k,c in cases.items()}
checks=Counter()
with open('observers.csv') as src, open('hull_audit.csv','w') as dst:
    out=csv.writer(dst)
    out.writerow(['shape','probe','inside','filled','disk','W_edge','prediction','status'])
    for row in csv.DictReader(src):
        key=row['shape']
        o=tuple(int(row[a]) for a in ('x','y'))
        signs=[compare(o,s) for s in tables[key]]
        b=int(row['inside'])
        actual=signs.count(-1)
        prev=int(row['cover'])
        disk_n=sum(norm2(sub(o,c))<norm2(v) for c,v in tables[key])
        assert disk_n==prev
        old_b,old_w,_=disk_observe(cases[key]['xy'],o)
        assert old_b==b and (old_b^old_w)==prev%2
        assert prev>=actual and len(signs)==int(row['squares'])
        vals=[key,row['probe'],b,actual,prev]
        if 0 in signs:
            checks['on_edge']+=1
            out.writerow(vals+['','','on_edge'])
            continue
        try:
            inside,w,hits=observe(cases[key]['xy'],o)
        except Singular as ex:
            checks['singular']+=1
            out.writerow(vals+['','',str(ex)])
            continue
        assert b==inside
        if actual>0:
            from fractions import Fraction
            assert all(norm2(v)>=Fraction(row['distance2']) for (c,v),sign in zip(tables[key],signs) if sign<0)
        checks['tested']+=1
        checks['disagreements']+=int((b^w)!=(actual%2))
        checks['different_disk_parity']+=int(actual%2!=prev%2)
        out.writerow(vals+[w,b^w,'pass' if actual%2==(b^w) else 'fail'])
print(len(cases),'polygons',sum(map(len,tables.values())),'squares')
print(checks)
assert checks['tested']+checks['singular']+checks['on_edge']==500
assert not checks['disagreements']
assert checks['tested']==500
