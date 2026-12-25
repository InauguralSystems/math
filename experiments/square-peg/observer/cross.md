### A different way to choose what to observe

An inscribed square on a flat base has upper vertices $(x,h)$ and $(x+h,h)$. The first determines the second by the shear $S(x,y)=(x+y,y)$. This observation also explains the transport used to defeat the disk rule.

Suppose a Jordan curve consists of a base $[L,R]\times\{0\}$ and a continuous arc from its left end to its right end, with $y>0$ in between and $L\le x\le R$. The arc may fold horizontally and vertically. Split it at **any** point $(z,H)$ of maximum height. Apply $S$ to its first part only. The two paths in the strip $0\le y\le H$ begin at the bottom in left-to-right order and reach the top in the opposite order, at $z+H$ and $z$. They must intersect by planar crossing. One can push the interiors slightly off the horizontal boundaries and pass to the limit if there are repeated maxima.

An intersection at height $h$ gives $(x,h)$ before the split and $(x+h,h)$ after it on the original arc. The lower two corners are on the base. The endpoints are different at height zero, so $h>0$. Here the split brackets the contacts in **traversal order**. When the top is a graph, they also bracket $z$ spatially. In that case $H\le h+\omega(h/2)$ for any nondecreasing modulus of continuity $\omega$ of the roof since one contact is within $h/2$ of $z$.

### Allow a rough base

Here is a quantitative sufficient condition using only two continuous arcs of an arbitrary curve. Coordinates can first be rotated and translated. Let an upper arc $U$ stay in $[a,b]\times[h,H]$, with $0\le\eta<h<H$, both endpoints at height $h$, and a split at height $H$. Let a lower arc $V$ stay within $|y|\le\eta$, starting strictly left of $a-2\eta$ and finishing strictly right of $b+2\eta$. Neither arc needs to be a graph.

For points $P=(x_s,y_s)$ in the first upper part and $Q=(x_t,y_t)$ in the second, put $X=x_t-x_s$ and $Y=y_t-y_s$. Check just two bands.

* When both heights are at most $h+2\eta$, require $X>h+\eta$.
* When both heights are at least $H-2\eta$, require $X<H-\eta$.

Then there is an inscribed square with one vertex on each upper part and two on the lower arc, of side at least $h-\eta$.

**Proof draft.** With $u,v$ independent parameters on the lower arc, solve for

$$
V(u)=P+(Y,-X),\qquad V(v)=Q+(Y,-X).
$$

The four scalar residuals form a map on the product of the four closed parameter intervals. At any zero, $|Y|\le2\eta$ and $X\ge h-\eta>0$. Neither lower parameter can be at an endpoint by the horizontal margins. If either upper point is its low endpoint, the other is in the same low band and $X\le h+\eta$, impossible. If either is the split, both are in the high band and $X\ge H-\eta$, also impossible.

The mod-2 degree therefore stays fixed as the lower path is interpolated to a horizontal segment with the same endpoint abscissae. Now $Y=0$, $y_s=y_t=X$. Interpolate the two upper paths linearly to the straight chords with their endpoints fixed. For every positive interpolation time each low or high endpoint can have equal height only with the matching endpoint of the other part. Those two pairs are still excluded by the strict inequalities. Horizontal margins remain valid. On the two chords the equal-height condition matches their fractions of ascent. The horizontal separation falls linearly from a value above $h$ to zero while the common height increases to $H$. There is one simple solution. Each lower parameter is then uniquely and regularly determined. The degree is one, so the original system has a zero.

**Even less data.** For the original two upper arcs compute the planar map
$$
G(s,t)=(y_s-X,y_t-X).
$$
Odd winding around zero on the boundary of their parameter rectangle and $\min_{\partial}\|G\|_\infty>\eta$ suffice in place of both band tests. At a root with a rough base, $\|G\|_\infty\le\eta$. Flattening the base is safe and the two remaining horizontal constraints have degree one. Only the four boundary traces of $G$ are needed to calculate this certificate. An even winding gives no conclusion.

### Test with two folds

The test in folded.py uses $a=-3,b=3,h=1,H=4,\eta=0.1$. The upper arc obeys $x_s\le-3+3(y_s-1)$ and $x_t\ge3-3(y_t-1)$, so the low band has $X\ge4.8$. Both halves satisfy $|x|\le2(4-y)$, giving $X\le0.8$ in the high band. These are affine inequalities along every edge. The lower arc runs from $x=-4.2$ to $4.19$ and reverses direction along the way. The predicted side bound is $0.9$. The independent enumeration found three squares overall and one using the specified contacts. Its upper contacts are approximately $(-1.468225,2.529209)$ and $(1.117298,2.678429)$.

The initial proposed low-band slope bound of 2 failed on the upper right arc. The relaxed bound of 3 above is valid on the same polygon and still gives ample separation. This example was exploratory. It was separate from the frozen comparison.

**Remaining obstacle.** An arbitrary Jordan curve need not come with a broad, thin crossing under a taller return arc. The proof gives no way yet to find such a pair on every curve, or to keep the degree odd if the lower arc leaves its allowed strip.
