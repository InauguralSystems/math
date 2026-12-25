# A polygon on which every fixed connector covers every interior observer

Status: Proof draft

## Claim

There is a simple polygon with boundary $\Gamma$ and interior $\Omega$ for which

$$
\forall z\in\Omega\quad
\forall K:[0,1]\to\mathbb C \text{ continuous with } K(0)=0,\ K(1)=1
\quad \exists\,(P,Q)\in E,\ s\in[0,1]\quad z=P+(Q-P)K(s).
$$

Here $E$ consists of **strict chords**. The ordered endpoints $P,Q$ are distinct points of $\Gamma$ and the two added corners $R=P+i(Q-P)$ and $S=Q+i(Q-P)$ lie in $\Omega$. Only the corners are tested. The base may cross the exterior.

Thus even choosing the normalized path $K$ after seeing the polygon and the observer can fail to give a miss. The same polygon has **no connected strict family approaching both ends**. It admits a continuous choice of connectors depending on the actual chord, shrinking at both ends and missing every interior observer. This distinguishes the quantifiers in [L21](../../../lemmas/topology/L21-connector-coverage.md).

![At a common observer reading the endpoint jumps by over 101 units.](Comb_join.svg)

[Inspect the two joins offline](Comb.html) · [Replay the rational controls](comb_check.py) · [Compare adaptive and fixed connectors](Connector_criterion.md)

The rational replay verifies a 75-edge polygon and an explicit square, then checks 4,008 sampled completions in 282 observer cases. These include near-wall and near-tip placements and intentionally repeated cases. The middle test uses the actual endpoint readings beyond $\pm100$ for its joins, which the same extension covers. Only the argument below addresses all observers.

## The polygon

Use the constants $h=10^{-8}$, $B=6000$, $H=10000$. At height $u\in[0,H]$ the outside walls have abscissas

$$
A(u)=h\big(B-\min(u,H-u)\big),\qquad 12-A(u).
$$

Join these walls by the horizontal floor and ceiling. Cut open triangular notches into this outline as follows, replacing the base of each triangle by its two sloping sides.

- From the floor, at each $p=1,2,\ldots,11$, use base endpoints $(p\pm hB,0)$ and tip $(p,B)$.
- From the ceiling, at each $p=0.5,1.5,\ldots,11.5$, use base endpoints $(p\pm hB,H)$ and tip $(p,H-B)$.

Every notch stays within $0.00006$ of its center line. Different centers differ by at least $0.5$, and the notches stay away from both outside walls. Hence this is a simple polygon. Its vertices are rational.

It contains an explicit inscribed square. The four points $(6\pm a,5000\pm a)$ with signs chosen independently lie on the two outer walls when $a=(6-1000h)/(1+h)$. The example addresses a proposed proof method for the square peg problem.

## A sufficient test in the observer's coordinates

For fixed $z=x+iy\in\Omega$ put

$$
W_z=\left\{\frac{z-P}{Q-P}:(P,Q)\in E\right\}.
$$

It suffices to produce a continuous function $r:\mathbb R\to\mathbb R$ with $0<r(0)<1$ and $r(t)+it\in W_z$ for every real $t$. Indeed $\Re K(s)-r(\Im K(s))$ is negative at $s=0$ and positive at $s=1$. At a zero, $K(s)\in W_z$.

The witnesses $(P,Q)$ may change discontinuously at a join. We match the **readings** there. A common physical chord at the join would be an additional requirement.

Reflect the picture horizontally or vertically as necessary to assume $x\le6$ and $y\le5000$. Under an orientation-reversing reflection, swap the ordered endpoints as well. The two added corners are then the reflected corners in reversed order. The normalized reading becomes $1-\overline w$, which preserves the graph test with $r$ replaced by $1-r$. Reflection across $y=5000$ interchanges the two notch patterns. Below, the bottom centers may therefore be either the integers or the half-integers listed above. Set $p=7$ in the integer case and $p=7.5$ in the half-integer case. Both $p$ and $p+1$ are bottom centers and $p-x\ge1$.

## A formula for witnesses on sloping walls

For a nonzero signed imaginary coordinate $t$, a desired real coordinate $r$, a sign $\sigma=\pm1$ and $k\in\{0,1\}$, take

