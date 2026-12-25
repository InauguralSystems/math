# A23 · Replacing the end graph condition by areas of returns

Status: Proof draft

This is an extension of [the two-passage test](passages.md). There is no graph hypothesis anywhere. The middle and intermediate parts are still unrestricted. At each end the cost comes from the convex hulls of subarcs returning to a common vertical line. Only the four narrow intervals of possible corner positions matter.

## 1. A return cost for a continuous arc

For a compact Jordan arc $\gamma:[0,1]\to\mathbb R^2$ write $X$ for its first coordinate and $|\operatorname{co}S|$ for the area of the convex hull of a set $S$. For a closed interval $J$ let
$$
 R_\gamma(J)=\lim_{\delta\downarrow0}
 \ \sup\left\{\sum_i |\operatorname{co}\gamma([a_i,b_i])|:
 \begin{array}{l}
 s\in J,\quad [a_i,b_i]\subset[0,1]\ \text{finite family with disjoint interiors},\\
 |X(a_i)-s|\le\delta,\quad |X(b_i)-s|\le\delta\quad\text{for every }i
 \end{array}\right\}. \tag{1}
$$
The same $s$ applies to the entire family. The limit exists by monotonicity, possibly infinite. We allow zero intervals with zero contribution. Write $R_{\gamma,\delta}(J)$ for the supremum before the limit. This definition uses neither parametrized length nor a line integral on a rough curve.

For either end $x=x_\pm$ use its two intervals $J_x^-,J_x^+$ in (G) of A19. Set
$$
 E_x=\sum_{\gamma=A,B}\left(R_\gamma(J_x^-)+R_\gamma(J_x^+)\right).
$$

