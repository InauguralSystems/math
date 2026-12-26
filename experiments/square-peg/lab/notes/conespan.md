# A larger transverse span in the rotating cone

Status: Proof draft

## 1. The test

Take the positively oriented boundary $\Gamma$ of a bounded Jordan
domain $\Omega$. Let $(O_z,d_z)$ be a continuous loop in
$\Omega\times S^1$ with $\operatorname{wind}(d)\ne0$. Put
$r_z=\operatorname{dist}(O_z,\Gamma)$ and $r=\min_z r_z>0$.
Choose $E=\Gamma$ or $E=\Omega$. For each $z$ keep the points
$P\in E$ satisfying
$$
       |P-O_z|>(1+\sqrt2)r_z,\qquad
       \angle(P-O_z,d_z)<\pi/8 .
$$
Let $W_z$ be the span of their projections onto $i d_z$, zero
for an empty set. Then
$$
 \boxed{\displaystyle
 W_z<\sqrt{2+\sqrt2}\,r_z\quad\text{for every }z
 \quad\Longrightarrow\quad
 \text{an inscribed square of side at least }\sqrt2\,r.}           \tag{1}
$$
The square has positive cyclic order and all four corners good
in the sense of [L297 §1](farcones.md). It suffices to require the
strict bound on each pair lying on rays with equal angular offsets
on opposite sides of $d_z$. The previous sufficient bound was
$(1+1/\sqrt2)r_z$ inclusive, about $1.707 r_z$. The new cutoff is
about $1.848 r_z$ and is strict.

## 2. Keeping the tilt and the base length together

Suppose there is no such square. Use the degree construction of
[L297 §2](farcones.md) at target angle $5\pi/4$. In coordinates
relative to the resulting $O_z$, with $e$ unit and $n=-ie$, it gives
$$
 V=pn-ae,\quad R=pn+be,\quad y=a+b,\quad
 S=V+xn,\quad Q=R+xn,\qquad x>y>0 .
$$
The base endpoints $V,R$ lie on $\Gamma$. The rays to $S,Q$ have
bisector $d_z$, and $S,Q$ belong to $E$. In the open-domain case
L297 perturbs the two distance targets while keeping both angular
equations. Its §3 shows in either case that both far points pass
the distance and cone restrictions. Indeed $p,a,b>0$, the far
distances exceed $\sqrt2 |V|+|R|$ and $\sqrt2 |R|+|V|$ respectively,
and the difference between the far dot product and the absolute
determinant is $(x-y)(x+2p)>0$.

Put $v=|V|$, $w=|R|$. The determinant and dot product at the base
angle give
$$
 py=vw/\sqrt2,\qquad ab=p^2+vw/\sqrt2,\qquad
 y^2=v^2+w^2+\sqrt2 vw .
$$
Since $v,w\ge r_z$,
$$
 \frac{1}{2p^2}=\frac{y^2}{v^2w^2}
    =\frac1{v^2}+\frac1{w^2}+\frac{\sqrt2}{vw}
    \le\frac{2+\sqrt2}{r_z^2}.
$$
Thus $p^2\ge(2-\sqrt2)r_z^2/4$ and
$ab\ge(2+\sqrt2)r_z^2/4$.

Write $c=p+x>y$ and let $\alpha$ be the tilt of $d_z$ from $n$.
As the two far vectors are $cn-ae$ and $cn+be$, the bound on the
derivative of the arctangent gives
$$
 2|\alpha|=|\arctan(b/c)-\arctan(a/c)|\le |b-a|/c .
$$
In particular $y|\sin\alpha|\le |b-a|$. The transverse separation
of this symmetric pair satisfies
$$
 |(Q-S)\cdot i d_z|=y\cos\alpha
 \ge\sqrt{y^2-(a-b)^2}=2\sqrt{ab}
 \ge\sqrt{2+\sqrt2}\,r_z .
$$
This contradicts (1).

**Why strict?** Take $a=b=1$, $p=\sqrt2-1$, $x>2$ and
$r_z=v=w$. Then $ab-p^2=py$, the tilt vanishes and the transverse
separation is exactly $2=\sqrt{2+\sqrt2}\,r_z$. This is equality
in the coordinate estimate. It makes no claim of optimality among
all square criteria on Jordan curves.

## 3. A separating example

Take the closed unit disk together with
$[0,5/2]\times[-9/10,9/10]$. The boundary is a Jordan curve.
Fix $O=0$, take $E=\Gamma$, and rotate $d$ once. The clearance
is one. The corners $(5/2,\pm9/10)$ are beyond $1+\sqrt2$ and
make angles $\arctan(9/25)<\pi/8$ with the positive horizontal
axis. Their transverse span $9/5$ exceeds the L297 cutoff for
this observer. Yet every far point has horizontal coordinate
greater than $\sqrt{(1+\sqrt2)^2-(9/10)^2}>2.23$ and at most
$2.5$. The far set has squared diameter at most
$0.27^2+1.8^2<2+\sqrt2$. Hence (1) works in every direction.
Replacing the disk by $[-1,1]^2$ gives the same comparison for
a rational polygon.

## 4. Rational polygon test

[conespan.py](../conespan.py) checks a sufficient condition for
(1) with fixed observer, $E=\Gamma$, and all directions. Run in
the lab with a rational polygon and an interior point.

~~~sh
python3 -B conespan.py examples/box.json --observer 1/2 1/2
echo '{"origin":[0,0],"xy":[[-1,-1],[1,-1],[1,-0.9],[2.5,-0.9],[2.5,0.9],[1,0.9],[1,1],[-1,1]]}' | python3 -B conespan.py - --bits 8
python3 -B -m unittest test_conespan
~~~

The checker projects the observer onto each closed edge and takes
the least squared distance. On each side of a nearest point the
distance increases toward the endpoint. Bisection keeps an **outer
cover** of each far portion, including the near bracket endpoint.
The number of bisections controls precision.

For two covering segments use observer-relative vectors $u,v$.
If one fixed sign gives $\pm\det(u,v)\ge u\cdot v$ at all four
endpoint pairs, bilinearity gives it throughout their product.
The rays then make an angle of at least $\pi/4$, so no open
cone in §1 contains both points. For all remaining pairs,
including each segment with itself, bound every projection
difference by the maximum Euclidean distance of the endpoints
by convexity. The largest such bound suffices simultaneously
for every direction. Squared comparisons with the two radical
thresholds use rational arithmetic with a sign check before
squaring. An inconclusive result can reflect the outer cover or
the projection bound. It cannot exclude a square.

[The regressions](../test_conespan.py) include the rational example,
the symmetric equality, a separate half-angle check on asymmetric
configurations, and controls for edge interiors and scaling. These
finite calculations do not check the degree argument in L297.
