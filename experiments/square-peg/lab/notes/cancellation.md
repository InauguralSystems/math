# A27 · Cancellation between excursions on the same side of a line

Status: Proof draft

The integral of absolute height changes in [A26](slices.md) can diverge even when there are only finitely many visits on almost every line. Here we bound partial sums of *signed* changes on each side. The limit argument allows positive area on the trace.

## 1. Statement

As in A26 take a Jordan arc $c=(X,Y)$ on $[0,1]$. On each line of abscissa $s$ let $T_s=X^{-1}(s)$ and let $V(s)$ be the variation of $Y$ on this ordered compact set. Assume $V(s)<\infty$ for almost every $s$. A gap is a complementary interval $(a,b)$ between visits, with $a,b\in T_s$. Label it right if $X>s$ in the gap and left otherwise. For either side and two visit times $u<v$ add the signed jumps of all gaps on that side between them. Put
$$
 D(s)=\sup_{u<v\text{ in }T_s,\,\mathrm{side}}
 \left|\sum_{\substack{(a,b)\subset (u,v)\\ \text{gap on that side}}}(Y(b)-Y(a))\right|.
$$
Here inclusion allows equality. The sum converges absolutely wherever $V(s)<\infty$. Take zero for fewer than two visits. Assume there is a nonnegative integrable majorant $G(s)\ge D(s)$ almost everywhere.

**Claim.** The arc is Liouville regular. There exists a Liouville primitive $f$ such that for any $I=[u,v]$
$$
 |f(v)-f(u)|\le \|Y\|_\infty |X(v)-X(u)|+
 \int_{X(I)}(G(s)+m(s))\,ds, \qquad
 m(s)=\mathcal L^1(Y(T_s)). \tag{1}
