from inputs import *
def extra():
    cases=[]
    for s in range(6):
        for l in range(5):
            n=32*2**l
            seed=48201+100*s+l
            scale=50000*(2**l)
            rng=random.Random(seed)
            # Independent phase, slope and amplitude per sequence.
            a=0.13*(s-2)
            amp=[1.45,1.89,2.22,2.73,3.14,3.59][s]
            w=[(-.94,-.35),(.93,-.27),(.85,.34+.02*s),(-.85,.48-.027*s)]
            points=[]
            for i,(p,q,h) in enumerate(zip(w,w[1:]+w[:1],(n//4,n//8,n//2,n//8))):
                for j in range(h):
                    t=j/h
                    x=p[0]*(1-t)+t*q[0]
                    y=p[1]*(1-t)+t*q[1]
                    if i==2 and j%2: y+=amp*1.7/h*(1+.16*m.sin(17*t+s))
                    points.append((x+a*y,y))
            xy=[[round(x*scale)+rng.randint(-3,3),round(y*scale)+rng.randint(-3,3)] for x,y in points]
            cases.append(dict(id=f'check-{s+1}-{n}',family='check',series=s+1,level=l+1,seed=seed,
                    xy=xy,scale=scale,times=[str(F(i,n)) for i in range(n)]))
    return cases
if __name__=='__main__':
    r=Path('check/results')
    r.mkdir(exist_ok=True,parents=True)
    rows=extra()
    (r/'inputs.json').write_text(json.dumps(rows,separators=(',',':')))
    with (r/'input.txt').open('w') as out:
        for item in rows:
            print(item['id'],len(item['xy']),item['seed'],item['scale'],file=out)
            for p in item['xy']:print(*p,file=out)
