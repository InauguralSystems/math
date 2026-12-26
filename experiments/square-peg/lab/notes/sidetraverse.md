# A connected set of rectangles across a range of side ratios and offsets

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a Jordan curve with a compact subset $B$ satisfying
either of the two hypotheses of [L227](tipdiameter.md):

* $B$ is countable and $\Gamma\setminus B$ is locally regular $C^1$.
* $B$ has upper box dimension below $1/2$ and $\Gamma\setminus B$ is
  locally regular $C^2$.

Use ordered positive side lengths $x,y$. There is a single null set
$N\subset(0,\infty)$ depending only on the curve and $B$ with the
following properties.

1. For all sufficiently small $s>0$ outside $N$ and **every** $k\ge0$,
   there is an inscribed rectangle with $x=s+ky$. The smallness
   threshold is independent of $k$. At each such $s$ the other side
   $y$ can be bounded below uniformly on each bounded range of $k$.
2. Fix $k_*>0$. There are $\eta>0$ and $s_0>0$ such that for
   $s\in(0,s_0)\setminus N$ the set of pairs $(k,y)$ satisfying
   $|k-k_*|\le\eta$, $y>0$, with $(s+ky,y)$ genuine rectangle sides
   on $\Gamma$, contains a **compact connected subset meeting both
   $k$ faces**.

The connected set is in the space of shapes and sizes. There is no
continuous choice of four vertices asserted. At $k_*=1$ on a
hypothetical square-free curve the entire set in part 2 must have
$x>y$, by connectedness and the face $k=1+\eta$. Hence on its
$k=1-\eta$ face it has $0<y<s/\eta$. In particular the construction
allows shrinkage at the square value.

## 2. The common exceptional set

Normalize area to $\pi$, rescaling the exceptional distances back
afterwards. The trace is null. Use the smooth regular approximations
of L227 §2 with local graph $C^1$ convergence off $B$. Use $N$ given
by the positive distances between points of $B$ and all positive
distances from a point of $B$ to a regular point where the distance
along the regular patch is stationary. It is null by L227 §3 with
round level sets. The factor two from using full distances does not
affect nullity.

We will use the following consequence. No rectangles on a subsequence
can have $x\to s\notin N$, $s>0$, $y\to0$, and
$$
              d_\pi(B_n,0)\ge b>0,\qquad
        B_n=f_n(W)+f_n(Y)-f_n(X)-f_n(Z),                         \tag{1}
$$
where $d_\pi$ is distance modulo $\pi$ and the primitives are as in
[L272](sideoffset.md). Indeed the two limiting endpoints are at
distance $s$. If both are regular the two short primitive increments
tend to zero. If both are exceptional their distance is excluded.
Otherwise the shrinking side at the regular endpoint is tangent in
the limit, and perpendicular to the long side. This gives the
excluded stationary distance. No aspect-ratio parameter enters $N$.

## 3. Uniformity for a bounded set of coefficients

For $k_*>0$ take a fixed reference at
$\Theta_*=2\arctan(1/k_*)$ and the rotation law of
[L273 §2](sidemoments.md) for $s>0$. Its perturbation from the
reference on the working ball is $O(s+|k-k_*|)$ in Hamiltonian
supremum. Use the large common cutoff there. For all $k$ near $k_*$
and all sufficiently small $s>0$, the selector lies strictly inside
$(0,\pi)$ with a uniform margin. On each late smooth approximation
use the fixed-parameter argument of L272 §4. The matches are genuine
rectangles with sides $s+ky,y$ satisfying the corrected phase formula
$-B_n-sy/2$ modulo $\pi$ by L273 (3).

For $k$ near zero, including zero, use the half-turn reference of
[L274](oneside.md). Relative to that reference the angle is again
the solution of $x-ky=s$ clipped to zero below $4J=s^2$.
Use $h_{s,k}(J)=\int_0^J(\beta_{s,k}(u)-\pi)\,du$. It is nonpositive
and no larger than $h_{s,0}$, since increasing $k$ decreases the
angle. Its size on the working range is $O(s+k)$ by L274 (2) and
$|\partial_k\beta|=2y/(y+kx)\le2$ on the genuine region. Hence the
same kernel neighborhood works. At each **fixed** $s>0$ the levels
are uniformly below $\pi$ by the upper bound $A(s)<\pi$ in L274 §4,
and uniformly above zero for small $s,k$. The same fixed-parameter
match and correction apply, including for $k=0$.

Take a finite cover of $[0,K]$ by these neighborhoods. At fixed small
$s$ the matches just obtained have $y$ bounded below independently
of $k$ and the late approximant. Otherwise a subsequence with
$y\to0$ has $x\to s$, the phase correction tends to zero and (1)
holds by the margin for that $s$, impossible for $s\notin N$.
Uniform convergence of the selectors used here follows from L234 (1)
and the half-turn version in L274 §2. Taking limits proves part 1 on any preassigned bounded range.

