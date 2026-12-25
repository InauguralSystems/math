"""Exact arithmetic for the constants in original_bounds.md. Run without -O."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError('Run without -O')
def q(x):
    return F(str(x))
def spiral(error=F(1,200)):
    l,h = F(1,2),F(2)
    A,U,B,V=map(q,('.30','.36','.96','1.02'))
    for m in [A,U,B,V]:
        assert (m*50).denominator == 1
    assert U-A == V-B == F(3,50)
    A-=F(1,200)
    B-=F(1,200)
    r=(1+error)/(1-error)
    low = (1-error)*(1+l/(l+V)) - (1+error)*2*l/(l+A)
    high= (1+error)*(1+h/(h+B)) - (1-error)*2*h/(h+U)
    print('q1 G face bounds',low,high,float(low),float(high))
    assert low>0>high
    assert l/(l+V)/r>q('.325') and h/(h+B)*r<q('.684')
    assert l/(l+U)/r>q('.575') and h/(h+A)*r<q('.881')
    y=(q('.881')-q('.575'))/2
    assert y==q('.153')
    assert q('.549')**2<q('.325')-y*y and q('.684')<q('.828')**2
    assert (1+q('.549')-y)/2>q('.684') and (1-q('.549')+y)/2<q('.31')
    assert (1-error)/h*(1+q('.549'))**2/2>q('.75')**2
    assert (1+error)/l*(1+q('.828'))**2/2<q('1.85')**2
    assert (1+q('.549')-y)/2>=q('.698') and 1-q('.828')>y
    assert (1-q('.549')+y)/2<=q('.302')
    assert q('.302')/q('.698') < 6*q('.10') and y/q('.549')<6*q('.10')
    assert (1-error)/h*(1-q('.828'))**2/2>q('.085')**2
    assert (1+error)/l*((1-q('.549'))**2+y**2)/2<q('.48')**2
    # Phase allowance for an absolute displacement of .001/sqrt(N).
    assert h+V<4 and q('1.002')**2<1+error and q('.998')**2>1-error
    assert q('.002')/q('.998') < 6*q('.05')
    # For a monotone radial interpolation of the turn samples.
    assert F(1,200)<=error
    # Derivatives of the positive scalar root, and then of the angle map.
    A+=F(1,200) # Derivative check is only needed in the unshifted exact cells.
    B+=F(1,200)
    assert B-2*U>=q('.24')
    assert 4*((A*A)**2+(B-2*U)*A*A*B)>q('.339')**2
    assert 2*(h*h+2*U*h+V*U)+h*h<16
    assert 16/q('.339')<48
    assert 48/(4*l) + 1/l <= 26
    assert (26+2*y*26)/(2*q('.549'))<32
    assert 32**2+26**2<42**2 and q('.56')**2<q('.325')
    assert 42/(6*q('.56'))<13 and F(13,50)<1
    print('Angle, size, derivative and perturbation bounds passed')
if __name__=='__main__':
    spiral()
