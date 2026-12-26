# A53 · Endpoint directions with large clockwise sweeps

Status: Proof draft

This is a one-sided extension of [the endpoint sectors argument, A52](sectors.md). The ordering of visits permits a clockwise angular sweep at an endpoint up to a full semicircle. Even the slab perpendicular to the chord can be dropped. We use the radial truncation idea of A52 §6.

## 1. A hereditary cover condition

Take a positive Jordan traversal. Suppose each parameter is interior to some proper closed interval $I$ with the following property at **both** endpoint images $p$. The directions from $p$ to the rest of the arc lie in a closed semicircle. Take arguments $\alpha_p$ in the corresponding real interval of length $\pi$. For times $s<t$ on $I$ distinct from the time of $p$, require
$$
 \alpha_p(t)-\alpha_p(s)\le\pi/2.                                    \tag{1}
$$
Use the positive traversal order for both endpoints, including when $p$ is the final vertex. The assertion is existence of a counterclockwise square in traversal order. If (1) is strict on every pair at equal positive distance from $p$, the side bound (2) of the endpoint sectors note holds for any finite such cover. More generally the same bound holds provided no interval component used below has a square on the original traversal using an endpoint. The original sectors argument still supplies the bound in its own non-strict case.

Every endpoint sector of aperture $\pi/2$ meets this test. The converse fails even locally. Visit
$$
 (0,0),\quad (-1/10,1),\quad (1/10,-1/10),\quad (1,0)
$$
by straight segments. From the first endpoint the direction decreases from just above $90^\circ$ to $-45^\circ$ before increasing to zero. From the other endpoint the directions span less than $90^\circ$. At the first endpoint the two extreme rays both contain points at distance $\sqrt{2}/10$, with negative mutual dot product. The arc also leaves the slab perpendicular to its chord. This illustrates the directional condition on one arc. Establishing a cover is a separate task.

## 2. More general local hypotheses

Fix a finite cover and the list of closures of components of all nonempty open intersections as in the endpoint sectors note. On each such component normalize the initial and final points to $p=(0,0)$ and $q=(1,0)$ by a direct similarity. The following weaker hypotheses suffice, to be checked component by component.

* There are two inward unit normals $u,v$ with $\arg u\in[0,\pi/2]$, $\arg v\in[\pi/2,\pi]$ such that $u\cdot(X-p),v\cdot(X-q)\ge0$ on the arc.
* For the arguments in the semicircles centered on these normals, (1) holds at each endpoint for chronological pairs whose positive distances from that endpoint have ratio in $[1/\sqrt2,\sqrt2]$.

To see that §1 implies these conditions, inherit the initial endpoint's argument interval from a covering interval supplying that end. Subtract the argument of $q-p$ from its arguments. The range has width at most $\pi$, contains zero and has minimum (infimum) at least $-\pi/2$ by (1) with the final time of the component. Thus the whole range lies in a semicircle centered at
$$
 \max(0,\sup\alpha_p-\pi/2)\in[0,\pi/2]
$$
in the normalized lift. Similarly, shift the final endpoint's inherited arguments to put the direction $p-q$ at $\pi$. The supremum is at most $3\pi/2$ by (1) with the initial time, and a valid center is
$$
 \min(\pi,\inf\alpha_q+\pi/2)\in[\pi/2,\pi].
$$
Neither recentering changes the signed differences of the chosen lifts. This argument does not require that the two endpoints come from the same covering interval.

## 3. Two outward rays

Extend the arc by the rays $p-su,q-tv$ for $s,t>0$, in traversal order from the initial ray inward, then along the arc, then outward along the final ray. The rays are disjoint by abscissa and miss the arc by the support inequalities. No ordered counterclockwise square can touch a strict ray.

First, two vertices on one ray are necessarily consecutive, as three collinear vertices are impossible. The other side has both projections on the corresponding inward normal strictly behind the endpoint, excluding any vertex on the arc. With two vertices on each ray, opposite side directions would require $u=v$. This is possible only for two downward vertical rays. A square in that order is clockwise since its left side runs upward. This case is excluded as well.