## 4. A path with turns in both coordinates

For part 2 fix $k_*>0$ and take a small $\eta<k_*/2$.
Fix $J_{\max}$ strictly greater than every squared half-diagonal
possible on the curve or late approximations, with room to spare.
Put $J_0=s^2/4$. Consider a simple piecewise smooth path in
$$
 [k_*-\eta,k_*+\eta]\times[J_0,J_{\max}]
$$
from the bottom to the top, vertical near the ends, otherwise strictly
between the two horizontal faces. We use polygonal paths, allowing a
straight initial segment of any positive length along $k=\text{constant}$.
At every point of the path the desired angle is $\beta_{s,k}(J)$.

There are constants $b>0$, $\eta_0>0$ and $s_0>0$, depending on
the fixed curve and reference, with the following property for
$0<\eta<\eta_0$, $0<s<s_0$. On every sufficiently late smooth
approximation the path has a match at a genuine rectangle. **If the
match is on the initial vertical segment it satisfies (1).** No bound
on the phase along the rest of the path is required. Here is a proof
including the dependence on the two small quantities.

First apply the reference rotation and the fixed law
$\beta_{s,k_*}(J)$ by the perturbation of §3. The perturbation has
cost $O(s)$ and symmetric contact correction $O(s)$ uniformly.
Use an auxiliary cotangent circle as in
[L229 §§2–5](angledetour.md), with coordinates $(t,p)$ and primitive
$p\,dt$. The path in that proof is now replaced by the following
core in the cylinder:
$$
      t=\frac{\beta_{s,k}(J)-\beta_{s,k_*}(J)}{\eta},
                   \qquad p=\eta J.                             \tag{2}
$$
It lies in $|t|\le2$ by §3, and is simple. In fact for $J>J_0$ the
angle is strictly decreasing in $k$. At the lower end $t=0$.
Adjoin a vertical extension down to $p=0$ there, and a vertical
extension at the upper end to $p=c=\eta J_{\max}$ if needed.
The core is piecewise regular, including the end with $k$ constant
since $k$ is bounded away from zero. Extend vertically farther in
the loop construction. In particular the path may double back in
$J$ without identifying two distinct points in (2).

Take a smooth periodic function $h(t)$ equal to $t$ on a neighborhood
of $[-2,2]$ in the angular chart. With fixed
$M=1+\max|h'|$ use the analytic exact auxiliary loops of L229 §2.
They follow the core in $|p|\le2Mc$, with two crossings at $p=0$
and primitive values there differing by $O(c)$. For clarity, start
the construction there from $p=-4Mc$, run a thin tube up the vertical
extensions and the core to $p=4Mc$, and balance its area with a chamber
above the upper end. The chamber has height of order $c$ and fixed
angular width, which may be chosen in a coordinate neighborhood of
the end. The vertical ends and separation from the rest hold for
each fixed path. Rounding, analytic approximation and restoration of
the exact integral are at fixed path as in L229. The order bounds at
the two crossings are independent of the path length.

Act on the enlarged product by the Hamiltonian
$$
                            h(t)\,\eta J .
$$
Use cutoffs equal to one with room on the swept compact set, with
$J$ bounded by a common constant on the support. The cost is
$O(\eta)$ and the physical motion preserves $J$. On the working set
the angular coordinate stays fixed, the momentum becomes
$p'=p-\eta h'(t)J$, and the angle added clockwise is $\eta h(t)$.
The contact increment here is zero by homogeneity in $J$, just as
in L229 (3) on the linear part. The projection condition $p'=0$
requires $|p|<Mc$, so on the thin copies $h'=1$ and $p=\eta J$.
Thus in the thin-tube limit the total angle on the core is precisely
$\beta_{s,k}(J)$.

We recall why this produces a match with a phase constraint despite
arbitrarily long paths. Use the wrapped auxiliary quantization and
projection of [L228 §§2–4](annular.md) as in L229 §4. Before the
coupling, the projection is within $O(c)$ of the initial object
tensored with $H^*(S^1;\mathbb F_2)$, by the two primitive values at
$p=0$. Afterwards the comparison costs an additional $O(\eta)$.
Together with the $O(s)$ initial perturbation, this gives distance
tending to zero from the fixed-angle comparison as
$s,\eta\to0$ and the smooth approximations tend to $\Gamma$. If the
base law needs smoothing, use the smooth radial averages of L272
and pass to their limit at each fixed test, using uniform convergence
of angles and increments. The comparison does not depend on
derivatives of these averages.

