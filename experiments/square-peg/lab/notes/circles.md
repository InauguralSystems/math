# A16 · Testing boundary winding on individual circles

Status: Proof draft

A full turn in a narrow annulus crosses circles centered at a different point of the curve. This converts [A15](endpoint.md) to a criterion involving individual circles at prescribed radii. It also gives a version averaged over radii.

## 1. The tests

Let $\Gamma$ be a Jordan curve of diameter $D$. Use **ordinary** radius and one continuous angular lift $\theta_p(q)$ in turns on $\Gamma\setminus\{p\}$, for each $p\in\Gamma$. Write
$$
 b(p,s)=\operatorname{osc}_{|q-p|=s}\theta_p(q),\quad
 A(s)=\sup_{p\in\Gamma} b(p,s),\quad
 N(s)=\sup_{p\in\Gamma}\#\{q\in\Gamma:|q-p|=s\}.
$$
Set the oscillation on an empty set or singleton to zero. Each $A(s)$ is finite for $s>0$ by the compact boundary chord bound of A15 §4. Counts may be infinite.

**Claim.** Put $r_k=2^{-k}D$. Either of the following conditions gives Liouville regularity and hence an inscribed rectangle of every prescribed similarity class, including a square.
$$
 \sum_{k\ge1}r_k^2 A(r_k)<\infty, \tag{1}
$$
$$
 \sum_{k\ge3}\ \sup_{p\in\Gamma}\int_{r_k/2}^{3r_k} s\, b(p,s)\,ds<\infty. \tag{2}
$$
In (1) one may replace $A$ by $N$. In (2) one may replace the spread by the visit count at that center and radius. In particular it suffices to have $N(r_k)=O(r_k^{-c})$ for any $c<2$, even with no count bound imposed at intervening radii.

Indeed two consecutive visits to the same circle bound a subarc avoiding $p$ and meeting that circle only at its ends. Closing it by a shorter circular arc gives a Jordan curve avoiding $p$. Its winding about $p$ has absolute value at most one, and the closing arc contributes at most half a turn. Thus for finite positive count $n$ the spread is at most $3(n-1)/2$. For a fixed center the spread is upper semicontinuous on compact positive bands by compactness. The count is Borel since at least $n$ distinct visits can be expressed as a countable union of compact conditions by requiring pairwise distances at least $1/m$. These facts justify the integral tests.

## 2. Move the center to the first visit

Fix $p$ and $0<a<c\le 2a$. Let $W$ be the supremum of the angular oscillations on compact subarcs staying in $a\le|q-p|\le c$. Suppose the curve reaches $c$ from $p$. Choose a traversal starting at $p$ and let $p'$ be the first visit to distance $a$.

For every $s\in[a,2a]$ we claim
$$
 W\le b(p',s)+5/2. \tag{3}
$$
Every subarc in question occurs after or starting at $p'$. The initial point $p'$ itself can be omitted by a limit. On the remaining subarc the ratio
$$
 \frac{q-p'}{q-p}=1-\frac{p'-p}{q-p}
$$
lies in the closed unit disk about 1 with zero excluded. Hence the changes of the two angular lifts between any two points differ by less than half a turn.

Take any portion whose original angular lift stays in an interval of length one and attains its two ends. It visits the ray from $p$ through $p'$ and the opposite ray. On the first ray its distance from $p'$ is at most $c-a\le a$, and on the second at least $2a$. Thus some point on that portion lies on the circle of radius $s$ about $p'$.

For an oscillation greater than two, take such a portion within the lowest turn and another within the highest turn, by trimming between level hits. The two points obtained on the same shifted circle differ by at least the original oscillation minus two turns about $p$. The change of center costs less than half a turn. This gives (3) and also covers the limiting case of a subarc starting at $p'$. Smaller oscillations satisfy (3) directly.

## 3. Include all visits

Write $H(p;a,c)$ for the oscillation on all visits to the band, with the common lift at $p$. Then
$$
 H(p;a,c)\le 3W+2b(p,a)+2b(p,c). \tag{4}
$$
Fix one crossing from $a$ to $c$ within the band. Each of the two extreme points can be connected inside the band to a visit to a boundary level, by going back to the last boundary hit. This costs at most $W$ for each point. Compare each boundary reading to the reading on the fixed crossing at that same level, then compare along the crossing at cost at most $W$. This proves (4), including when both comparisons use the same boundary.

For $k\ge2$ take $a=r_k$ and $c=2r_k$. Every center reaches $c\le D/2$ by the diameter inequality. By (3) with $s=a$ and by (4), the annular quantity of A15 satisfies
$$
 B_k\le 5A(r_k)+2A(r_{k-1})+15/2. \tag{5}
$$
Thus (1) implies the summability hypothesis there. The term $B_1$ is finite.

## 4. An integral test

For $k\ge3$ write $R=r_k$ and let $I_k$ denote the $k$th summand of (2). For a fixed center $p$, choose three cut levels $a,b,c$ respectively from
$$
 [0.8R,0.9R],\quad [1.25R,1.4R],\quad [2R,2.2R].
$$
In each window some level has spread about $p$ at most $20 I_k/R^2$ by averaging against $s\,ds$. Both $[a,b]$ and $[b,c]$ have upper endpoint at most twice their lower endpoint. Every center reaches $c$.

In either band write $l$ for the lower endpoint. Use (3) at its shifted center for all $s\in[l,1.5l]$. This interval lies inside $[R/2,3R]$ and has $s\,ds$ measure at least $0.4 R^2$. Thus in each band $W\le 5/2+ 5 I_k/(2R^2)$. Apply (4) twice and add. The shared level $b$ makes the oscillations subadditive, giving
$$
 B_k\le 15+175 I_k/R^2 .
$$
Summation proves the claim via A15. The center maximizing the integral may depend on the scale.

**Scope.** A hypothetical square-free curve would require $r_k^2 A(r_k)>1/k^2$ at infinitely many scales, hence at least $2/(3k^2r_k^2)$ distinct points on some circle of that radius centered on the curve. Large counts alone do not establish large winding. [The polygon tool](../CIRCLES.md) computes $N$ exactly at one prescribed scale. It does not estimate the entire sequence on an arbitrary curve.