Next suppose there is one point $R$ on the initial ray and one $S$ on the final ray. Write the square in order $R,A,B,S$. Then
$$
 A-R=B-S=-J(S-R)
$$
where $J$ is a positive quarter turn. This vector has strictly negative ordinate by the abscissae of $R,S$. Its dot products with *both* $u,v$ must be strictly positive by the support inequalities. This is impossible because $u_x\ge0$, $v_x\le0$ and both ordinates are nonnegative.

Finally take just one ray point $R$, with the other three points encountered in chronological order $X,Z,Y$ along the arc. The square order is $R,X,Z,Y$ for either choice of ray. Center coordinates at that endpoint and use its inward normal as positive horizontal axis. Then $R=(-s,0)$ and
$$
 X=(A-s,-B),\qquad Y=(B-s,A),\qquad A,B\ge s>0 .
$$
Indeed $Y-R=J(X-R)$, and both horizontal projections are nonnegative on the arc. The signed rise of argument from $X$ to $Y$ exceeds $\pi/2$, since they lie on opposite sides of the horizontal axis in the right half-plane and
$$
 X\cdot Y=s^2-s(A+B)<0 .
$$
Their radii are comparable as in §2. When $A\ge B$, $|X|\le|Y|$ and
$$
 2|X|^2-|Y|^2=(A-2s)^2+(B-s)(B+3s)\ge0.
$$
Exchange $A,B$ for the other case. This contradicts (1).

An ordered square using an actual endpoint of the unextended arc has its two neighbors in this same chronological order. They have equal positive distances and a signed rise of exactly $\pi/2$ in the indicated semicircle. Thus strictness for equal distances excludes such squares.

## 4. Local parity without a diameter cutoff

Let the arc now be a simple polygon satisfying the two support inequalities and having no ordered counterclockwise square on the extended arc touching a strict ray or either endpoint. Truncate the rays at $R=p-Lu,S=q-Lv$, with the arc and its chord in the disk of radius $H\ge1$ about zero and $L>10H$. Close from $S$ horizontally to $x=2L$, vertically up to height $2L$, across the top to $x=-2L$, down to the height of $R$, and horizontally to $R$. This is simple and positively oriented. The closing portion stays at distance at least $L$ from zero. The same holds for the corresponding polygon with the arc replaced by its chord.

Interpolate the arc to its chord in the same clock. Support inequalities are retained, but simplicity of the interpolant is unnecessary. Count configurations with at least one time in the **open closing portion**, excluding its two endpoints. This is an open test on the ordered cyclic quotient. No zero meets its boundary. Indeed a boundary zero would have all vertices on the extended arc and at least one at $R$ or $S$. A positive square with at least two vertices on the moving part has diameter at most $2\sqrt2 H$, too small to touch either tip. Otherwise at least three vertices are strictly on the rays, excluded by the first paragraph of §3, which uses only the supports. A collapsed zero at a tip is impossible since a tip has just one preimage and the times are distinct.

For uniform compactness in this test, a sequence of zeros approaching a time collision has diameter tending to zero by the square equations. At least one time limits to the closed closing portion, disjoint from the entire moving part. The fixed closing portion together with the truncated rays is a simple polygonal arc. Thus all four times must limit to the same parameter there. A small parameter neighborhood meets only one edge or two incident rays, which cannot contain a positive square. This proves compactness and excludes collisions throughout the homotopy.

Consequently the closing count is unchanged. At the chord end it is the entire count. The chord alone carries no square, the first two ray cases of §3 are excluded by support, and with only one ray point the other three vertices would be collinear. The resulting total is odd. At the original polygon end the total is also odd and the remaining squares are exactly those with all times in the original open arc. Hence their mod-two local count is zero.

