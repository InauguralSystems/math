"""Switch the original side-of-disk bit on the same two ordered roots."""
import json
from fractions import Fraction
from pathlib import Path
from local import enumerate_arc
def main():
    src=json.loads(Path("arcs.json").read_text())
    unit=src['unit']
    for i in (-100,-10,-1,0,1,10,100):
        p=src['arcs']['k0q-1']
        new=list(map(tuple,p))
        # Translate the four small contact edges so they continue to contain
        # the specified square. x=i/500000 in the formulas of the report.
        for (a,b),j in zip(((0,0),(i,-i),(2*i,0),(i,i)),(3,8,19,35)):
            for l in (j,j+1):
                x,y=new[l];new[l]=(x+a,y+b)
        n,count,sing,rows=enumerate_arc(new,unit)
        assert [(r[4],r[5],r[6]) for r in rows]==[(0,1,(i>0)-(i<0)),(0,-1,-1)]
        t=Fraction(i,500000)
        assert Fraction(rows[0][7])==((5-t)**2+1)/2
        print('x' ,i/500000,'(winding, sign, disk, side squared)',[(r[4],r[5],r[6],round(float(Fraction(r[7])),8)) for r in rows])
if __name__=='__main__':main()
