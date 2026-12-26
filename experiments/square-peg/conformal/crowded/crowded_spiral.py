"""Numerical samples for the crowded spiral. Run with Python 3 and mpmath.
Use the remaining depth and 1-z at extreme scales to avoid cancellation.
Run verify_crowded.py for the separate interval tests.
"""
import argparse
import csv
from pathlib import Path
from itertools import combinations
from mpmath import mp

mp.dps = 95
F = mp.mpf
DIAM_EST = F('1.1664941124655401')  # used for reporting only
SEEDS = [
    ('P1','1.7389190423547878 0.8565771591795088 -0.7494466897665866 -1.8235218077071962'),
    ('P2','17.37125181831287 2.784170818646748 -0.7561087714934855 -12.798275659560014'),
    ('P3','18.518809205304798 3.3002812616694275 -1.0872280419115259 -12.332372266214609'),
    ('U1','18.70308624505455 3.321112508309864 -1.0072615227706398 12.205529800959145'),
    ('U2','12.308403438408027 -18.3561970334712 3.142842926882372 -0.8662481228942933'),
    ('U3','12.736267899665984 -17.371399359197156 2.7560075407026967 -0.6518160456869739'),
    ('U4','17.081406151337518 2.648727239171414 -0.6217332019743399 12.901133286425319'),
    ('U5','22.70195598483057 -23.56194664336647 -10.862314034466523 -10.251798384829208'),
]

def level(S):
    d = mp.exp(4-S*S)/S
    return d,d*(2-d)

def persistent_coords(t):
    return 4-mp.ln(2)+t*t, mp.sign(t)

def tip_params(k,l):
    p,q = 8*mp.pi*k,(8*l-1)*mp.pi
    b = -mp.log(p*q)
    return (0,k,k+l,l), (1,1,-1,-1), [b,b-q,b+p-q,b+p]

def vertex(x,sign,delta):
    """x + i*y = 4 - Log(1-z), delta = 1-r^2. Avoid subtracting z from 1."""
    u = mp.exp(4-x)
    c = (u+delta/u)/2
    assert 0<=c<1
    y = sign*mp.acos(c)
    w = mp.mpc(x,y)
    a = mp.exp(-mp.log(w)/4-mp.j*mp.sqrt(w)/2)
    return a,u*mp.exp(-mp.j*y)

def residual(P):
    A,B,C,D = P
    u,v = A+C-B-D,D-A-mp.j*(B-A)
    return [u.real,u.imag,v.real,v.imag]

def metrics(verts,delta):
    P,U = zip(*verts)
    side = abs(P[1]-P[0])
    chord = min(abs(x-y) for x,y in combinations(U,2))
    m = mp.asin(chord/(2*mp.sqrt(1-delta)))/mp.pi
    rel = max(map(abs,residual(P)))/side
    assert rel<F('1e-68')
    return side,m,chord,rel

def persistent(seed,delta=F(0)):
    def vv(t):
        return [vertex(*persistent_coords(i),delta) for i in t]
    def f(*t):
        return residual([u[0] for u in vv(t)])
    t = list(mp.findroot(f,list(map(F,seed.split())),tol=F('1e-84')))
    return t, vv(t)

def tip(k,l,S):
    K,s,b0 = tip_params(k,l)
    delta = level(S)[1]
    def vv(b):
        return [vertex((S-4*mp.pi*n)**2-u,v,delta) for n,u,v in zip(K,b,s)]
    def f(*b):
        P = [4*S*(mp.sqrt(S)*mp.exp(mp.j*S/2)*z-1) for z,_ in vv(b)]
        u = residual(P)
        u[0] *= S
        return u
    b = list(mp.findroot(f,b0,tol=F('1e-78'),maxsteps=30))
    return b,vv(b)

def fmt(a,n=18):
    return mp.nstr(a,n)

def main(output):
    rows=[]
    for name,seed in SEEDS:
        t,V = persistent(seed)
        side,m,chord,rel = metrics(V,0)
        print(name,*[fmt(x,12) for x in (side/DIAM_EST,m,chord/2)])
        rows.append([name,'boundary limit',fmt(side),fmt(side/DIAM_EST),fmt(m),fmt(mp.log10(m)),
                     'infinite',fmt(chord/2),fmt(rel,5),'signed t',*[fmt(x,38) for x in t]])
    for k,l in [(1,1),(1,2),(2,1)]:
        for S in map(F,['1e4','1e6','1e8']):
            d,delta = level(S)
            b,V = tip(k,l,S)
            side,m,chord,rel = metrics(V,delta)
            H = chord/delta
            ratio = side/DIAM_EST
            p,q = 8*mp.pi*k,(8*l-1)*mp.pi
            theory = mp.sqrt(p*p+q*q)/(4*S**F('1.5'))
            print(k,l,int(S),*[fmt(x,16) for x in (ratio,mp.log10(m),mp.log10(H),side/theory)])
            rows.append([f'T({k},{l})',str(int(S)),fmt(side),fmt(ratio),fmt(m),fmt(mp.log10(m),30),
                         fmt(mp.log10(H),26),fmt(chord/(2-d)),fmt(rel,5),'b',*[fmt(x,38) for x in b]])
    with output.open('w', newline='') as stream:
        out=csv.writer(stream, lineterminator='\n')
        out.writerow(['branch','S','side','side_over_diam_est','min_gap_turns','log10_min_gap',
                      'log10_H','depth_times_H','relative_error','coordinate','A','B','C','D'])
        out.writerows(rows)

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Destination for the 17 proposed roots")
    main(parser.parse_args().output)
