# A52 · Endpoint sectors and cancellation of local square counts

Status: Proof draft

The mod-two degree of traversal-ordered squares on a positively oriented Jordan polygon is odd, but its squares could shrink in a sequence of approximations. The point here is to cancel *all* the local counts on suitable arcs, whatever their interiors look like. Apertures at most $90^\circ$ suffice, with equality allowed. The apertures are measured only from the two endpoints of each arc.

## 1. Statement

Write $\gamma:\mathbb R/\mathbb Z\to\mathbb R^2$ for a Jordan traversal. Call a nontrivial proper closed parameter interval $I=[a,b]$ admissible if at each end $p=\gamma(a),\gamma(b)$, the whole image $\gamma(I)$ lies in a closed plane sector of aperture at most $\pi/2$ with vertex $p$. The two sectors can point in different directions. Equivalently, at each such $p$,
$$
 (x-p)\cdot(y-p)\ge0\qquad(x,y\in\gamma(I)).
 \tag{1}
$$
Indeed fix one nonzero direction, write the others in the closed semicircle of angles within $\pi/2$ of that direction and compare the two extreme angles in the closure.

**Claim.** If every parameter lies in the interior of some admissible interval, there is an inscribed square in cyclic traversal order. Take any finite such cover by interiors, let $M$ be its set of distinct endpoint parameters, and let $\tau$ be the least positive gap between successive marks of $M$ around the circle. With circular distance $d$ in laps, the square can be chosen with side at least
$$
 \frac{1}{\sqrt2}\min_{d(s,t)\ge\tau}|\gamma(s)-\gamma(t)|>0. \tag{2}
$$

Only nonzero squares are counted. For a positively oriented traversal the conclusion holds with the vertices counterclockwise in traversal order. The argument uses no rectifiability, area, graph condition, or limit on winding in the interiors.

## 2. A local parity calculation

Use cyclically ordered distinct traversal times modulo cyclic relabeling. For counterclockwise squares the section can be written
$$
 (A-B+C-D,\ B-D-i(A-C)).