**Claim.** Retain all the hypotheses of §1 of A19 **except** (G). A square with two adjacent vertices on each passage and center abscissa in $[x_-,x_+]$ exists if either
$$
 d_0^2>\max_{x=x_-,x_+}\left(D_x^2+2E_x\right), \tag{H'}
$$
or
$$
 D_0^2<\min_{x=x_-,x_+}\left(d_x^2-(D_x-d_x)^2-2E_x\right). \tag{L'}
$$

Under (G) every return cost is zero. In fact all contacts near $s$ belong to the same graph neighborhood, so the disjoint intervals have horizontal ranges with total length at most $2\delta$. Their hull areas sum to at most $2H\delta$.

Some bounds with no projection uniqueness follow directly from (1). If all the relevant returns lie in a time interval where the horizontal span is $W$ and total vertical variation is $V$, then $R\le WV$. One may interchange the coordinates in this estimate, keeping the same definition of a return. One may also use the sum of squared diameters, hence the squared 2-variation $\sup_\Pi\sum_j|\gamma(t_{j+1})-\gamma(t_j)|^2$, on the relevant time interval. These are sufficient estimates, and (1) itself requires none of them.

## 2. The correction on polygonal passages

For a simple polygonal arc and any two points of the same abscissa $s$, the integral of $y\,dx$ on the subarc between them has absolute value at most
$$
 \sup\sum_i|\operatorname{co}\gamma([a_i,b_i])|, \tag{2}
$$
where the intervals have disjoint interiors and both endpoint abscissas equal $s$ exactly. Indeed decompose into excursions on the two sides of the line $X=s$. There are finitely many. Segments along the line have zero integral. Each excursion closed by the vertical chord is a Jordan curve, so its integral is bounded in absolute value by the area of its convex hull.

Now consider the corner data at a fixed end in §5 of A19, with $a,b\in[d_x/2,D_x/2]$. On the first passage the two prescribed points have abscissas $x-a,x+b$. Traverse their joining subarc from left endpoint to right endpoint, independently of the parameter orientation. Take the first hit of the right line and the last hit of the left line preceding it. Between those two hits is a complete crossing, strictly between the lines in its interior. Thus the Green estimate in §5 applies to this middle piece, which stays inside the tested slab. The two discarded pieces are returns to the respective lines. Each has absolute integral bounded by (2), even if it leaves the entire slab. The same decomposition applies to the other passage at $x-b,x+a$.

With $E_x^{\rm poly}$ given by the same four costs but using exact levels, the critical action estimate is therefore
$$
 \frac{d_x^2-(D_x-d_x)^2}{2}-E_x^{\rm poly}
 \ \le F^1_x\le\
 \frac{D_x^2}{2}+E_x^{\rm poly}. \tag{3}
$$

Here is a precise way to apply the smooth proof to polygons. If a polygonal pair has no desired square, the same holds for all sufficiently close smooth approximations in the region under consideration, by compactness and positive separation. Choose smooth corner roundings converging uniformly with uniformly bounded lengths, keeping the strip height $H+o(1)$. As in §7 of A19 the new $d$ have lower limits at least the old values, and the new $D$ have upper limits at most the old values. For each smooth approximation with no square, §§3, 4, 6 of A19 force some end critical point with action at least the new $d_0^2/2$, and some end critical point with action at most the new $D_0^2/2$. They need not be at the same end. Indeed the strict opposite bound at both ends would permit the choice of threshold in §6. The end critical loci are compact by the quadratic gradient bound.

For either sequence take a subsequence with a fixed end and converging four physical corner parameters. Their abscissas have the required form in the limiting closed windows. The actions converge to the sum of signed polygonal arc integrals minus $2ab$ by the primitive formula of §2 in A19. One may use ordinary local corner roundings, for which the length and uniform error on each fixed finite set of rounded corners tend to zero. Equivalently, uniform convergence with bounded variation gives convergence of these integrals by integration by parts, also for converging endpoint times. Apply (3) at the limiting data. This proves (H') and (L') for polygons using exact-level costs.

## 3. Passing the costs to Jordan arcs

As in A19 §7 choose simple inscribed polygonal interpolants by [Asano–Ike, Lemma 3.2](https://arxiv.org/abs/2609.11598v3). Let $\eta$ be the maximum oscillation on any mesh interval. The interpolants converge uniformly as the mesh tends to zero, and $\eta$ tends to zero. Disjointness holds for sufficiently fine meshes.

For a fixed line $X=s$ on the polygon and any finite family of its exact returns with disjoint time interiors, the sum of their hull areas satisfies
$$
 \sum_i|\operatorname{co}P([a_i,b_i])|
 \ \le\ R_{\gamma,\eta+\operatorname{dist}(s,J)}(J). \tag{4}
$$
Here $P$ is the simple interpolant, and the right side uses the original Jordan arc. A direct rounding argument avoids any multiplicity loss.

Round a time in a mesh edge to one of its two sample times, with probabilities given by its linear interpolation weights. Use one uniform random number per edge for **all** times in that edge, rounding to the right endpoint exactly when the number is less than the fractional position. Use independent numbers for distinct edges. Mesh vertices stay fixed. The rounding preserves order, and the expected rounded point is the original interpolated point. All rounded contacts have abscissa within $\eta$ of $s$.

The area of the convex hull of fixed finitely many points and a moving point is convex as a function of that point. For a polygonal fixed hull, the extra area is the sum of the triangle areas over the visible sides, equivalently a sum of positive parts of affine functions. The formula extends by continuity to degenerate hulls. For an interval with endpoints in different edges, its interpolated hull is the hull of the intermediate mesh vertices and the two endpoints. Round those two endpoints successively. Convexity in one endpoint at a time and independence give expected hull area at least the original interpolated hull area. The rounded interval still contains all the intermediate mesh vertices, even when a rounded endpoint coincides with such a vertex. If both endpoints were in the same edge, the original hull has zero area. The rounded polygonal hull lies inside the hull of the original Jordan subarc over the rounded interval.

By linearity of expectation the sum of the expected areas is at least the original polygon sum. In every outcome the rounded intervals have disjoint interiors and meet the common-line condition for the right side of (4), using the nearest point to $s$ in $J$. This proves (4).

Use the original $H$ for these polygons, which stay in its strip by convexity. Their endpoint abscissas on the exterior sides are preserved, with strict slab inclusion in their interiors. The upper limits for $D_x$ and lower limits for $d_x$ hold by compactness. In particular each new possible-corner interval is contained in an $o(1)$ enlargement of its original interval. Equation (4) bounds the upper limit of each polygon exact-level cost by the corresponding (1). The strict inequalities in (H') or (L') therefore persist. The polygonal squares pass to the original arcs by compactness and positive separation.

## 4. A non-graph example

Take $H=8$, $l=-40,r=40$, tests $x_\pm=\pm20,x_0=0$, and $\epsilon=1/100$. Around each end use horizontal passages at heights $-1,1$. On $[-4,4]$ use heights $-3,3$, with disjoint connecting passages between these slabs. At each of the four possible corner centers $c=x_\pm\pm1$, on each passage of height $y_0=\pm1$, insert the following small arc:
$$
 (X,Y)=(c+\epsilon u(v),\ y_0+\epsilon v),\qquad -1\le v\le1 ,
$$
where $u(v)=v\sin(1/v)$ for $0<|v|\le1/2$, $u(0)=0$, and the remaining two pieces are linear to $u(-1)=-1,u(1)=1$. Join its two ends by straight segments to $(c-2\epsilon,y_0)$ and $(c+2\epsilon,y_0)$ respectively. The insert is simple, has infinitely many points on $X=c$, and has infinite horizontal variation. Each end test has $d=2-2\epsilon,D=2+2\epsilon$, so its two required windows are exactly $[c-\epsilon,c+\epsilon]$. For small enough $\delta$, every return in (1) for such a window stays in the corresponding patch of width $4\epsilon$ and vertical variation $4\epsilon$. Thus each cost is at most $16\epsilon^2$, and (H') holds since $6^2>(2+2\epsilon)^2+128\epsilon^2$.

The argument allows all central passages to be changed arbitrarily inside separated strips while keeping the strict gap comparison. It does not assert that a general long winding supplies the needed end-area bounds.

[Exact polygonal test](../RETURNCOST.md)
