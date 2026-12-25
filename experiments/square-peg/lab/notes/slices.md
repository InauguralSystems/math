# A26 · Integrating the variation of visits to parallel lines

Status: Proof draft

An arc can visit one vertical line infinitely often. We charge only the changes of height between successive sampled visits, in time order. The proof uses a horizontal change of coordinates to concentrate the integral near a finite family of good lines. The change of coordinates tends uniformly to the identity.

## 1. Statement

Let $c=(X,Y):[0,1]\to\mathbb R^2$ be a Jordan arc. For each level $s$ let
$$
 V(s)=\sup\left\{
 \sum_{j=1}^m |Y(t_j)-Y(t_{j-1})|:
 t_0<\cdots<t_m,\quad X(t_j)=s\text{ for all }j
 \right\}.
$$
Use zero for an empty or singleton fiber. Only finite lists occur in this definition. The function is Borel. For a fixed number of terms, allow weak ordering, which does not change the supremum over all lengths. For any positive threshold the set of levels admitting a list reaching that threshold is a compact projection. Take countably many lengths and rational thresholds.

**Claim.** If $\int_{\mathbb R}V(s)\,ds<\infty$, the arc is Liouville regular. There is a Liouville primitive $f$ of $y\,dx$ for which, on any interval $I=[u,v]$,
$$
 |f(v)-f(u)|\le \|Y\|_\infty |X(v)-X(u)|+
                    \int_{X(I)}V(s)\,ds. \tag{1}