$$
P=(p+\sigma h(B-u),u),\qquad
Q=(p+k+\sigma h(B-u-v),u+v).
$$

In this notation $u$ is a height, not a forward parameter gap. These are boundary points whenever both heights lie strictly between 0 and $B$. The base vector is $(k-\sigma hv,v)$. To realize $w=r+it$, the equations for $z=P+w(Q-P)$ are

$$
x=p+\sigma h(B-u)+(k-\sigma hv)r-vt,\qquad
y=u+vr+(k-\sigma hv)t.
$$

Solving the second equation for $u$ and substituting it into the first gives

$$
\boxed{
v=\frac{p+\sigma h(B-y+kt)+kr-x}{t(1+h^2)},\qquad
u=y-vr-kt+\sigma hvt .
}
$$

The two corners are obtained by shifting the base endpoints by $(-v,k-\sigma hv)$. We check the height and interior requirements separately for each use of this formula.

### Extending a reading to arbitrarily large imaginary coordinate

We use the following two cases with $k=0$.

1. For $1000\le y\le5000$ take either $t\ge100$ or $t\le-100$, any $|r|\le3$, and $\sigma=-\operatorname{sign}(t)$.
2. For $0<y\le1000$ take $t\le-101$, $r=2$, and $\sigma=+1$.

In both cases $0<|v|<0.08$, $|vt|<8$ and $\operatorname{sign}(v)=\operatorname{sign}(t)$. The endpoint and corner heights differ from $y$ by less than 1. For case 2 the lower edge requires an extra check. Since $v<0$ and $t<0$, the endpoint heights $u=y-2v+hvt$ and $u+v=y-v+hvt$ are positive. The added corners are higher by $-hv>0$. Thus in both cases all four heights are in $(0,B)$.

Each corner lies to the interior side of its own wall. At the new height the signed horizontal clearance from the wall, measured in direction $\sigma$, is $-\sigma v(1+h^2)>0$. Neither corner comes within $0.4$ of any other notch center or an outside wall. The side length is $|v|\sqrt{1+h^2}>0$ at every finite $t$.

## Observers in the lower part, $0<y\le1000$

Below height 4000 only the bottom notches occur. Let $a,b$ be consecutive entries in the sorted list of bottom centers augmented by $0,12$, chosen so that $z$ lies in their channel. At height $u$ the two walls of this channel are

$$
L(u)=a+h(B-u),\qquad U(u)=b-h(B-u),\qquad
\ell(u)=U(u)-L(u).
$$

For $0\le u\le1100$ take $P=(L(u),u)$ and $Q=(U(u),u)$. The width satisfies $0<\ell(u)\le1$. The channel widens strictly with height, so the two corners at height $u+\ell(u)$ are interior. The reading has

$$
r=\frac{x-L(u)}{\ell(u)},\qquad t=\frac{y-u}{\ell(u)} .
$$

Its imaginary part decreases strictly with $u$ since the derivative is $-\ell(y)/\ell(u)^2$. At $u=0$ it is $t_0=y/\ell(0)>0$, and by $u=1100$ it is at most $-100$. This gives a continuous graph on $[-100,t_0]$. At $t=0$ the actual observer lies strictly between the walls. At $t=-100$ the walls have widened further, so $r_0=r(-100)$ also lies in $(0,1)$.

For $t\ge t_0$ center a horizontal chord of length $y/t$ on the midpoint of this channel's floor segment. Its endpoints lie on the floor, its two upper corners are strictly inside the wider channel, and its reading has the desired imaginary part. This joins the preceding graph exactly. The observer's vertical projection need not lie on the floor segment.

For $-101\le t\le-100$ interpolate $r$ linearly from $r_0$ at $-100$ to $2$ at $-101$. Use the sloping-wall formula with $k=1$, $\sigma=+1$, and put $T=-t$. In particular

$$
v=-\frac{p+h(B-y-T)+r-x}{T(1+h^2)},\qquad
u=y-vr+T(1-hv).
$$

