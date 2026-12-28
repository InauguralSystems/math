# A299 · Closest bridges and the return from an L70 spiral

Status: Proof draft

Based on the supplied draft `L70_Two_Arms.md`, 28 December 2026.
The bridge test concerns a **fixed** pair of arms. The controls below
choose the return arm and explain why that freedom matters.

## 1. Exactly one new vertex

Suppose a Jordan loop $\gamma$ has no square of positive side in any
order and is locally rectifiable off $p=\gamma(0)$. Use a positive
traversal of period one and fix $0<a<1/4$. Trim the two arms to
$$
 L=\gamma([-a,-u]),\qquad R=\gamma([v,a]),\qquad 0<u,v<a .
$$
Choose **any** minimizing pair $A\in L$, $B\in R$ for their distance
$D>0$. Keep the part of $L$ ending at $A$ and the part of $R$
starting at $B$. Replace the entire intervening arc through $p$ by
the segment $AB$.

As $u,v\to0$ independently, $D\to0$ by comparison with the two cut
points. Any common limit of $A,B$ belongs to the intersection of
the original closed arms, namely $\{p\}$. The open segment misses
$L\cup R$ by minimality and eventually misses the rest of the loop
by compact separation. Thus the new loop is simple and rectifiable.
This gives convergence of traversals on assigning the segment the
discarded parameter interval, which shrinks to zero by injectivity.

