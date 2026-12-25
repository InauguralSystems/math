"""Exact witnesses and all-square bounds for a normalized-arclength experiment.

Run with Python 3.10+ to regenerate perimeter.csv. See perimeter.md for the
proof of completeness. This uses an analytic upper bound and a matching
rational square, not brute-force enumeration of the whole polygon.
"""
from fractions import Fraction as F
import csv
from decimal import Decimal as D, getcontext
from pathlib import Path

def waveform(x,m):
    return -m*(1-abs((x%2)-1))

def check(k):
    assert k>=4 and isinstance(k,int)
    m=32*k                   # tooth height in grid units
    scale=256*k*k            # number of grid steps per unit of length
    a=scale//8               # horizontal span of the whole corrugation
    assert a==32*k*k and m*m==4*scale and m%4==0 and a%2==0
    assert 32*m<=scale
    # Iterate through all tooth edges and verify their exact squared lengths.
    last=0
    for i in range(1,a+1):
        y=-m*(i%2)
        assert -m<=y<=0 and 1+(y-last)**2 == 1+m*m
        last=y
    assert last==0
    # The formulas below use coordinates relative to the left end of the
    # corrugation. Add a to x and divide both coordinates by scale for output.
    b=F(m**3,m*m+1)
    d=F(m*m,m*m+1)
    c=F(m+1,2)
    corners=[(c-b/2,(-m-d)/2),(c+d/2,(-m-b)/2),
             (c+b/2,(-m+d)/2),(c-d/2,(-m+b)/2)]
    for x,y in corners:
        assert 0<x<a and y==waveform(x,m)
    sq=lambda u,v: (u[0]-v[0])**2+(u[1]-v[1])**2
    for i in range(4):
        assert sq(corners[i],corners[(i+1)%4])==(b*b+d*d)/2
        assert sq(corners[i],corners[(i+2)%4])==b*b+d*d
    assert b==m*d and d==m*(m-b) and b*2<a
    # U = 15/8 + sqrt(2) < 7/2. The known maximizing square's
    # intervening boundary length strictly exceeds 7/2.
    assert b*b*(1+m*m) > F(49,4)*scale**2
    assert b>4 and b/a < F(1,k)
    # Floating decimal output is a display aid. All comparisons above are exact.
    r=D(1+m*m).sqrt()
    w=D(a)*r/D(scale)
    u=D(15)/D(8)+D(2).sqrt()
    braw=D(b.numerator)/D(b.denominator)
    peak=braw*r/D(scale)/(w+u)
    axis=D(1)/D(2)
    return dict(k=k,edges=a+4,teeth=a//2,height=str(F(m,scale)),
                arclength_Hmax=f'{peak:.12f}',strict_upper_bound=str(F(1,k)),
                fixed_clock_Hmax=str(axis),equal_edge_Hmax=str(b/(a+4)),perimeter=f'{w+u:.10f}',
                maximizing_square_xy=' '.join(f'({(x+a)/scale},{y/scale})' for x,y in corners))

def main():
    getcontext().prec=42
    rows=[check(2**j) for j in range(2,9)]
    with Path(__file__).with_name('perimeter.csv').open('w',newline='') as stream:
        table=csv.DictWriter(stream,fieldnames=list(rows[0]))
        table.writeheader()
        table.writerows(rows)
    for row in rows:
        print(row['k'],row['edges'],row['arclength_Hmax'],row['fixed_clock_Hmax'])

if __name__=='__main__':main()
