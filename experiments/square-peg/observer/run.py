"""Run all frozen comparisons. Python 3.10+ with assertions enabled."""
import json, csv, math, itertools
from collections import Counter
from pathlib import Path
from direct import polygon, independent, add, sub, norm2, dot, cross, Q
from reader import observe, Singular

def at(p,v,t):
    return add(p,tuple(t*x for x in v))

def disks(data):
    xy,_,_,edges=data
    sols,_,_=independent(data)
    for sol in sorted(sols):
        assert all(0<t<1 for i,t in sol),sol
        pts=[at(xy[i],edges[i][2],t) for i,t in sol]
        m=tuple(sum(c)/4 for c in zip(*pts))
        r=norm2(sub(pts[0],m))
        assert r>0 and all(norm2(sub(p,m))==r for p in pts)
        assert sorted(norm2(sub(p,q)) for p,q in itertools.combinations(pts,2))==[2*r]*4+[4*r]*2
        yield m,r,pts[0]

def ground(data,O):
    b=0
    ds=[]
    for p,q,v,*_ in data[3]:
        u=sub(O,p)
        t=max(0,min(1,Q(dot(u,v),norm2(v))))
        ds.append(norm2(sub(O,at(p,v,t))))
        if p[1]<=O[1]<q[1] and cross(v,u)>0:b+=1
        if q[1]<=O[1]<p[1] and cross(v,u)<0:b-=1
    assert abs(b)<=1 and min(ds)>0
    return abs(b), min(ds)

def check():
    grid=[(15971*i+1787,13741*j-997) for j in range(-2,3) for i in range(-2,3)]
    models=[];rows=[]
    for case in json.loads(Path('curves.json').read_text()):
        label=case['id']
        n=len(case['xy'])
        data=polygon(dict(scale=1,xy=case['xy'],times=[str(Q(i,n)) for i in range(n)]))
        xy=data[0]
        circles=list(disks(data))
        view=dict(id=label,xy=xy,circles=[[float(x),float(y),float(a-x),float(b-y)] for (x,y),r,(a,b) in circles],probes=[])
        for ix,O in enumerate(grid):
            where,W,hits=observe(xy,O)
            ib,d2=ground(data,O)
            assert ib==where
            covered=[]
            for j,(m,r,_) in enumerate(circles):
                dist=norm2(sub(m,O))
                if dist==r:raise Singular((label,O,'boundary square'))
                if dist<r:
                    assert r>=d2
                    covered.append(j)
            truth=len(covered)%2
            marked=sum(h[3] for h in hits)
            near=sum(h[3]*h[4] for h in hits)
            assert marked%2==W
            row=dict(shape=label,probe=ix,x=O[0],y=O[1],inside=where,distance2=str(d2),
                     squares=len(circles),cover=len(covered),truth=truth,
                     contacts=len(hits),marked=marked,visible=near,W=W,
                     predicted=where^W,drop=where,unmarked=where^(len(hits)%2),
                     nearest=where^(near%2))
            rows.append(row)
            view['probes'].append(dict(x=O[0],y=O[1],b=ib,d=math.sqrt(d2),cover=covered,
                                       h=len(hits),m=marked,v=near))
        models.append(view)
    with open('observers.csv','w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    Path('models.json').write_text(json.dumps(models,separators=(',',':')))
    print('Polygons',len(models),'squares',sum(len(m['circles']) for m in models))
    print('Placements',len(rows),'observer / truth',dict(Counter((r['inside'],r['truth']) for r in rows)))
    print('Totals', {k:sum(r[k] for r in rows) for k in ('cover','contacts','marked','visible')})
    print('Even positive',sum(r['cover']>0 and not r['truth'] for r in rows))
    print('All triple counts even',all(r['contacts']%2==0 for r in rows))
    for k in ['predicted','drop','unmarked','nearest']:
        errors=[r for r in rows if r[k]!=r['truth']]
        print(k,'errors',len(errors),'incorrect odd',sum(r[k] for r in errors),
              'incorrect odd with zero covering squares',sum(not r['cover'] for r in errors))
        for r in errors:
            if not r['cover']:
                print('  first example',r)
                break
    for m in models:
        print(m['id'],len(m['circles']),'squares, odd at',sum(len(p['cover'])%2 for p in m['probes']),'positions')
    assert all(r['truth']==r['predicted'] for r in rows)

if __name__=='__main__':
    check()