The fixed reference has positive microsupport on the translation
line at $a=a(\Theta_*,\Gamma)\in(0,\pi)$ by L234 §4. This persists
on the direct sum. Hence for sufficiently small uniform thresholds
and late approximations we get a match whose translation difference
is within $d_\pi(a,0)/4$ of $a$ modulo $\pi$, by the limiting
microsupport and projection argument of L229 §4. Otherwise a sequence
with $s,\eta\to0$ and increasingly late approximations would violate
that argument. The translation difference is $-B_n$ plus the base
contact correction and minus the auxiliary prefix integral, with
the crossing normalization error $O(c)$. Read the prefix from its
own crossing at $p=0$ on either copy as in L229 §5. First pass to the
core at the fixed approximation and test by compactness, with the
prefixes converging there. The upper extension is impossible by
$J_{\max}$. The lower extension has zero prefix, the identity motion
and $B_n=0$, impossible at this level. This also excludes the bottom
endpoint. All remaining matches are genuine.

On the initial segment of constant $k$ the prefix is bounded by
$4\eta J_{\max}$. Indeed integrate $p\,dt$ by parts, using $|t|\le2$
and monotone $p$ from zero. This bound and the base correction give
(1), for example with $b=d_\pi(a,0)/3$ after shrinking the thresholds.
This proves the path assertion. In particular no uniform bound on
prefix integrals farther up the path was used.

## 5. From the path test to a connected set

Now fix such $s,\eta$ with $s\notin N$. By §2 there is $j>J_0$
so close to $J_0$ that on all sufficiently late approximations no
match with (1) and $|k-k_*|\le\eta$ can occur in $J_0<J\le j$.
Otherwise along a subsequence $4J=x^2+y^2\to s^2$ with $x=s+ky$,
so $y\to0$ and $x\to s$.

In the closed box with height range $[j,J_{\max}]$ take the compact
subset of all $(k,J)$ admitting the specified rectangle on the
original curve. Compactness follows directly from the continuous law
and compact clock product. Here the angle is strictly between zero
and $\pi$, uniformly on the box. If there is no connected subset
joining the two $k$ faces, a simple polygonal path from bottom to top
avoids the compact set. This is the planar crossing alternative for
a closed rectangle, also used in L229. One proof uses successively
finer square meshes. If the closed cells meeting the set have touching
chains across the width at arbitrarily fine meshes, Hausdorff limits
of connected chains give the required continuum. Otherwise a chain
of empty cells across the height with edge adjacency exists by
planar grid duality. Join their centers and trim loops. The path
can start and end by vertical segments normal to the horizontal faces.

Extend down from $j$ to $J_0$ at constant $k$. The entire part from
$j$ up stays free of matches on late approximations by compactness at
fixed path. Below $j$ the mandatory hit of §4 would be on the initial
segment and satisfy (1), already excluded. This contradiction proves
the crossing. Map $(k,J)$ to $(k,y)$ using the continuous positive
solution of $(s+ky)^2+y^2=4J$ on this box. Its image gives part 2.

## 6. One threshold even for arbitrarily large coefficients

Here we finish part 1. Write $D=\operatorname{diam}\Gamma$.
Take $0<s<D/4$ and $k$ large. Exchange the roles of the side lengths
in the angle convention. Use the half-turn reference of L274 with
perturbation
$$
                 g(J)=-\int_0^J\beta_{s,k}(u)\,du ,
$$
with the usual cutoff. The total angle is $\pi-\beta_{s,k}(J)$,
so the two lengths are exactly the desired pair in reverse order.
Below and at $4J=s^2$ this motion exchanges the endpoints with zero
contact increment. The cost is $O(1/k)$ independent of $s$ since
$0\le\beta_{s,k}\le2\arctan(1/k)$. Take a fixed $K_0\ge1$ large
enough that for all $k\ge K_0$ these kernels are in the half-turn
ball with room to spare and the levels are above $\pi/2$.

We need a strict upper bound below $\pi$ at each finite $k$.
Take the model bump of [L274 §5](oneside.md) near a diameter pair,
supported so that $2\sqrt J>3D/4$ on its physical images under
all late smooth charts. There $-g(J)$ is bounded below by a positive
number for fixed $k$, uniformly for $s<D/4$. Indeed integrate on
$D/2\le 2\sqrt u\le 2D/3$ and use the law with $s=D/4$ as a
positive lower bound for the angle. Thus $\chi g\le-t V_n$ with
$t>0$ as small as required by L274 (4). That comparison and passage
to the limit put the selector at most at $\pi-t$. The same $t$
works on any compact range of these finite $k$ by taking the
smallest angle at the largest $k$.

Now use the fixed-parameter spectral argument on the approximations
as in §3. Near $4J=s^2$ the contact increment $g-Jg'$ tends to
zero by continuity. Thus a match at the selected level on a late
approximation cannot be on the exchange plateau. If the positive
sides $y$ were to tend to zero at fixed $s$ and bounded $k$, the
other sides would tend to $s$, so $4J$ would tend to $s^2$ and
(1) would follow. Section 2 excludes this for $s\notin N$.
Taking limits gives the required rectangles. Combine this argument
with §3 for $[0,K_0]$ to obtain a single smallness threshold.
No positive lower bound on $y$ can hold over all $k$ since $ky<D$.