$$
The compact section length $m$ is upper semicontinuous by compactness of the arc and outer regularity, and is bounded by $\operatorname{osc}Y$. It vanishes almost everywhere when the trace has area zero. As in A26, [Asano–Ike](https://arxiv.org/abs/2609.11598v3) gives the rectangle conclusion for finite cyclic concatenations with other Liouville regular pieces. The exponent or rate at which $V$ grows near exceptional levels plays no role here.

## 2. A measure at one level

Fix a level with at least two visits and finite variation. Extend $Y|_{T_s}$ to a continuous function $g$ on the interval from the first to the last visit by linear interpolation on the gaps. Continuity follows from uniform continuity of the data. Its variation equals $V(s)$, since inserting the endpoints of a gap into a partition allows removal of all its interior sample points without reducing the sum. Let $dg$ denote the atomless signed Stieltjes measure of this function. Then
$$
 |dg|(T_s)=m(s). \tag{2}
$$

To check (2), let $h$ be the cumulative variation starting at zero. It is continuous, and $g=F\circ h$ with $F$ a 1-Lipschitz real function on $[0,V(s)]$ since differences of $g$ are bounded by increments of $h$. In fact $h$ is strictly increasing, because each gap has distinct endpoint heights and two different visits never have the same height. The variation of $F$ is the length of its domain, so $|F'|=1$ almost everywhere. The pushforward of $|dg|$ by $h$ is Lebesgue measure by testing intervals. On the compact set $h(T_s)$ the function $F$ is injective. The one-dimensional area formula for Lipschitz maps gives
$$
 |dg|(T_s)=|h(T_s)|=\int_{h(T_s)}|F'(w)|\,dw
 =|F(h(T_s))|=m(s),
$$
where bars on sets denote one-dimensional Lebesgue measure. This step keeps the cost of the contact set even if infinitely many gaps accumulate.

## 3. The signed bound survives loop erasure

Use the polygonal construction in A26 §2 at finitely many selected levels satisfying the hypotheses above. Work at one of them, $s$, and keep the pauses while making this estimate. The polygon $P$ with pauses is uniformly close to $c$, each retained crossing has its exact original time and height, and the pauses avoid the line. Suppose the error in abscissa is below $\eta$. Consider any even consecutive block of its crossings, at times $t_1,\ldots,t_{2k}$ in the original clock.

Between the first and second, the third and fourth, and each subsequent pair the polygon is on one fixed side, say the right. Within $[t_1,t_{2k}]$ the union of these open intervals is exactly where the polygon lies on the right. The alternating height sum up to sign is the integral of $dg$ over this union. On the original arc, the set on the right in this same time interval is exactly the union of the right gaps there. Its $dg$ integral is bounded in absolute value by $D(s)$. The symmetric difference lies in $\{|X-s|\le\eta\}$, of $|dg|$ measure tending to $m(s)$ as $\eta\downarrow0$ by (2) and continuity from above. The left case uses the left gaps. Consequently the absolute alternating sum on **every** even consecutive block is at most
$$
 D(s)+m(s)+o(1). \tag{3}
$$
This includes deletion of arbitrarily many small loops. The error is uniform over the blocks for this fixed level. With zero or one visit the bound is automatic. Removing the pauses changes no crossing lists.

## 4. Horizontal stretching

Partition $K$ as in A26 §3, now sampling interior levels where $G+m$ is at most the cell average plus $1/n$, avoiding all exceptional levels there and here. The finite choice lets us take a single polygon with the error in (3) below $1/n$ at every sample. At a generic polygon level use the maximum absolute alternating sum on any even consecutive block of heights, or zero if there is no pair. This quantity is continuous across each sampled line because its visits are transverse crossings and the finite lists continue. Spread a neighborhood where it stays within $1/n$ of its sampled value over almost the entire cell as in A26. The cost on all omitted pieces is made smaller than $1/n$ using the edge count and bounded heights.

Thus the integral of this maximum over any horizontal interval $B\subset K$ is at most
$$
 (1+3|K|)/n+\int_{B^{1/n}} (G+m).
$$
For any time interval its crossings at a generic level are consecutive. If the count is odd set aside its last crossing, which costs at most $\|Y\|_\infty$ and occurs only between endpoint abscissas. All other crossings give one even block, so the compactness and smoothing proof in A26 §4 gives (1).

## 5. A divergent absolute bound

Here is an arc with $\int V=\infty$ and a bounded $D$. First make a polygonal block in $[-1,2]\times[0,1]$. For an even integer $N\ge2$ set $e=1/(4N)$. Start at $(-1,0)$ and travel to $(0,0)$. For $j=0,\ldots,N-1$ draw the following three segments:

* Go right from $x=0$ to $x=2-je$ at height $je$ for even $j$ and $1-je$ for odd $j$.
* Go vertically at that abscissa to the opposite height of the pair $je,1-je$.
* Go left at that height to $x=0$.

Between successive steps move vertically at $x=0$ by the required distance $e$. At the end go left to $x=-1$ at the final height. The arc is simple since each new three-segment portion lies strictly between the previous heights and stops short of the previous right end. The vertical joins on the left have disjoint interiors.

On a generic line $0<s<2$ the visits come in pairs from an initial run of steps. The right gap jumps alternate in sign with decreasing magnitudes $1-2je$ and the left jumps have magnitude $e$. All partial sums on one side have absolute value at most one. For $-1<s<0$ there are just two visits. In contrast, for $0<s<1$ the total variation of the visits is at least $N/2$.

Stack blocks $n\ge1$ of scale $r_n=2^{-n}$ with $N_n=4^n$ and bottom heights $h_n=2\sum_{i<n} r_i$, scaling about the origin before translating up. Connect the exit $(-r_n,y_n)$ vertically to $(-r_n,h_n+r_n)$ and then by a segment to the next entrance $(-r_{n+1},h_{n+1})$. The joins are disjoint from the blocks except at the prescribed endpoints. Assign consecutive positive durations with sum one to the blocks and joins, and finish at $(0,2)$. The shrinking diameters and heights of the remaining bands give continuity there and disjointness gives injectivity.

Except for zero and a countable set of vertex abscissas, each line has finitely many visits. For a generic positive level the full gaps internal to block $n$ contribute at most $r_n$ to a signed sum on either side. For a negative one the same follows from the two visits there. All other gaps connect different blocks or joins. Within each band containing visits the first height is at most the last (for positive levels only an initial run of steps is visible). Each connecting segment has at most one isolated visit. Thus the jumps between successive visited pieces are nonnegative and telescope with the nonnegative net changes within the pieces, so they sum to at most 2. Thus $D\le3$ almost everywhere on $[-1,2]$. But the integral of $V$ is at least $\sum_n r_n^2 N_n/2=\infty$. The new criterion applies although A26 fails in these coordinates.

## Scope

If a Jordan curve were square-free, in every fixed finite decomposition some piece would fail this criterion in every frame. Infinite variation on a positive measure set of lines is still allowed on general arcs. Even with finite variation almost everywhere, long runs of same-sign jumps can prevent integrability of the partial sums.

[Exact computation of the signed bounds on polygons](../CANCELLATION.md)
