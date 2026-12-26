# Three equal steps on a circle or a line

Status: Proof draft

## 1. Two settings

Let $\gamma$ be a positive period-one Jordan traversal. Assume there is no
inscribed square whose four corners are good as in [L175](fourgood.md).
Write $w=R-V$ for a base and take
$$
 S=V-e^{i\delta}w,\qquad Q=R+e^{-i\delta}w,\qquad
                   0\le\delta<\pi/2.                           \tag{1}
$$
The clock order we require is $V,S,Q,R$.
In the **different** order $S,V,R,Q$ the consecutive vectors are
$e^{i\delta}w,w,e^{-i\delta}w$. For $\delta>0$ these are three equal
steps clockwise on a circle with central angle $\delta$. Indeed a rotation
by $-\delta$ carrying $S$ to $V$ carries $V$ to $R$ and $R$ to $Q$.
For $\delta=0$ they are three equal steps on a straight line.

The following are two consequences of the same shape deformation.

* **Extreme points.** On every continuous loop of distinct ordered
  boundary pairs $(V,R)$ with nonzero first clock winding and with at
  least one endpoint extreme in the convex hull at every pair, some base
  admits (1) with $\delta>0$. All four corners are good. The negative
  degree in the loop parameter and **decreasing** $\delta$ is the winding
  times the odd rectangle integer of L175.
* **Contact arcs.** On any proper contact arc $I=[A,B]$ of nonzero
  value as in [L178](contactlift.md), there is a configuration (1) with
  all four clocks in the closed arc and $V=A$ or $R=B$, **or** there is a
  collinear configuration in the same clock order
  $S=V-\lambda w,\ Q=R+\lambda w$ with $\lambda\ge1$.
  In the second alternative the two outer spacings can exceed the middle
  one. There is no collapse in either conclusion.

In particular on a hypothetical square-free curve **at most two extreme
points** can fail to serve as one of the two middle points $V,R$ of a
circular progression (1) with this order. Otherwise use the six moves of
[L104 §1](route.md) with those three extreme points. Every base has one of
the three as an endpoint and the loop winds once.

## 2. Turn first and stretch second

With $0\le u\le1$ and $t\ge0$ set
$$
 \theta=\pi/2+u\min(t,1)\pi/2,\qquad
 \lambda=1+(1-u)t+u\max(t-1,0).
$$
Use the two targets
$$
 S=V+\lambda e^{-i\theta}w,\qquad Q=R-\lambda e^{i\theta}w.     \tag{2}
$$
At $u=0$ these are rectangles. At $u=1$ this turns the unit legs
until the shape is flat, then stretches them. For $u<1$ the shapes are
strictly convex and positive with both base angles $\theta$.
Keep the two signed-distance outputs of L198 and all four good tests.
Goodness implies the order by [L180 §1](rhombfan.md).
The parameter $t=0$ is excluded by hypothesis and $\lambda\ge t$.

For the loop assertion, the clock pairs stay in a compact band of the
open ordered chord cylinder. Thus the base length has positive minimum
and $t$ is bounded at hits. At $u=0$ homotope the loop in the cylinder
to a constant-gap loop traversed its winding number of times. This is
linear interpolation of lifted first clocks and gaps. The homotopy has
the same compactness and exclusions. L175 §5 gives the stated initial
degree, so this degree persists up to every $u<1$.

No selected hits can limit to a flat shape. At such a limit $V$ would
be strictly between $S$ and $R$, and $R$ strictly between $V$ and $Q$,
contradicting extremality at the limiting loop parameter. This reasoning
uses the hypothesis on that particular loop parameter, with no closedness
assumption on the extreme set. Thus compactness and local constancy carry
the degree to $u=1$. All hits there have $0<t<1$, so $\lambda=1$ and
$\delta=\pi-\theta$ decreases strictly. This proves the first assertion.

## 3. A fixed pair of cuts even at large angles

For the arc assertion take the endpoint path of [L185 §3](basecut.md).
The disk inequality in [L198 §3](strictpair.md) loses its uniformity when
$\theta$ tends to $\pi$. We replace that one estimate. The accumulation
and opposite-face exclusions in that proof still apply since each leg
is at least the base length.

Suppose along a sequence of ever later first cuts in the adjacent gap
case that $V=A$ and $S=Y_j$ at a selected hit, with any $u_j<1$.
Write $l_j=|Y_j-A|$. In the direct frame pointing along $AY_j$,
[L186 §2](endfan.md) gives the center $O_j$ of a common interior disk
at $(l_j/2,H_j)$ with $H_j/l_j\to\infty$. Pass to a subsequence on which
the frames converge. The directions of $AO_j$ then tend to the positive
vertical of the limiting frame. A **fixed earlier disk** in this sequence,
with center $C$ and radius $D$, can therefore be chosen so that the
argument of $C-A$ in every sufficiently late frame lies in
$(3\pi/8,5\pi/8)$.

For $\theta\le3\pi/4$ use L198 §3 with $m=1/\sqrt2$ at this end.
For larger angles goodness at $A$ gives an actual change of argument
$\theta$ on the forward subarc from $S$ to $R$ about $A$. Indeed this
subarc avoids $A$ and the lifted directions to $S,R$ differ by the
principal positive angle. It must therefore cross the ray $AC$.
But $|R-A|\le l_j\to0$, and the entire span from $A$ to $R$ shrinks by
inverse continuity and the fixed clock bound $b<a+1$. Eventually the
crossing is strictly within distance $D$ of $A$, in the open disk at
$C$. This is impossible. Reverse and reflect for the last cut.

Consequently choose both cuts once for all $u<1$. The endpoint degree
of L198 §4 applies on every parameter interval $[0,u_0]$ with $u_0<1$,
using those same cuts and the same short end margin. In particular the
base has a common positive lower length, and $t$ is uniformly bounded.
Take selected hits as $u\uparrow1$. A subsequential limit retains the
clock order since all four limiting points are distinct, even at a flat
shape. If $t$ limits to zero, the nondegenerate limit would be an
all-good square. A limit in $0<t<1$ gives (1). Otherwise $t\ge1$ in
the limit and (2) gives the claimed collinear alternative.

## 4. Limits of the tests

For a circular hit put $L=|w|$. Then both diagonals have length
$2L\cos(\delta/2)>\sqrt2 L$, and $|Q-S|=(1+2\cos\delta)L>L$.
Hence at an extreme anchor the earlier and later points of an
equal-radius pair must be separated by more than $\sqrt2 L$, with a
fourth point at precisely the required reflected position. Three
extreme points each lacking this configuration would suffice for a square.

The step size can depend on the loop or arc. The argument does not
exclude inward folds that realize the equal-radius turns, or prove
that three failing extreme points always exist.

[Signed polygon comparison](../CIRCLESTEP.md)
