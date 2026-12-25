"""Check three exact controls and a limit of the size certificate."""
from fractions import Fraction as F
from audit import certificate,polygon,check
from analyse import write

def main():
    rows=[]
    for m in [8,64,512,4096]:
        e=F(1,m)
        # Rectangle of height e. Centered square and perimeter clock.
        q=F(m,2*m+2)
        rect=polygon(dict(scale=m,xy=[(0,0),(m,0),(m,1),(0,1)],times=['0',str(q),'1/2',str(F(1,2)+q)]))
        lo=str((1-e)/2);hi=str((1+e)/2)
        _,(d,h,_)=certificate([[0,lo],[0,hi],[2,lo],[2,hi]],rect)
        assert d==2*e**2 and h==F(1,2)
        # Split the bottom edge at 1/8 and 1/4 without changing geometry.
        # Give that subsegment 1-e of the clock. Distribute e among four remaining edges.
        trial=dict(id='clock',scale=8,xy=[(0,0),(1,0),(2,0),(8,0),(0,8)],times=list(map(str,[0,e/4,1-3*e/4,1-e/2,1-e/4])))
        w=[[[0,0],[2,'1/3'],[3,'1/2'],[4,'1/2']],[[2,'1/9'],[3,'1/3'],[3,'2/3'],[4,'2/3']]]
        info=check(trial,w,0)
        g=F(info['max_traversal_exact'])
        assert info['count']==2 and F(info['max_diag_squared'])==F(1,2) and g<=e
        # Unit square with protruding square tab of width e. The original four
        # corners remain. The full tab has two corners at its attachment.
        xy=[(0,0),(2*m,0),(2*m,2*m),(m+2,2*m),(m+2,2*m+2),(m,2*m+2),(m,2*m),(0,2*m)]
        knots=[0,m,2*m,2*m+m//2-1,2*m+m//2,2*m+m//2+1,2*m+m//2+2,3*m+2]
        tab=polygon(dict(xy=xy,scale=2*m,times=[str(F(k,4*m+2)) for k in knots]))
        _,(dt,ht,_)=certificate([[i,0] for i in (3,4,5,6)],tab)
        _,(db,hb,_)=certificate([[i,0] for i in (0,1,2,7)],tab)
        assert dt==2*e**2 and db==2 and ht==F(2,4*m+2)
        # The narrow rectangle rotated 45 degrees would need D >= (1+e)/2.
        assert d < ((1+e)/2)**2
        rows.append(dict(epsilon=e,rectangle_max_D2=d,rectangle_H=h,triangle_max_D2=info['max_diag_squared'],
                triangle_max_H=g,tab_small_D2=dt,tab_small_H=ht,tab_big_D2=db,tab_big_H=hb))
    write('controls.csv',rows)
    print('Exact controls passed.')
if __name__=='__main__':main()