Here the parity computation is on traversal-ordered counterclockwise orbits. The ear deformation to the equilateral triangle in [A41 §2](lifts.md) works verbatim after restricting to this open-and-closed component of the distinct-time space. All three equilateral solutions occur in that order. Under cyclic shift the square residual transforms by $(-1,-i)$ on its two complex entries, as in the endpoint sectors note.

## 5. Approximation and cancellation

If the original arc of any component already contains an ordered square using its endpoint, existence is proved. Otherwise perform the radial truncations of the annular variant at all finitely many marks before polygonal approximation. Use disjoint small disks about their images, replacing the initial portions from each mark up to the last exit on the incident cells by radii. The truncated traversal remains simple, converges uniformly and preserves every support inequality by convexity. The choices can be made simultaneously since, as disk radii tend to zero, visits concentrate at the corresponding mark in parameter by injectivity.

For all sufficiently small truncations there is no ordered counterclockwise square on any extended component touching either an endpoint or a strict ray. To see this, the two-ray and repeated-ray cases are excluded by support alone. All remaining candidates have at least three vertices on a bounded arc, hence bounded diameter. A subsequence of positive limiting diameter would contradict §3 or the absence of original endpoint squares. A collapsing exception must converge to an endpoint and the other points of the arc there are original beyond its disk or belong to its radius. For just one strict ray point, use the neighbor pair $X,Y$ of §3. If one neighbor is on the modified radius, move it outward to the original circle contact. The chronological order of the two points is preserved, their angular difference is unchanged and their distances are even closer in ratio. Both cannot be on the radius because the angle rise exceeds $\pi/2$. Thus the same contradiction to (1) holds. For an endpoint square the two neighbors are at equal radii. At or below the truncation radius there is only one point of the arc at each such positive distance, and above it all three other vertices are original. This excludes the remaining case.

Now fix a sufficiently small truncation. Approximate by simple polygons preserving marks and shorter radial pieces. One may use the loop erasure proof in §3 of the endpoint sectors note with the finitely many closed supporting half-planes on each cell. Fine interpolation preserves them by convexity. Outside the marked disks different cells are compact and disjoint. Keeping the radii and interpolating the rest sufficiently closely ensures that their inner halves survive the within-cell loop erasures. Different cells stay disjoint except at their shared marks by first isolating those inner radial pieces and using compact separation on the remaining portions. Under sufficiently close such approximation there are still no ordered endpoint or ray squares on any extended component. A positive limit would contradict the fixed truncation, and collapse at an endpoint would use only the fixed straight radius and the exterior ray, which cannot carry a square.

Apply §4 on all the component arcs and the finite inclusion-exclusion argument of the endpoint sectors note. If every ordered counterclockwise square were short, with all circular time distances below the least gap of the marks, each square would be counted in an odd number of these even local tests. The compact solution set splits into relatively clopen membership patterns because all endpoint squares were excluded. Thus odd total parity gives a square with a separated pair. Let the approximation errors and truncation radii tend to zero. This proves the claimed bound whenever the original endpoint alternative did not already give existence.


## 6. Testing a polygon

For an open polygonal arc with one endpoint at the origin, if all nonzero vertices lie in one closed semicircle of directions then so does every nonzero point. On any segment missing the origin the angle in that semicircle is monotone or constant, by the constant sign of the determinant of the position and the velocity. The segment adjacent to the origin has constant direction away from zero. Consequently the largest increase in the argument in traversal order is attained on a pair of nonzero vertices, allowing repetitions. In particular a strict upper bound below $\pi/2$ for vertex pairs gives strictness even for interior contacts.

A semicircle can be sought among those starting at a vertex direction. Rotate any admissible closed semicircle of directions until its initial ray first reaches a used direction, keeping the chosen angular order. Within such a semicircle a positive increase strictly between zero and $\pi$ can be detected by a positive determinant, and exceeds $\pi/2$ exactly when the dot product is negative. Opposite directions require checking which endpoint ray is first, since their determinant vanishes.

The [finite checker](../SWEEPS.md) implements the full chronological test in §1. The condition is sufficient. The proof gives no way to choose these intervals on every Jordan traversal.