$$
Under one cyclic shift the two entries transform by $(-1,-i)$, so mod-two local counts on the free quotient apply. We use [L5](../../../../lemmas/topology/L05-isolated-parity.md) and the standard odd parity of counterclockwise square orbits on a positively oriented Jordan polygon. See [Matschke, §§2.2–2.3](https://arxiv.org/pdf/1001.0186#page=5). Equivalently, smooth the polygon in its locally strictly monotone projection charts. Strict progress in a projection excludes a traversal-ordered square by the diagonal midpoint equation, so none can collapse while smoothing. Smooth parity follows by isotopy to a noncircular ellipse. This also shows each polygon's positive ordered square set is compact in the distinct-time space. Local counts are degrees, including when a set of solutions is infinite.

Let $K$ be a simple polygonal arc satisfying (1) at its two ends $p,q$. Suppose no ordered square on $K$ uses an endpoint. The local count with all four times in the *open* arc is then **even**, for the orientation from $p$ to $q$. This count means the degree in the region of the above quotient with all four times on the open arc. It is unchanged by how the rest of the traversal is drawn, by excision.

To see this, normalize $p=0$, $q=1$ by an orientation-preserving similarity. Condition (1) with $y$ the opposite end gives $0\le\Re z\le1$ throughout $K$. Add the two exterior real rays to $K$. No square can use a point strictly on an added ray. For example, if a vertex $R=-s<0$ is leftmost, the vectors from $R$ to vertices on $K$ are $x+s$ with $\Re x\ge0$, and any two have strictly positive dot product by (1) and $s^2>0$. A vector to a different ray vertex to its right is positive real and also has positive dot product with every other such vector. This rules out the two perpendicular neighbor vectors at $R$. Reflect for the right ray.

Truncate the rays at $-L,L$ and close by the other three edges of $[-L,L]\times[0,L]$, traversing the lower part from left to right. Take $K$ in a disk of radius $H\ge1$ about zero and $L>10H$. This is a positively oriented Jordan polygon, since the replaced part stays clear of the other three edges, and the orientation agrees with that of the rectangle on its top edge.

Compare with the rectangle by linearly interpolating $K$ to its chord in the same clock. The interpolation may cross itself. Throughout it there is no square of **diameter** $L/2$. Indeed a square touching the moving portion with this diameter misses the other three edges, so its vertical and hence horizontal spans are at most $2H$. Its diameter would be at most $2\sqrt2H$. A square missing the moving portion would be on the rectangle. Four points of the rectangle at this scale can meet only one edge or two neighboring edges and cannot be square corners. In fact the two incident rays at a rectangle corner cannot carry a square. Three points cannot be collinear, two side pairs would require parallel lines, and two diagonal pairs would need to straddle the meeting point.

Thus all squares larger than the cutoff carry odd degree, just as on the rectangle. Their positive diameter keeps the times separated throughout the interpolation by uniform continuity. The closed polygon with $K$ also has odd total degree. Its smaller squares are precisely those on $K$, by the same separation, the ray argument and the absence of endpoint squares. This gives the even count asserted above.

## 3. Approximating at the marked times

Fix the finite cover. Between consecutive marks, each closed cell $J$ has image in the convex set $P_J$ obtained by intersecting all chosen endpoint sectors for cover intervals containing $J$. There exist simple polygonal traversals uniformly approximating $\gamma$, keeping the marked values fixed and putting every **open** cell in the relative interior of $P_J$. Here a one-dimensional $P_J$ is allowed, and cannot have dimension zero since its two marked values are distinct.

Here are details to handle possible self-intersections of fine inscribed polygons. First sample finely, including the marks and at least one interior sample per cell. In each cell move the interior samples arbitrarily slightly toward a fixed relative interior point of $P_J$ before joining them linearly. All open cell points now satisfy the relative interior requirement, by convexity. The resulting polygonal path need not yet be simple.

Choose small disjoint closed disks of radius $r$ at the marked values. For small $r$ and sufficiently close polygonal paths, visits to each disk occur only on the incident cells near their respective ends, by compactness and injectivity of $\gamma$. On the parts of different cells outside the open disks there are no common points if approximation is sufficiently close for that fixed $r$. Otherwise a sequence of coincident images there would limit to a common value of two closed cells off the open disks. Working outward from each end of each cell, replace the portion up to the last hit of its disk by a radius. These portions are disjoint in parameter. Distinct incident radii meet only at the shared mark because their circle contacts differ. The replacement stays in the required relative interiors away from the marks. The resulting path stays uniformly close as $r$ and the approximation error go to zero.

Erase any remaining loops within each cell. For example subdivide the polygonal trace into a finite plane graph, including overlap endpoints, and delete subwalks between repeated vertices until a simple path remains. Keeping pauses at the deleted pieces still gives uniform approximation. Indeed equal values on one cell have parameter separation tending uniformly to zero in the interval coordinate, by uniform convergence and injectivity there. Each maximal deletion therefore spans only a small oscillation. A nondecreasing piecewise linear timing of a simple path with pauses can be approximated uniformly by a strictly increasing one fixing its ends, by mixing in a small amount of linear timing. These steps preserve the cell constraints. This proves the assertion.

## 4. The finite cancellation

Use any one of these polygonal approximants $P$. For each nonempty subcollection of cover interiors take their open intersection. Retain the closures of its nonempty interval components, with repetitions from the different subcollections. This is a finite list $\mathcal J$. Every member $J'$ has both ends in $M$ and inherits its endpoint sectors. At each end at least one of the intersected intervals supplies that end and contains the whole component.

Call a configuration short if every pair of times has circular distance less than $\tau$. There are at least three marks since two marks alone could never be covered by interiors. Thus $\tau\le1/3$. Lift all four times to within $\tau$ of the first. The difference of the largest and smallest lifts is less than $2\tau\le1-\tau$. Since their circular distance is less than $\tau$, this difference is itself less than $\tau$. The entire span therefore encounters at most one mark. No short ordered square on any $P(J')$ uses an endpoint of $J'$. Indeed, if the mark is that endpoint, all other vertices are in the first open cell of $J'$ from this end. When its convex constraint set has dimension two, each lies strictly inside the inherited right-angle sector, so the two neighbor vectors cannot be perpendicular. In dimension one all four points are collinear.

Suppose every ordered counterclockwise square of $P$ is short. The local degrees from §2 apply to each $J'$ and are all zero modulo two. Yet each square is counted an odd number of times. To check this, use the closed span of the four lifts in this chart. For each open cover interval, containment of the four times is equivalent to containment of that whole span. Otherwise the complement would lie between the extreme times with **two distinct** endpoint marks there. At least one open cover interval contains the span. If there is a mark in the span, use an interval containing it in its interior, since the span contains no other mark. If there is none, use an interval covering any time of the span. For $m\ge1$ such covering intervals, exactly $2^m-1$ nonempty subcollections contribute, each in a single connected component of its intersection.

These multiplicities apply to local degrees without assuming isolated roots. No square lies on a boundary of the open-arc tests, by the endpoint argument. Split the compact zero set into the finitely many relatively clopen membership patterns and apply additivity. Summing the even local degrees would give zero total degree, contradicting odd parity on $P$.

There is thus an ordered counterclockwise square with at least two times at distance $\tau$ or more. Pass to a convergent subsequence of the four times along the approximations, which have the same orientation as $\gamma$ by winding about any fixed interior point for sufficiently close approximations. The separated pair gives (2) on the limit curve since the diameter of a square is $\sqrt2$ times its side. All four times remain distinct by the positive diameter and the square equations.

## 5. What the cover permits

On a regular simple closed polygon with exterior turns less than $90^\circ$, use intervals from edge midpoint to edge midpoint and small overlaps reaching into neighboring edges. More explicitly one may take intervals from the first third of the incoming edge to the second third of the outgoing edge at each vertex. At either endpoint the angular spread is bounded by the exterior turn. Both endpoint cones have strict slack to $90^\circ$. Now inside each open cell between marks vary the curve arbitrarily in the intersection of the sectors, provided the result is a Jordan traversal with the marks fixed. The estimate (2) still applies to the new traversal. Small disks in the interiors of cells allow the insertions of [A49](interleaved.md) with arbitrarily large winding and signed area. The test does not use a bound on the number of local square solutions created by such a change.

Conversely, on a square-free Jordan traversal there would be a parameter $t$ such that **every** proper closed interval containing $t$ in its interior has, at one end $p$, two points $x,y$ on the interval with $(x-p)\cdot(y-p)<0$. The conclusion here is an obstruction to such a traversal. There is no argument that every Jordan traversal admits the cover.

### Three corners and the three complementary arcs

Suppose three distinct marked points of a Jordan curve each see the **whole** trace in a closed sector of aperture at most $\pi/2$ based at that point. In particular this holds if a curve inside a rectangle passes through three of its corners. The three points cut the traversal into three closed arcs. There is an ordered square with at least one vertex on **each** arc and with the size bound (2) using these three marks.

To prove this, take the three intervals each consisting of two successive arcs. In §3 use the intersection of all three global sectors as the constraint set on every cell. It has interior since the trace is noncollinear. On the approximations no square uses a mark. Indeed its two neighbor vectors at that mark would have to lie on the two extreme rays of a right angle. Only the other two marks could do so. At either neighbor the same argument would then force the fourth vertex to be marked too, which is impossible.

For each of the three single arcs and each of the three double arcs the degree in the open interval is even by §2. A square meeting just one open cell is counted three times in these six degrees. One meeting two open cells is counted once. The remaining squares meet all three open cells. Additivity on the compact sets with each membership pattern therefore gives odd total degree for squares meeting all three. Such a square cannot be short since an interval of length less than $\tau$ meets at most two open cells. In the limit each closed cell retains a vertex after passing to a subsequence. The separation estimate keeps the square nondegenerate. This conclusion requires no assumptions on the three intervening paths beyond simplicity and the sector conditions.

## 6. Checking angles only at comparable distances

Here is a relaxation of the sector hypothesis, using the same finite cover by interiors of proper closed intervals and the same intersection components $\mathcal J$ as in §4. Make two checks on **each** member of $\mathcal J$, writing $p,q$ for its two endpoint images.

1. The arc lies in the closed slab between the lines at $p,q$ perpendicular to $q-p$.
2. At each end $p$, require $(x-p)\cdot(y-p)\ge0$ only for two points on this arc with distances from $p$ positive and ratio in $[1/\sqrt2,\sqrt2]$.

These conditions give an ordered square. If the dot product is strictly positive at equal positive distances, (2) of §1 also holds. Checking the slabs on intersections matters since the chord direction may change there.

**Ray calculation.** Normalize as in §2. Suppose a leftmost vertex $R=-s$ has $s>0$. No neighbor can be on either ray, since its vector from $R$ would be positive real and every possible vertex to its right has positive real displacement. By the slab and the perpendicular equal neighbor vectors, after a reflection and exchange the neighbors have coordinates
$$
 x=(A-s,B),\quad y=(B-s,-A),\qquad A\ge B\ge s .
$$
Their dot product is $s^2-s(A+B)<0$. Yet $|x|\le|y|$ and
$$
 2|x|^2-|y|^2=(A-2s)^2+(B-s)(B+3s)\ge0.
$$
This contradicts condition 2. The other ray is treated identically. For later use the opposite point $P=(A+B-s,B-A)$ satisfies
$$
 |P|^2-|y|^2=A^2+B^2-2sA\ge0 .
$$

**A more general sufficient test.** In place of condition 2 one can keep the slabs and require only the following two properties. Orient the curve positively.

* On each member, continued by its two exterior chord rays, no ordered counterclockwise square uses a point **strictly** on an added ray.
* At each mark there are arbitrarily small radii $r>0$ working simultaneously for all members ending or starting there. On each incident member take the last contact with the circle about this endpoint $p$ of radius $r$, moving away from $p$ along that member. Its direction from $p$ has nonnegative dot product with the directions from $p$ to all subsequent points at distances in $[r,\sqrt2r]$.

The same existence claim holds, with (2) if no member carries an ordered counterclockwise square through an endpoint. Condition 2 implies both properties, by the ray calculation and directly at each circle. Strict positivity for equal distances excludes an endpoint square by the two neighbor vectors.

**Truncation proof.** An endpoint square on the original arc already suffices for existence. Assume there is none in this orientation. At the marks use disjoint disks with the radii in the second property, tending to zero and possibly different at different marks. Apply the radial replacement of §3 to the original traversal **before** polygonal interpolation. For small disks the last contacts from a mark lie within its two adjacent cells, so they work for all incident members. The resulting traversal is simple, preserves the slabs and converges uniformly to the original.

For all sufficiently small such choices no member of the modified traversal with its two rays carries an ordered counterclockwise square using a ray point, endpoints included. Otherwise take a sequence of exceptions on a fixed member. The squares are bounded since the rays have ordinate zero, the vertical span bounds the diameter up to a factor $\sqrt2$, and at least one vertex is on the bounded arc. A positive limiting diameter contradicts the first property or gives an original endpoint square. Order passes to the limit by injectivity of the extended arc.

A collapsing exception must converge to an endpoint, say $p$. Near it only the newly inserted radius and original points strictly beyond the circle can occur on the arc. With a vertex strictly on the exterior ray the two neighbors satisfy the ray calculation. They cannot both be on the inserted radius by their negative dot product. If both are original, the opposite vertex is original too by $|P|\ge|y|\ge|x|$ and collapse at this mark. This contradicts the first property. In the mixed case move the neighbor on the inserted radius out to the circle. Its direction stays fixed and the other neighbor is at distance at most $\sqrt2r$. The second property contradicts their negative dot product. Finally, if the vertex is $p$ itself with no strictly exterior vertex, the two neighbors have equal distances from $p$. At distance at most $r$ there is only one point at that distance on the truncated arc. At larger distances the neighbors and the opposite vertex are original, again impossible.

Fix one sufficiently small truncation. Approximate by simple polygons keeping shorter radial segments exactly and preserving the slabs. Interpolate finely with the straight pieces retained and erase loops within cells as in §3. The inner halves of the straight segments stay unchanged since the rest of the respective cells stays outside the smaller disk for sufficiently close interpolation. Portions in different cells outside these smaller disks are separated by compactness. Ray and endpoint exclusion persist. A positive limiting diameter contradicts exclusion for the fixed truncation and a collapsed limit would use only the incident straight piece and the ray, a pair of rays from one vertex as in §2.

Use the rectangle comparison of §2 with this ray exclusion, followed by the finite cancellation of §4. Sending the polygonal errors and the truncation radii to zero proves (2) in the absence of original endpoint squares, as required.

[Exact checks for the full endpoint sectors and the size bound](../SECTORS.md)