The [rectifiable square theorem of Asano and Ike](https://arxiv.org/abs/2412.21057v5)
already gives a square on this replacement loop.
Every such square uses an open-segment point,
since otherwise all four vertices are old. Every such square shrinks
to $p$ as the cuts deepen. Indeed a subsequence with side bounded
below would yield a square on the original loop by compactness.
Consequently all old vertices are on the two **retained** portions
of the arms for all sufficiently small $u,v$.

At most two vertices lie in the open segment. In coordinates with
$A=(0,0)$, $B=(D,0)$, suppose two have abscissas $0<x<y<D$.

* If they are opposite, the other two have squared distances
  $(x^2+y^2)/2$ from $A$ and $((D-x)^2+(D-y)^2)/2$ from $B$.
  Both distances are less than $D$. Neither arm can contain either
  vertex.
* If they are adjacent, the other two have coordinates
  $(x,\pm(y-x))$ and $(y,\pm(y-x))$ with the same sign. The first
  has squared distance $x^2+(y-x)^2<y^2<D^2$ from $A$, so belongs
  to $L$. The second belongs to $R$ by reflection. Their mutual
  distance $y-x<D$ contradicts minimality.

Thus exactly one vertex is in the open bridge. The endpoints count
as old. This argument imposes no traversal order on the three old
points.

## 2. Testing the retained triples

On the new arc from $\gamma(-a)$ to $\gamma(a)$ take a real
primitive $F$ of $\lambda=(x\,dy-y\,dx)/2$. For a square with
vertices $X,Y,Z,W$ in geometric order and $W$ in the open bridge,
put
$$
 \Phi=F(Y)-F(X)+F(W)-F(Z),\qquad W=X+Z-Y .
$$
Write $M$ for the supremum of $|\Phi|$ over these squares, zero if
there are none. With $h=\sigma\mathcal A/128$ as in
[L212](localdefect.md), where $\mathcal A$ is the original enclosed
area, one has
$$
                    \liminf_{u,v\to0} M\ge16h .                 \tag{1}
$$
This is the [calm-tail test](calmtails.md) with a straight tail.
The closed disks centered at $p$ through the farther endpoint
contain the bridges and shrink to $p$. The trimmed arcs agree with
the original on each compact subinterval off the tip. By §1 all
squares are counted by $M$. Thus the lower bound of L327 applies
to every sequence of cuts and every choice of minimizing pair.
In particular every sufficiently deep bridge has a square with
$|\Phi|>8h$.

One can also keep the period information. Write $\mathcal A'$ for
the replacement loop's enclosed area. For every sequence of these
cuts there are squares on all sufficiently late replacement loops
with
$$
              \operatorname{dist}(\Phi,\mathcal A'\mathbb Z)
                       \longrightarrow\sigma\mathcal A>0.        \tag{2}
$$
To see this, apply [L209](squarephase.md) to simple polygonal
approximations of the **whole** replacement loops. The original trace
is null by local rectifiability and a single exceptional point.
The replacement areas converge to $\mathcal A$ by convergence of
winding off that trace. For each fixed replacement use the
approximation argument of L212 §5 on the full loop, keeping the
period as the integral over a lap. Take fine closed secant walks
in general position, converging as traversals with uniformly bounded
length.
At each self-intersection delete the shorter parameter interval
between the coincident points, retaining the complementary closed
walk with a pause. All such deleted intervals, including merged
ones, have uniformly vanishing parameter span. Indeed their
endpoints are coincident on the initial walk, so by inverse
continuity the shorter circular span is uniformly small. A merged
pause has span at most the new shorter interval plus two previous
small spans, and its endpoints still coincide, so by induction it
too has small span. Split the finitely many edges at crossings
before deleting. Each deletion reduces the number of surviving
edges. The resulting simple polygon still converges uniformly after
removing the pauses by an arbitrarily close reparametrization.
The same integration by parts as in L212 gives uniform primitive
convergence.

If (2) failed on a subsequence with a fixed positive tolerance,
choose one polygon per loop with position error tending to zero
and still missing half that tolerance. This choice follows by
compactness on each fixed loop, using phase distance
modulo the converging periods. Collapsed limits have zero phase
distance even across the traversal seam. Take the tolerance
smaller than $\sigma\mathcal A/2$. L209 contradicts this choice.
The phase of a square on the new loop can be read on the local arc
by §1, since changing the start of integration only changes the
sum by an integer number of periods.

A single sequence of closest bridges missing every such completion
would suffice to contradict square exclusion. Even vanishing
alternating sums suffice. [L217](tipcircle.md) allows the three
old points anywhere on the original loop, including discarded
pieces. Conversely its crosscuts must avoid the whole original
trace in their interiors. A closest bridge need only avoid what
is kept.

## 3. A square-free return for the exact L70 spiral

We now choose the return, for a control. Put $T=2\pi N$ for an
integer $N\ge1$, $d(t)=\exp(-10e^t)$ and $r(t)=1+d(t)$. Use
$$
 V(t)=r(t)e^{it}\quad(0\le t\le T),\qquad
 U(t)=r(t-2)e^{it}\quad(\pi\le t\le T).
$$
Follow $V$ forward, join its endpoint radially outward to $U(T)$,
then follow $U$ backward. Include the two exterior real rays at
the free ends. The first spiral is [L69](lacunary.md) with
$M=10,k=1$, as in [L70](attachment.md). For $2\pi\le t\le T$,
$$
                r(t)<|U(t)|<r(t-2\pi).
$$
The whole radial join is strictly inside radius $r(T-2\pi)$.
These inequalities place the return between the incoming turns.

**Changing the constants in L72.** This reverses the traversal
in [L72 §§1–5](interleaved.md) with its common function replaced
by $f(s)=d(s-2)$. Here are the estimates needed to reuse that
argument. Give $U,V$ the respective auxiliary parameters $t,t+2$.
The height of a spiral point above radius one is then $f(s)$, with
$f(b)=f(a)^{\exp(b-a)}$. Angular coincidence cannot cancel the
shift of 2. Earlier turns miss the join. The spiral abscissas are
between the two exterior ends, since any height exceeding $f(\pi)$
can occur only on $V$ at $t<\pi-2<\pi/2$. Thus the path is simple.

Put $h_0=f(2)=e^{-10}<1/20000$. The absolute ordinates are less
than $1+h_0/2$. Indeed on $V$ before time $1/2$ they are below
$0.51$, and subsequently $f(2+1/2)<h_0/2$. This latter height
bound also holds on $U$. As in L72 §2 these ordinate and abscissa
bounds exclude two vertices on the rays. For a putative square let
$H$ be its maximum radial height, $m$ its center and $\rho$ its
circumradius. Equality of the sums of squared radii on the two
diagonals gives $0<H\le3h_0$. The bounds
$|m|^2+\rho^2\ge1$ and $4|m|\rho\le3\sqrt2 H$ give
$|m|\le2H$ or $\rho\le2H$.

**Large squares.** In the first case the angular separations
differ from nonzero quarter-turn multiples modulo $2\pi$ by
at most $2\arcsin(2H)\le2\pi H<0.01$. The parameter gap in
L72 §3 exceeds $0.4$ since $2-\pi/2-0.01>0.4$. With a ray
vertex, its neighbors have heights at most the starting height
of that ray raised to $1.4$. Otherwise the earliest spiral
parameter gives the highest vertex and all others have height
at most $H^{1.4}$. This includes a join vertex because its
neighbor near angle $\pi/2$ has parameter at most
$T-3\pi/2+2+0.01<T-0.4$. In either case the two neighbors'
combined excess in squared radius is too small. For the relevant
height $h\le H$, one has $6h^{1.4}<2h$ since $3^5 H^2<1$.

**Small squares off the terminal join.** Here $7H<0.0011$.
Use the leading group of L72 §4, counting a right or left ray
vertex with parameter $2$ or $\pi$ respectively. Apart from the
terminal case below, all vertices outside this group have height
at most $H^6$, since the parameter gap is at least $1.9$ and
$e^{1.9}>6$. The grouping proof uses only the shift and the
angular bound $7H$. For $s\ge2$ one has
$|f'(s)|\le10e^{-10}<0.0005$. In tangential coordinates on the
leading piece the abscissa derivative exceeds $0.99$ and the
ordinate derivative has magnitude below $0.005$. Thus the
exclusion of three leading points in L72 §4 applies, including
the ray-plus-two case. A single leading point contradicts the
diagonal identity. The two leading points are adjacent and
differ in height by at most $3H^6$. Their angular separation
$u$ is at least $H/5$, since
$$
       3H^6+(1+H)H/5<(H-H^6)/\sqrt2
$$
and the right side bounds the side length from below by comparison
with a nonleading vertex. Writing $s$ for the least parameter,
the later height is $f(s+u)\ge H/2$. Even if the earlier point
is on a ray, the actual difference is at least
$$
       f(s)-f(s+u)\ge f(s)(1-e^{-u})\ge Hu/4>3H^6 .
$$
Here $10e^{s-2}\ge10$. This excludes the small square.

**Terminal case.** A join point occurs, no exterior ray is used,
and every spiral time satisfies $t>T-0.01$. Put $k=f(T)$ and
$L=-\log k=10e^{T-2}>500$. As in L72 §5,
$$
       H\le k^{0.98},\qquad
       H\le k\exp(7Lk^{0.98})\le2k .
$$
Indeed $Lk^{0.98}\le6/(0.98^3\cdot500^2)$ and fourteen times
this bound is below $1/2$. On $0\le u\le14k$ the upper height
$f(T-u)$ lies in $[k,2k]$ and the lower height $f(T+2-u)$ is at
most $k^6$. Their derivatives in $u$ are bounded below by $kL/2$
on the upper branch and above by $6Lk^6$ on the lower branch.
The derivative bounds for the tangential graph coordinates hold
as before. In particular $0.99L/2-15>10(1.01)$ and
$6Lk^5<0.99$. Hence upper chord slopes lie in $(10k,0.01)$
and lower slopes in $(-0.01,k)$. Two join points would require
a second vertical side with both heights at most $k$. With one
join point a pair on the upper branch translates away from the
join, while a pair on the lower branch cannot supply the required
rise on the upper branch. These are exactly the contradictions
of L72 §5. This proves square exclusion including the rays.

## 4. Leaving a tangent and nesting the pairs

Fix $N$. Let $a=V(T)$ and let $\tau$ be its forward unit tangent.
Choose $b>0$ smaller than the radial join length. Replace its
initial segment $[a,a+b]$ by
$$
                 a\longrightarrow a+b^2\tau\longrightarrow a+b.
$$
For sufficiently small $b$ the change lies strictly inside
radius $|U(T)|$. The threshold may depend on $N$.

Near $a$ the end of $V$ and the new tangent step have forward
chords within $10^\circ$ of upward. The sloping segment and
remaining radial join have forward chords within $10^\circ$
of rightward. Both groups increase strictly in projection onto
$x+y$. Three square vertices in either group would require
perpendicular chords. Two in each would give chords with disjoint
projection intervals that cannot be parallel. These can be neither
opposite sides nor intersecting diagonals. A shared endpoint can be
assigned to either group.

Any new intersection or square must use the changed portion.
If failures occurred for $b\downarrow0$, simplicity of the original
arc would localize an intersection to the neighborhood just treated.
A square of positive limiting side would contradict §3, and a
collapsing square would lie in the same neighborhood. Compactness
suffices here even with the rays. All ordinates are below two in
absolute value, a square has equal horizontal and vertical spans,
and the changed portion approaches $a$. Truncating both rays at
$|x|=6$ suffices.

**Choosing the return.** Start with a segment and an interior point
$p_1$. For the closed version take the triangle of
[L73 §5](nowhere.md) with vertices $(-2,0),(2,0),(0,1)$, using the
base midpoint as $p_1$. Its only square has vertices
$(\pm2/5,0),(\pm2/5,4/5)$. Keep the changes in a short base
interval's neighborhood disjoint from those vertices. The modified
base interval gives the same open example with its endpoints included.

At stage $n$ let $p_n$ lie inside a straight piece $E$ of the current
compact arc or loop $K$. Put $K_0=K\setminus\operatorname{relint}E$,
where only the open segment in its supporting line is removed. The
compact completion set
$$
 \mathcal T=\{A+C-B:\ A,B,C\in K,\ C-B=i(B-A),\
                       \{A,B,C\}\cap K_0\ne\varnothing\}
$$
misses $p_n$, since $p_n\notin K_0$ and it is no square vertex.
Take
$$
  0<\eta_n<\min\{\operatorname{dist}(p_n,\mathcal T),
                  \operatorname{dist}(p_n,K_0)/5\}.
$$
Include the clearance bounds of [L70 §1](attachment.md) for the
incoming prefix of the patch ending at $p_n$. Impose
$\eta_n<\eta_{n-1}/4$ after the first step.

Let $e$ be the backward unit vector along $E$. Install the bent pair
by the direct similarity
$$
                    w\longmapsto p_n+\lambda_n e(w-V(0)).
$$
Its entrance is $p_n$ and its exit is farther along $E$. Delete just
the intervening interval. Choose $0<\lambda_n<\eta_n/6$ first, so the
slot fits, then take $N_n\lambda_n^2\ge n$ for an integer $N_n$,
and finally the permitted bend. The compact change fits inside
$B(p_n,\eta_n/2)$ because every point of the pair is within three
units of $V(0)$. Take $p_{n+1}$ at the midpoint of the tangent step
and that step as the next $E$. Thus the incoming prefix uses the
exact spiral followed by a short tangent as in L70. The unused half
accommodates the next exit.

The two rays protect the changed straight piece. A new square
reaching $K_0$ with only one new vertex would place that vertex in
$\mathcal T$. With two or more new vertices its diameter is less
than $2\sqrt2\,\eta_n$, too small to reach $K_0$. All old square
vertices stay fixed by the same completion test. This is the argument
of L73 §1, which only needs compactness and the straight piece.

Use nested parameter slots of geometrically shrinking lengths.
All future changes starting at stage $n$ stay in $B(p_n,\eta_n)$.
Uniform convergence gives a limiting tip $p$ at a single parameter.
Every other fixed parameter eventually lies in an unchanged part of
$K_0$. The distance bound separates that point from $p$. Two such
fixed parameters retain distinct images. A square using $p$ would
have its other three vertices fixed in $K_0$ at a sufficiently late
stage, putting $p\in\mathcal T$ there. A square avoiding $p$ already
occurs at a finite stage. Thus the open construction is square-free,
and in the closed construction exactly the original square survives.
Both versions are locally rectifiable off the tip. The construction
retains corners at the joins and makes no smoothness claim there.

## 5. Two admissible sequences on the same patch

Use the square-free compact patch of §4. For every fixed threshold
$h>0$ in L212 the marked set consists of the tip parameter alone.
The incoming spirals give chord-closed signed areas greater than
$\pi N_n\lambda_n^2\ge\pi n$ arbitrarily near $p$. The returning
spirals likewise have unbounded absolute increments, since they
sweep $T-\pi$ radians at normalized radius above one and their chord
lies on the real axis in stage coordinates. Every other parameter has
a finite-length neighborhood.

**A calm sequence.** Keep the first $n$ pairs and leave the final
tangent intact. This gives a simple rectifiable square-free
truncation. It is a tail replacement, since all subsequent slots
lie inside a shrinking neighborhood of $p$. These truncations give
the hypothesis of [L212 §5](localdefect.md) on the patch.

At each fixed stage, sufficiently fine polygonal interpolations
retaining every join are simple and square-free by
[L73 §2](nowhere.md). In brief, secants on one smooth piece lie
locally in a narrow double cone. At joins the two rays pointing
away from the join have distinct directions. Their separated cones
give simplicity locally. A limiting positive square is excluded by
compactness. A sequence collapsing across a join, scaled by its
diameter about the join, stays bounded by cone separation. A limit
would give a unit-diameter square on two rays. Noncollinear rays
would need two points each, impossible for parallel sides and for
diagonals crossing in their interiors. Collinear rays also fail.
Take position errors below $1/n$.

**Shrinking squares with large alternating sums.** Start again
with the same rectifiable truncations before interpolation. In the
$n$th pair put $\ell=\lambda_n$, $N=N_n$ and $M=\lfloor(N-3)/5\rfloor$.
For large $n$ mark the following points by their actual angle $t$.

| Point | Spiral | $t/\pi$ |
|---|---|---|
| $P$ | $V$ | $2M+1/4$ |
| $Q$ | $V$ | $6M+3/4$ |
| $R$ | $U$ | $10M+5/4$ |
| $S$ | $U$ | $8M+7/4$ |

They occur in the order $P,Q,R,S$ because $U$ runs backward.
Their directions are consecutive quarter turns modulo $2\pi$.
The arguments of $d$ given by $t$ on $V$ and $t-2$ on $U$ tend to
infinity and lie in $(0,T-2\pi)$ for all large $n$. Thus the
normalized radii $\rho_j$ are in $(r(T-2\pi),r(0))$ and tend to
one.

Choose $R_*$ between their minimum and maximum. Independent
pointwise radial changes might destroy simplicity across the tiny
gaps. Instead take four smooth angular cutoffs $\beta_j$ in $[0,1]$
with disjoint supports, each equal to one at the corresponding
direction. Let $\chi$ be a smooth cutoff in $[0,1]$ supported
inside the same open radial interval and one on the closed interval
spanning all four radii. In stage coordinates apply the time-one
flow on the plane of
$$
 \dot\rho=\chi(\rho)\sum_j\beta_j(\theta)(R_*-\rho_j),
 \qquad \dot\theta=0 .
$$
This diffeomorphism moves both arms together, fixes the outside
of the annulus and changes each marked radius to $R_*$. Its
normalized radial displacement is at most $\max_j|R_*-\rho_j|=o(1)$.
The four images form an exact square of side
$\sqrt2\,\ell R_*\to0$. The support shrinks to $p$ in the original
coordinates.

Center the primitive at the spiral center. Translation cancels in
the alternating sum by $P+R=Q+S$. The traversed intervals $PQ$ and
$RS$ have normalized radii uniformly $1+o(1)$, with angles still
monotone. Therefore
$$
\begin{aligned}
 \Phi&=F(Q)-F(P)+F(S)-F(R)\\
     &=\frac{\ell^2}{2}\left(\int_P^Q\rho^2\,dt+
                                   \int_R^S\rho^2\,dt\right)\\
     &=\frac{\ell^2}{2}
          (4\pi M+\pi/2-2\pi M+\pi/2+o(M))\\
     &=\ell^2(\pi M+o(M))\longrightarrow+\infty .
\end{aligned}
$$
Given any $L_*>0$, instead taking
$M=\lfloor L_*/(\pi\ell^2)\rfloor$ gives $\Phi\to L_*$.
The parameters still fit eventually since $N\ell^2\to\infty$.

Interpolate each fixed deformed patch sufficiently finely to
preserve simplicity and retain the four marked vertices exactly.
The diffeomorphism preserves distinct one-sided rays at the joins.
In piecewise regular coordinates secant velocities converge in
$L^1$, so take both position and primitive errors below $1/n$.
The square is still exact.

In both sequences, take the polygonal meshes tending to zero in
the original parameter as well. Away from the tip the underlying
arcs eventually agree locally with the original patch. On each
compact subarc away from $p$ the interpolated lengths stay bounded
by the length on a slightly larger fixed subarc. The chord areas
of shrinking intervals there tend to zero. Thus both sequences
are admissible. Neither the large real sum, the use of both arms
and separated turns, nor the cyclic order prevents collapse.
The particular squares constructed here need not realize a global
phase selector. The first sequence precludes using this choice
of return as a tip without calm tails. The argument leaves open
what can be done for an arbitrary fixed return.

[Exact arithmetic checks](../closestbridge/check_spiral_bounds.py)
cover the changed constants of §3 and the angular identities of §5.
They do not check the geometric exclusions or the limiting argument.
