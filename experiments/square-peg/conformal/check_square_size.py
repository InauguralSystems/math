"""Exact controls for the side polynomial, the clock means and the boundary law.
Run python3 check_square_size.py with SymPy. No numerical root finder is used.
In the polynomial cases, annulus containment is justified by the inequalities
in L191 (A168, §5). The matrix below is a way of evaluating contour power sums.
"""
from itertools import product
from sympy import (I, Poly, Rational as R, cancel, diff, limit,
                   expand, eye, gcd, im, log, re, simplify, sqrt, symbols, zeros)
if not __debug__:
    raise RuntimeError('Run without -O')

z,t,X,w = symbols('z t X w')
a,b=R(1,4),R(1,2)
eps=R(1,20)

def poly(expr):
    return Poly(expand(expr),z,extension=I)

def eval_matrix(expr,Z):
    v=zeros(Z.rows)
    for u in poly(expr).all_coeffs():
        v=v*Z+u*eye(Z.rows)
    return v

def recover(p,q,L):
    """All roots of the supplied p are inside the annulus in these tests.
    The center factor has already been removed. The eigenvalues of Z are
    these roots with multiplicity, so trace computes each contour integral.
    No gcd or common-root calculation enters the recovery.
    """
    p=poly(p).monic()
    n=p.degree()
    if n==0:
        return 0,1
    Z=zeros(n)
    for j in range(n-1):
        Z[j+1,j]=1
    for j in range(n):
        Z[j,n-1]=-p.nth(j)
    assert expand(Z.charpoly(z).as_expr()-p.as_expr())==0
    M=eval_matrix(q,Z)+t*eval_matrix(L,Z)
    traces=[n]
    e=[1]
    power=eye(n)
    for j in range(1,n+1):
        power=(power*M).applyfunc(expand)
        traces.append(expand(power.trace()))
        e.append(expand(sum((-1)**(k-1)*e[j-k]*traces[k] for k in range(1,j+1))/j))
    chi=expand(sum((-1)**j*e[j]*w**(n-j) for j in range(n+1)))
    diagonal=Poly(expand(chi.subs(w,t*X)),t)
    d=min(m[0] for m in diagonal.monoms())
    coef=Poly(diagonal.nth(d),X)
    assert coef.degree()==d
    return d,expand(coef.monic().as_expr())

def raw(f):
    A,B,C,D=[expand(f.subs(z,k*z)) for k in (1,I,-1,-I)]
    L=B-A
    return expand(D-A-I*L),expand(C-A-(1+I)*L),expand(L)

def control(label,phi,n,expected,inside=True):
    f=expand(z+eps*z**2*phi)
    assert sum(abs(c) for c in poly(diff(f-z,z)).all_coeffs())<1
    P,Q,L=raw(f)
    assert expand(P-eps*(-2+2*I)*z**2*phi)==0
    assert expand(Q-eps*(2+2*I)*z**2*phi.subs(z,I*z))==0
    p=cancel(P/(eps*(-2+2*I)*z**2))
    q=cancel(Q/(eps*(2+2*I)*z**2))
    if not inside:
        assert expand(phi-(z**4-1))==0
        assert expand(L.subs(z,1)-(I-1))==0
        p=q=1
    assert poly(p).degree()==poly(q).degree()==n
    d,T=recover(p,Q,L)
    assert expand(T-expected)==0
    # Independent control only. All shared roots in these samples have
    # the same multiplicity for the two errors.
    assert gcd(poly(p),poly(q)).degree()==d
    print(label,'triangle counts',(n,n),'joint marks',d,'side polynomial',T)
    return d,T

def run():
    # On |z|=3/4 the leading quartic dominates the other two terms.
    # On |z|=1/10 the constant dominates the others.
    for t0 in [0,R(1,100)]:
        assert R(3,4)**4>b**4+t0*R(3,4)
        assert b**4>R(1,10)**4+t0*R(1,10)
    shared=z**4-b**4
    T=X**4+R(1,4)
    control('shared',shared,4,T)
    control('split',shared+z/100,4,1)
    control('mixed',(z-a)*shared,5,T)
    control('repeated',shared**2,8,T**2)
    control('boundary only',z**4-1,0,1,False)
    assert raw(z)[:2]==(0,0)
    # Exact Jensen checks at L=1/2 and L=1. Root modulus is 1/sqrt(2).
    s=1/sqrt(2)
    assert s**4==R(1,4)
    assert simplify(4*log(s/R(1,2))-2*log(2))==0
    assert s<1
    print('Jensen threshold at 1/2 = 2 log(2), at 1 = 0')
    print('Circle exception: both quarter-turn errors vanish identically.')

    # These two functions have the same derivative at 0 and the same
    # log averages of both scalar triangle shapes at every r in [3/4,1].
    # The chord constant is sqrt(2), the numerator leading constants
    # have modulus 2 sqrt(2) eps. All four quartic roots are enclosed.
    assert simplify(abs(-2+2*I)*eps/abs(I-1)-R(1,10))==0
    assert simplify(abs(2+2*I)*eps/abs(I-1)-R(1,10))==0
    print('Both scalar geometric means = r^5/10 on [3/4,1] for shared and split.')

