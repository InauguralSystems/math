# Three equal steps at every small scale near one point

Status: Proof draft

## 1. Statement

Assume a positive Jordan traversal $\gamma$ of period one inscribes
**no square in any order**. On every loop of distinct ordered chords
of nonzero first clock winding, **some** chord $V,R$ on the loop
admits points on the curve in clock order $V,S,Q,R$ with
$$
 w=R-V,\quad S=V-e^{i\delta}w,\quad Q=R+e^{-i\delta}w,\qquad
               -\pi/2<\delta<\pi/2 .                            \tag{1}
$$
In the order $S,V,R,Q$ these are three consecutive equal steps around
a circle in either direction or three equal steps along a line.
In particular
$$
 |SV|=|VR|=|RQ|=L,\quad |SQ|=(1+2\cos\delta)L>L,\quad
 |SR|=|VQ|=2\cos(\delta/2)L>\sqrt2 L .
$$

There is **one boundary point** such that in each of its neighborhoods
these configurations occur at every sufficiently small prescribed

* positive forward clock span from $V$ to $R$,
* length $L>0$, or
* diameter of the forward arc from $V$ to $R$.

These prescriptions are separate. The straight alternative has **all**
spacings equal, in contrast to the contact-arc conclusion of
[L200](circlestep.md). Here we do not require the base to be anchored.
The point can be chosen as in L183 by [L204](stepbalance.md).

## 2. A degree continued through the straight configuration

Use the degree of the two signed distances of $S,Q$ in the loop
coordinate followed by $-\delta$, with a minus sign as in L200. Impose
the clock order and continue the lifted angle tests as follows.

In the model with $V=0,R=1$ at each vertex take the three directions to
the other vertices. At $\delta=\pi/2$ choose their lifts in the closed
right angle of the square. Continue the lifts over the whole closed
interval $[-\pi/2,\pi/2]$. Require that the differences agree exactly
with those obtained by lifting through the Jordan disk punctured at
that vertex. All comparisons are between differences, so the rotation
of the base does not matter. At zeros these tests are locally constant
since the differences of the two readings are continuous multiples of
$2\pi$, using a disk chart as in [L175](fourgood.md). All four points
stay distinct, including at zero angle. In particular we keep the
following real readings:
$$
 \angle SVR=\angle VRQ=\pi-\delta,\qquad
 \Delta_{R\to V}\arg(\gamma-S)=
 \Delta_{R\to V}\arg(\gamma-Q)=\delta/2 .                         \tag{2}
$$
The angles on the left go from the first ray to the second about the
middle vertex. The increments on the right use the complementary arc.
For example $V-S=e^{i\delta}w$ and $R-S=(1+e^{i\delta})w$.
For $\delta>0$ these tests on all direction differences are precisely
goodness by strict convexity and continuous lifting from the square.

Both parameter ends give squares, one with reversed orientation.
Square exclusion clears both ends. A homotopy of loops in the open
chord cylinder has a uniform positive lower base length by compactness.
Thus neither an order change nor an angle label change is possible in
the selected zeros, and the degree is invariant. The straight case is an
interior parameter value of this calculation.

Use three extreme points and homotope the loop to the corresponding
[L104](route.md) loop traversed its signed winding number of times.
Such points exist because the compact planar convex hull has interior,
and its extreme points belong to the compact trace. At the marked loop
one base vertex is always extreme. A supporting half-plane there gives
a direction lift of range at most $\pi$, excluding negative $\delta$ by
(2). At zero, each base vertex lies strictly between two other points,
excluding extremality. Hence the degree is exactly the degree of L200,
the winding number times the odd integer of L175. This proves the loop
claim, including the fixed-span case $V=\gamma(p),R=\gamma(p+g)$.

## 3. Cutting the count at a contact

Take a point $X$ touched by an open interior disk of radius $r$ centered
at $O$. At selected hits whose forward arc has diameter less than $r$,
neither $S$ nor $Q$ can equal $X$. To see this, suppose $S=X$.
The complementary arc misses the entire segment $XO$. Its change of
argument about $X$ is $\delta/2<\pi$ by (2). About $O$ it is greater
than $\pi$ since the forward arc lies in the open ball $B(X,r)$ on
one side of a line through $O$, and the full turn is $2\pi$.
At an intermediate point $Z$ the change is exactly $\pi$, so $Z$ is on
the open segment $VR$. The disk makes $X$ nearest to $Z$. But
$$
 |X-Z|\ge |X-V|-|V-Z|=|R-Z|.
$$
Equality here requires $Z$ between $V$ and $X$. Then $X$ lies on the
ray from $V$ through $R$ at distance $L$, giving $X=R$, impossible.
For $Q=X$ interchange the two ends. This is the contact argument of
[L180 §3](rhombfan.md) with a signed reading, including the flat case.

For a proper arc $I$ between contacts choose $0<g_0<1/2$ so every
forward span up to $g_0$ has diameter less than both contact radii.
At a fixed span $0<g\le g_0$ restrict the degree of §2 to $S\in I^\circ$
and call the result $\nu(I)$. This is independent of the span by
homotopy on compact positive bands. The cut is legitimate even without
isolated hits, by compactness and exclusion of its two endpoints.
Taking a common small span shows finite additivity over subdivisions
at contacts, with the odd total of §2. This proof does not identify
$\nu$ with the rectangle integer $\mu$.

Contacts are dense. Approach any boundary point by interior points and
choose a nearest boundary point to each. Thus there are nested finite
partitions at contacts with clock mesh tending to zero. Repeatedly
choose an odd closed subarc of the previously chosen odd arc. There is
one point in their intersection. In any neighborhood choose such an arc
contained in the neighborhood, and decrease $g_0$ so that every forward
span up to $g_0$ meeting it stays in the neighborhood. This gives the
span assertion.

## 4. Prescribing dimensions

On the preceding arc take $D(p,g)$ equal to either $|w|$ or the diameter
of the forward arc. Both are continuous and tend uniformly to zero as
$g\downarrow0$. Pick any $0<d<\min_p D(p,g_0)$. Append the output
$d-D(p,g)$ and variable $g$ on a truncated band $[\epsilon,g_0]$
with $D<d$ on the lower face. Keep the same selection. Homotope this
last output to $(g_0+\epsilon)/2-g$ preserving its strict end signs.
The two-output selection stays away from the cuts and angular ends.
Eliminating the new coordinate gives the negative of the ordinary
two-output degree, precisely $\nu(I)$. This proves existence at $d$.

In particular, at this point no neighborhood can be a graph in any
direction. Strictly increasing projections on a graph would put $SQ$
strictly inside the projected span of $VR$, whereas (1) gives
$Q-S=(1+2\cos\delta)w$. The excess can tend to zero with the scale.
An obstruction to all the equal-step returns on general folded arcs
remains open.

[Exact signed checks including flat intervals](../STEPGAP.md)
