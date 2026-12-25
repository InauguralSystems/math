"""Exact checks on all retained polygons, with a second enumeration."""
from audit import check,polygon,certificate
from attack import *
def one(pair):
    c,w=pair
    return check(c,w,0)
def verify(path):
    D=json.loads(path.read_text())
    old=None;tasks=[];base=ord(path.stem[0])-97
    rate=RATES[int(path.stem[1])-1]
    for level,(m,c) in enumerate(zip(D['meta'],D['inputs'],strict=True)):
        name=c['id'];n=8<<level
        assert len(c['xy'])==n and c['id']==m['id'] and c['scale']==S
        assert m['rate']==str(rate) and F(m['tail_units'])==AMP[base]*rate**level/(1-rate)
        assert all(F(t)==F(i,n) for i,t in enumerate(c['times']))
        assert all(u==S*min(i,n-i)*2//n for i,(u,y) in enumerate(c['xy']))
        z=[y for u,y in c['xy']]
        assert all(t-b>=FLOOR[base]*2*min(i,n//2-i)//(n//2) for i,(b,t) in enumerate(unpack(z)))
        if old is not None:
            assert z[::2]==old
            err=max(abs(2*z[i]-z[i-1]-z[(i+1)%n]) for i in range(1,n,2))
            assert err<=2*AMP[base]*rate**(level-1)
        tasks.append((c,D['hits'][name]));old=z
    return tasks
if __name__=='__main__':
    jobs=sum([verify(x) for x in sorted(out.glob('[abc][123].json'))],[])
    assert len(jobs)==63
    with multiprocessing.Pool(6) as p:
        res=p.map(one,sorted(jobs,key=lambda q:-len(q[0]['xy'])),chunksize=1)
    audit={u['id']:u for u in res}
    assert len(audit)==63
    for m in csv.DictReader((out/'attack.csv').open()):
        r=audit[m['id']]
        assert r['count']==int(m['squares']) and abs(r['max_traversal']-float(m['best']))<1.e-12 and abs(r['max_diag']-float(m['maxD']))<1.e-12
    (out/'audit.json').write_text(json.dumps(audit,indent=2))
    print(len(jobs),'polygons',sum(q['count'] for q in res),'squares. All agree.')