$$
In particular a return to the same vertical line costs at most the second term. For finite cyclic concatenations of such arcs, in independently chosen orthonormal coordinates, and of other Liouville regular pieces, [Asano–Ike, Propositions 2.6–2.7 and Theorem 1.1](https://arxiv.org/abs/2609.11598v3) give inscribed rectangles of every similarity class. Changing frames preserves the property since a rigid motion pulls $y\,dx$ back to $\pm y\,dx$ plus an exact form.

One sufficient condition is that for almost every $s$ the heights on the fiber occur in monotone order. Either direction is allowed at each level. More generally, if on each of at most $k(s)$ consecutive pieces of the fiber the order is monotone, then $V(s)\le (2k(s)-1)\operatorname{osc}Y$ on nonempty fibers. This allows an integrable bound on the number of changes in order.

## 2. Prescribing visits on finitely many lines

Fix finitely many distinct levels $s_i$, avoiding the two endpoint abscissas and all values of local extrema of $X$. These exclusions form a countable set, since any interior local maximum is a maximum on a closed interval with rational endpoints, and likewise for minima.

**Approximation fact.** There exist simple polygonal approximations converging uniformly to $c$ such that the contacts with each chosen line are finite, transverse in the sense of crossing from one side to the other, and form a subsequence of the actual visits in order, with their exact heights.

Take a fine time mesh whose vertices avoid the chosen lines. Such meshes exist since no chosen level contains a time interval. In each mesh interval insert one time for each chosen level strictly between its endpoint abscissas, in the order of the straight horizontal traversal between those abscissas. Successive first hits give these times by continuity. Join the resulting sampled points by segments. Omit zero excursions in projection by simply joining the two original endpoints when their abscissas agree. All contacts on a chosen line are now inserted samples, and the abscissa is strictly monotone on both incident edges in the same direction. The path converges uniformly by uniform continuity of $c$.

This polygonal walk can have loops. Subdivide at intersections, including endpoints of overlaps, to make a finite plane graph. Erase closed subwalks between repeated vertices until the remaining path is simple. No repeated point lies on a chosen line, since all its contacts were samples of an injective arc. Thus erasure only deletes contacts there, preserving all the stated properties.

For uniform convergence keep pauses on each discarded time interval. Its two end images on the walk agree, so their images on $c$ are at distance at most twice the uniform error. Uniform continuity of $c^{-1}$ on its image implies that the largest discarded time interval tends to zero. Hence the walk with pauses still converges uniformly. Remove pauses by replacing the continuous nondecreasing piecewise affine map to normalized length along the retained path by a strictly increasing one arbitrarily close to it. For example take a convex combination with the identity, choosing its weight for each fixed polygon small enough to keep the extra position error below the mesh size. This gives the approximation fact.

## 3. Spreading good slices over small intervals

Enclose $X([0,1])$ in a fixed nontrivial interval $K$, partitioned into cells $J_i$ of length at most $1/n$. In each cell choose an interior level $s_i$ as in §2 satisfying
$$
 V(s_i)\le |J_i|^{-1}\int_{J_i} V(s)\,ds+1/n .
$$
Take the approximating simple polygon $P_n$ of §2 with uniform error below $1/n$, using just these finitely many lines. Its abscissas are in $K$ by construction.

For a generic vertical line meeting the polygon list its heights $y_1,\ldots,y_m$ in time order. Generic here excludes vertex abscissas. Write $V_n$ for the sum of the absolute successive changes. Near $s_i$ this sum has a continuous extension across $s_i$. Indeed all contacts at that level are crossings, so adjacent line sections on either side have the same list of visits with heights tending to the corresponding ones at $s_i$. The empty list works as well. The subsequence property gives $V_n(s_i)\le V(s_i)$. Choose a small closed interval $B_i$ about $s_i$ inside $J_i$ on which
$$
 V_n(s)\le V(s_i)+1/n
$$
at generic levels.

Choose an increasing piecewise affine homeomorphism $h_n$ of $K$ fixing all cell boundaries and taking each $B_i$ onto most of $J_i$. Make the total length of the omitted parts less than $1/(n(1+M_n))$, where $M_n$ is a finite upper bound for $V_n$ on generic levels, for instance twice the height norm times the edge count. Extend $h_n$ by the identity. The simple polygon
$$
 Q_n(t)=(h_n(P_{n,x}(t)),P_{n,y}(t))
$$
converges uniformly to $c$ and is piecewise affine after subdivision. Its variation of visits at generic level $s$ equals $V_n(h_n^{-1}(s))$. Therefore for *every* horizontal interval $B\subset K$ the integral of this variation over $B$ is at most
$$
 \frac{1+2|K|}{n}+\int_{B^{1/n}} V(s)\,ds , \tag{2}
$$
where the superscript denotes the closed distance neighborhood. Indeed the omitted parts cost at most $1/n$, and all cells meeting $B$ are contained in that neighborhood. On each such cell the remaining cost is at most $\int_{J_i}V+2|J_i|/n$.

## 4. Recovering the primitive

On a time interval $I=[u,v]$ integrate $y\,dx$ along $Q_n$ by summing over its directed edges and changing variables to the abscissa on each nonvertical edge. The integrand at a generic level is the alternating sum of visit heights during $I$, with signs given by the horizontal directions. Pair the first two crossings, the next two, and so on. The paired contribution in absolute value is at most the variation on the full list at that level. An unpaired term occurs only between the two endpoint abscissas and costs at most $\|Y\|_\infty$, since all heights were obtained by linear interpolation. Consequently (2), applied to $B=Q_{n,x}(I)$, gives
$$
 \left|\int_{Q_n|I} y\,dx\right|\le
 \|Y\|_\infty|Q_{n,x}(v)-Q_{n,x}(u)|+
 (1+2|K|)/n+\int_{X(I)^{3/n}} V(s)\,ds .
$$

By uniform continuity of $X$ and absolute continuity of the Lebesgue integral of $V$, the normalized primitives are equicontinuous. First handle all sufficiently large $n$ by this estimate, then the finitely many remaining polygons separately. They are uniformly bounded since they start at zero. A subsequence converges uniformly by Arzelà–Ascoli. Shrinking the neighborhoods in the estimate gives (1). Round the polygons along this subsequence using [Asano–Ike, Lemma 2.5](https://arxiv.org/abs/2609.11598v3), taking errors tending to zero in both positions and primitives. This proves the claim without any Green formula on the original trace.

The same argument applies to the translated ordinate $Y-c_*$ with the same sequence. Thus (1) can also be written with $f(v)-f(u)-c_*(X(v)-X(u))$ on the left and $\|Y-c_*\|_\infty$ in the first term on the right.

## 5. Separation from a hull bound

For comparison, [Jandhyala, Theorem 1.1 and §3](https://hexagonmath.org/pdf/2612.02851v1) also gives the complementary variation conclusion of [A20](variation.md) from a global bound on sums of convex hull areas. The common-line version in A20 §4 restricts which sums enter the test. Here even that restricted bound can fail.

Let $X(0)=0$, let $X(2^{-j})=(-1)^j/\sqrt j$ for integers $j\ge1$, and interpolate linearly in between on $[0,1/2]$. Set
$$
 c(t)=(X(t),\sqrt{|X(t)|}+t).
$$
This is continuous and injective since at equal abscissas the difference in heights equals the time difference. Thus $V(s)\le1/2$ throughout $[-1,1]$ and (1) applies after reparametrization.

On each interval $[2^{-j-1},2^{-j}]$ the two endpoints and the visit to $x=0$ span a triangle. Its horizontal base projection has length at least $1/\sqrt j$. At $x=0$ the chord is above the visit by at least $(j+1)^{-1/4}-2^{-j}$, since each endpoint has height at least $(j+1)^{-1/4}$. The triangle area is therefore bounded below by a fixed positive multiple of $j^{-3/4}$ for all large $j$. The sum diverges on every tail and every interval in that sum hits the same line. For an explicit disjoint polygonal return go first to $(-2,2)$, then $(-2,-1)$, $(0,-1)$ and $(0,0)$. The initial return segment lies to the left of the whole arc except at its starting point, and the last segment approaches from below.

## Scope

On a hypothetical square-free Jordan curve, for every finite decomposition at least one piece must have infinite integrated variation of visits in every direction. An unbounded number of visits by itself does not imply this divergence. Conversely, variations take absolute values and can lose cancellations. The construction with alternating tracks in [A25](signed.md) illustrates why absolute estimates deserve care.

[Exact computation of the slice integral on a polygonal arc](../SLICES.md)