Here $100\le T\le101$ and $0<r\le2$, giving $-0.10<v<-0.009$. Both endpoint heights are within 1 of $y+T$, so all heights lie in $(0,1200)$. The added corners move right by $-v$ and up by $1-hv$. Their clearance from the corresponding right sides of the two notches is $-v+h(1-hv)>0$, and the next notch is farther away than this displacement. Thus these chords are strict.

For $t\le-101$ keep $r=2$ and use case 2 of the extension above. This completes the graph even for observers arbitrarily close to the floor or the sloping walls.

## Observers in the middle, $1000\le y\le5000$

Take $u$ from $y-800$ to $y+800$ and use

$$
P=(A(u),u),\qquad Q=(p+h(B-u+0.1),u-0.1).
$$

Write $D=p+h(B-u+0.1)-A(u)$, so $6.99<D<7.51$ and $Q-P=(D,-0.1)$. The endpoints have heights in $[199.9,5800]$. The added corners move right by $0.1$ and up by $D$. The first corner lies in the strip near $x=0.1$, and the other near $x=p+0.1$. These strips are inside the outline and clear of all bottom and top notches. Thus both are interior, including at heights where the two notch patterns overlap.

Put $X=x-A(u)$. The reading is given by

$$
t=\frac{(y-u)D+0.1X}{D^2+0.01},\qquad
r=\frac{XD-0.1(y-u)}{D^2+0.01}.
$$

The endpoint values of $t$ exceed 100 and fall below $-100$, respectively. Indeed $|t|\ge(800-0.6/6.99)/(7.51+0.01/6.99)>106$ there, and $|r|<3$ throughout. For monotonicity, on each linear piece $|D'|\le 2h$ and $|X'|\le h$. The numerator of $t$ has derivative less than $-6.98$ and absolute value below 6100. The denominator exceeds 48 and its derivative has magnitude below $31h$. Hence $t$ decreases strictly, also across the continuous join of the pieces. Restricting to $-100\le t\le100$ gives a continuous graph.

At $t=0$ one has $u-y=0.1X/D$. Since $x>A(y)$ and $A$ is $h$-Lipschitz,

$$
X\ge x-A(y)-0.1h|X|/D .
$$

This forces $X>0$. Thus $r(0)=X/D$ lies in $(0,1)$ since $X\le6$. Extend the graph at both ends by holding the corresponding real coordinate fixed and using case 1 of the sloping-wall extension. The claim now follows for every interior observer.

## Why the physical chords still cannot traverse

The following argument applies to any simple polygon. Parametrize it counterclockwise. For each strict chord let $k_R,k_S$ be the windings of the forward boundary arc closed by the reversed straight base about $R,S$. By [L14](../../../lemmas/topology/L14-complementary-winding.md) these are locally constant integers on $E$.

Each point of a polygon has a chart in which the oriented boundary is a graph moving right with interior above it. At a vertex choose an axis on which both incident directed edges have positive projection. For any sequence of gaps tending to 0 or 1, pass to a subsequence where the short arc and both added corners lie within one such chart. This follows from compactness and collapse of the base length.

- Near gap 0 the short arc is forward. The upward ray from each added corner misses the graph because the corner is interior, and misses the base because the added corner lies above its supporting line. Thus both integers are zero.
- Near gap 1 the short arc is complementary. If both integers were zero, both complementary windings would be one. The convex hull of the short graph would then contain both added corners. Its horizontal width is the horizontal separation of $P,Q$, exactly the separation of $R,S$. Each horizontal extreme of the hull consists of a single graph endpoint. Consequently the added corners would coincide with the endpoints, impossible.

The subsequence argument rules out exceptions arbitrarily close to either end. The bit recording whether $(k_R,k_S)=(0,0)$ therefore separates the ends. No connected strict family approaches both.

An explicit **adaptive** connector on $E$ takes the forward boundary arc for $(0,0)$ and the reversed complementary arc otherwise, each parametrized over $[0,1]$ at constant parameter speed. The choice is locally constant, the chosen arcs depend continuously on the ordered endpoints, and uniform continuity makes the diameters shrink at both ends. Every such connector misses the entire interior.

Thus the obstruction is specific to using one normalized shape on all strict chords. It leaves open the corresponding adaptive construction for arbitrary Jordan curves. The proof uses exact inequalities and has no sampling assumption. It awaits independent review.