def nonquarter():
    # A regular L143 example with no center hit. f maps level 1/2
    # to the circle of center 2/15 and radius 8/15.
    u=(8+15*I)/17
    assert abs(u)==1 and u!=I
    f=lambda v: v/(1-v/2)
    A,B,C,D=map(lambda r: f(r*z), [1,u,-1,u.conjugate()])
    L=B-A
    for V,c in [(D,I),(C,1+I)]:
        G=cancel((V-A)/L-c)
        num,den=G.as_numer_denom()
        assert poly(num).degree()==1 and simplify(num.subs(z,b))==0
        # The sole pole of this normalized shape has modulus two.
        assert poly(den).degree()==1
        assert simplify(abs(poly(den).nth(0)/poly(den).nth(1)))==2
        assert simplify(G.subs(z,0))!=0
    assert simplify(L.subs(z,b)-8*(I-1)/15)==0
    # Residues of the two integrands in the one-hit law.
    P=cancel(D-A-I*L)
    Q=cancel(C-A-(1+I)*L)
    kernel=cancel(diff(P,z)/P)
    assert limit((z-b)*Q*kernel,z,b)==0
    assert simplify(limit((z-b)*L*kernel,z,b)-8*(I-1)/15)==0
    print('Nonquarter L143 case: one common root at 1/2, side 8 sqrt(2)/15.')

def modes(points):
    return [expand(sum(I**(-j*k)*x for j,x in enumerate(points))/4) for k in range(4)]

def norm2(u):
    return expand(re(u)**2+im(u)**2)

def boundary_controls():
    # Arbitrary four-point Fourier expansion and the square equations.
    A,B,C,D=symbols('A B C D')
    c,u,v,w0=modes([A,B,C,D])
    for j,x in enumerate([A,B,C,D]):
        assert expand(c+I**j*u+(-1)**j*v+(-I)**j*w0-x)==0
    L=B-A
    assert [expand(x) for x in modes([A,B,B+I*L,A+I*L])[2:]]==[0,0]
    # Exact maxima and moments on four atomic vertices. This is a finite control,
    # not an assumption on harmonic measure for the full boundary identity.
    for name,supp in [('square',[1,I,-1,-I]),('line',[-1,-R(1,3),R(1,3),1])]:
        marks=[]
        for p in product(supp,repeat=4):
            c,u,v,w0=modes(p)
            x=2*norm2(u)
            y=1-(norm2(v)+norm2(w0))/4
            assert R(5,8)<=y<=1
            marks.append((x,y))
        best=max(x for x,y in marks if y==1)
        assert best==(2 if name=='square' else 0)
        assert max(x*y**10 for x,y in marks)>0
        # For finite support, B_n = E[(X Y^k)^n] obeys
        # max^n / count <= B_n <= max^n. Check both and log-convexity.
        for k in [1,3,10]:
            peak=max(x*y**k for x,y in marks)
            moments=[sum((x*y**k)**n for x,y in marks)/R(len(marks)) for n in [1,2,3]]
            for j,moment in enumerate(moments,1):
                assert peak**j/len(marks)<=moment<=peak**j
            assert moments[1]**2<=moments[0]*moments[2]
        print(name,'squared side in limiting identity',best,'finite k=10 maximum',peak)

def continuous_circle():
    """Haar moments by extracting the constant Laurent coefficient."""
    points = symbols('u0:4')

    def squared_mode(j):
        u = sum(I**(-j*k)*x for k, x in enumerate(points))
        v = sum(I**(j*k)/x for k, x in enumerate(points))
        return u*v/16

    x = 2*squared_mode(1)
    y = 1-(squared_mode(2)+squared_mode(3))/4
    square = {u: I**k for k, u in enumerate(points)}
    assert (x.subs(square), y.subs(square)) == (2, 1)
    # Clear negative powers of all four variables. Only the constant
    # Laurent coefficient survives integration over four circles.
    for k, expected in enumerate([R(1, 2), R(29, 64), R(211, 512)]):
        shift = (points[0]*points[1]*points[2]*points[3])**(1+k)
        p = Poly(expand(shift*x*y**k), *points)
        assert p.coeff_monomial(shift) == expected
    # Fixing the first three points leaves at most one choice for U_2=0.
    assert diff(modes(points)[2], points[3]) == -R(1, 4)
    print('Circle moments 1/2, 29/64, 211/512. Limit order is proved in A168 §6.')


def triangle_speed():
    """Check the Möbius branch and its radial turning point (L197)."""
    v = symbols('v')
    start = 2*(v+1+2*I)/(1+(1+2*I)*v)
    f = lambda u: u/(1-u/2)
    A, B, C = (f(u*start) for u in (1, -1, v))
    assert cancel((C-A)/(B-A)) == 1+I
    # At |v|=1 conjugation replaces v by 1/v. The inverse map of the
    # fourth corner must put it on the same source level, identically.
    D = A+I*(B-A)
    fourth = cancel(D/(1+D/2))

    def on_circle_abs2(expr):
        return cancel(expr*expr.conjugate().subs(v.conjugate(), 1/v))

    r2 = on_circle_abs2(start)
    assert cancel(on_circle_abs2(fourth)-r2) == 0
    assert cancel(on_circle_abs2(B-A)-2*r2/(1-r2/4)**2) == 0
    cosine, sine = (v+1/v)/2, (v-1/v)/(2*I)
    dr2 = I*v*diff(r2, v)
    assert cancel(dr2-16*(1+3*cosine)/(3+cosine-2*sine)**2) == 0
    V = (-1-2*sqrt(2)*I)/3
    assert simplify(V*V.conjugate()) == 1
    assert simplify(start.subs(v, V)-2*(sqrt(2)-1)*I) == 0
    assert simplify((I*v*diff(start, v)).subs(v, V)-3*(sqrt(2)-1)) == 0
    assert simplify(dr2.subs(v, V)) == 0
    assert simplify((1-r2/4).subs(v, V)-2*(sqrt(2)-1)) == 0
    print('L197: nonzero disk speed, zero radial speed, square side squared 2.')


if __name__=='__main__':
    run()
    nonquarter()
    boundary_controls()
    continuous_circle()
    triangle_speed()
    print('All exact controls passed.')
