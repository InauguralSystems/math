# Positive circular steps at every small diameter and enclosing radius

Status: Proof draft

## 1. What the span forces

Assume a positive period-one Jordan traversal $\gamma$ has no inscribed
square all of whose corners are good as in [L175](fourgood.md).
Take a proper arc $I$ between contacts with interior disks, with
$\mu(I)\ne0$ as in [L179](arcflux.md). Write
$$
 K=K(p,g)=\gamma([p,p+g]),\quad V=\gamma(p),\quad R=\gamma(p+g),
 \qquad w=R-V,\quad L=|w|,\quad 0<g<1.
$$

Choose **either** the diameter of $K$ **or** the radius of the
smallest closed disk containing $K$. For every sufficiently small
prescribed value $d>0$ of the chosen quantity there are four
all-good points in clock order $V,S,Q,R$ with $S\in I^\circ$ and
$$
 S=V-e^{i\delta}w,\qquad Q=R+e^{-i\delta}w,\qquad
                  0<\delta<\pi/2 .                              \tag{1}
$$
For the diameter prescription a diameter pair of $K$ uses $V$ or
$R$. For the radius prescription $V$ or $R$ lies on the smallest
enclosing circle. The circle through the four vertices satisfies
$$
                          \rho=\frac{L}{2\sin(\delta/2)}\le d .   \tag{2}
$$
Thus in the order $S,V,R,Q$ we obtain three equal clockwise steps.
The sign is strict at **every** prescribed value, including values
at which the size of a span can stay constant under small changes
of its endpoints.

More generally, at the same prescribed size there is a compact
connected family of all-good configurations
$$
 S=V-\lambda e^{i\delta}w,\qquad Q=R+\lambda e^{-i\delta}w,\qquad
             0<\delta\le\pi/2,\qquad\lambda\ge1                  \tag{3}
$$
with the stated endpoint property and circumradius at most $d$.
It meets both (1) and the elongated rectangles $\delta=\pi/2$,
$\lambda>1$.

In particular one point $X_*$ works in every neighborhood. Use the
shrinking odd gaps of [L183](capchain.md). Given a neighborhood choose
one such gap inside it, then take $d$ small enough that the whole
span meeting that gap stays in the neighborhood. Its diameter is at
most $2d$ in either prescription. This strengthens the diameter
conclusion of [L201](stepgap.md) and only needs exclusion of all-good
squares.

## 2. Why an endpoint is on the circle

Let $D(p,g)$ denote either chosen size. It is continuous since
the compact spans vary continuously in Hausdorff distance and an
$\epsilon$-enlargement increases the two sizes by at most $2\epsilon$
and $\epsilon$ respectively. Discard for now the countable set of
values taken by $D$ on intervals with two rational endpoints in a
lift of the clock.

At every remaining value the stated endpoint property holds for
**every** span. For the diameter, if both points realizing the
maximum were interior, a smaller rational interval containing them
would have the same diameter. For the radius, suppose both endpoints
are strictly inside a minimizing disk. The contacts on its circle are
then compactly inside the span. Choose a smaller rational interval
containing all of them in its interior. It still needs the full
radius. Indeed if a smaller disk covered that interval, interpolate
the centers and radii a small positive amount toward this new disk.
Convexity of the norm covers the smaller interval throughout, and
the compact omitted end pieces have strict slack initially. This
would decrease the radius for the entire span.

In either case there is a closed disk of radius $d$ containing $K$
and touching it at $V$ or $R$. For a diameter take the center at
the opposite point of the realizing pair. Consequently no flat
shape in (3) with $\delta=0$ is possible. Each base vertex would be
strictly between two other points of this strictly convex disk.

For a quantitative bound suppose the disk touches at $V$. Normalize
to $V=0,R=1$ by a direct similarity. Put
$a=\lambda\cos\delta,\ b=\lambda\sin\delta$. Then
$S=(-a,-b)$ and $Q=(1+a,-b)$. The center $(x,y)$ of the containing
disk satisfies
$$
             x\ge1/2,\qquad -ax-by\ge\lambda^2/2
$$
by comparing distances to $R,S$ with distance to $V$. Thus
$y\le-(\lambda^2+a)/(2b)$. Equality in both inequalities gives
exactly the common circumcenter, including $Q$ by symmetry.
Its norm is at most the norm $d/L$ of the given center.
Reflection exchanges the two ends. This proves the bound on (3)
and its specialization (2).

## 3. Prescribing the size during the deformation

Choose $0<g_0<1/2$ so every span through gap $g_0$ has diameter
less than both endpoint disk radii of $I$. On the strictly convex
all-good selection in (3), $S$ cannot equal either contact for these
gaps. Indeed [L180 §3](rhombfan.md) would put $S$ strictly inside
the disk of diameter $VR$, whereas $|S-V|\ge L$.

Take $0<d<\min_p D(p,g_0)$ outside the countable set of §2. Use
the signed distance $f$ positive inside. In coordinates $(p,t,g)$
count the zeros of
$$
                 (f(S),f(Q),d-D(p,g))                            \tag{4}
$$
with $S\in I^\circ$, all corners good and in the stated order.
At first take rectangles $\lambda=1+t$, $\delta=\pi/2$, $t>0$.
Truncate the gap below at $\epsilon>0$ so small that $D<d$ there.
Homotoping the last output to $(\epsilon+g_0)/2-g$ preserves the
strict end signs. On this compact gap band the positive minimum of
$L$ bounds $t$ at hits by size. The face $t=0$ is clear by square
exclusion. Eliminating the decreasing last output gives the negative
two-dimensional degree of [L179 §2](arcflux.md), hence $\mu(I)$.

Now use the deformation of [L200 §2](circlestep.md), with $0\le u\le1$,
$$
 \delta=\frac{\pi}{2}(1-u\min(t,1)),\qquad
 \lambda=1+(1-u)t+u\max(t-1,0).
$$
Keep the size output exact. There is a common upper truncation since
$\lambda\ge t$. At a possible flat limit the distinct positions retain
their clock order by injectivity and compactness. Thus they belong to
$K$ and §2 excludes that limit. The remaining shapes are strictly
convex with locally constant good labels on the hits. The contact
and square exclusions remain in force. The resulting compact zero
selection therefore has degree $\mu(I)$ throughout the deformation.

One compact connected component meets every $u$. Otherwise each
component has a relatively clopen neighborhood missing a fiber by
compactness and the characterization of components as intersections
of clopen neighborhoods. A finite disjoint clopen refinement splits
the degree into constant contributions each zero on some fiber.
This contradicts $\mu(I)\ne0$. At $u=0$ we have an elongated rectangle
and at $u=1$ only $0<t<1$ is possible, giving (1).

## 4. Restoring every exceptional value

Take any $d$ in the same open range and approach it by admissible
$d_j$. For large $j$ the truncations can be chosen in common. The
families of §3 have a subsequential Hausdorff limit in this compact
parameter domain. The limit is connected and meets both parameter
ends. Indeed any separation of the limit would give disjoint open
neighborhoods meeting and covering every sufficiently late member.

The endpoint property is closed. For a diameter take a subsequence
of realizing pairs with one fixed endpoint choice. For a radius
take a subsequence of bounded centers and use continuity of $D$.
Consequently the exclusion of flat shapes in §2 holds on the limit
itself, even though other spans at $d$ may have both endpoints
strictly inside their smallest enclosing disk. Square and contact
exclusion, order and goodness persist as in §3. This proves §1.

The inequality $L\le 2d\sin(\delta/2)$ puts a cost on very small
turns. They require a span large compared with the base. No uniform
lower bound for $L/d$ on the shrinking families is proved here.
