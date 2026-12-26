# A58 · Where is the missing corner relative to the lifted disk?

Status: Proof draft

The line used in [A56](fiber.md) bounds a particular lift of the Jordan interior. Tracking the other two boundary arcs of that lift separates two ways in which the outward count can be one. Either the fourth corner is inside this lifted disk, or a second arc has to pass beyond the corner while staying strictly inside the hull of the suffix.

## 1. Four possible locations

Let $p$ be a positive Jordan traversal of period one. Use a marked triangle as in [A55](marked.md) and normalize
$$
 A=0,\qquad B=-i,\qquad D=1,\qquad C=1-i.
$$
Write $x,y,z$ both for the successive open boundary arcs $AB,BD,DA$ and for their time gaps, with $x+y+z=1$. The suffix is $y$. Here assume $C$ misses the **whole** boundary. Later this is guaranteed by excluding squares in all orders.

In the universal cover $V$ of the plane punctured at $A,B,D$, choose the point $\widehat C$ over $C$ used to base the whole diagonal in A56. The normalized lift of $y$ faces a unique lift $H$ of the open Jordan domain on its interior side. To see this, lift a closed disk chart for the Jordan region after deleting its three boundary parameters at $A,B,D$. The remaining parameter space is contractible. Its image in $V$ is a copy of the region with three points removed. This copy is relatively closed in $V$, since convergence upstairs forces convergence downstairs away from the three punctures. Its interior projects homeomorphically onto the open Jordan domain. Prescribing the lift of one point on $y$ fixes the entire copy.

Denote the three boundary lines of $H$ by $\widehat x,\widehat y,\widehat z$. Each is a properly embedded line in a plane. The three open sides opposite $H$ are disjoint. Indeed each line lies on the $H$ side of either other line since it belongs to the closure of $H$, and the opposite side of the first line is connected and approaches that line. These three sides and $H$ exhaust the complement of the three lines. For instance take a path from $H$ to a point outside its closure and consider its last exit from the closure. Near that exit only one boundary line is present and the exterior of the closure is locally on its opposite side.

Give the contact state $I$ if $\widehat C\in H$ and state $X,Y,Z$ if $\widehat C$ is across $\widehat x,\widehat y,\widehat z$ respectively. State $I$ implies actual interior membership. An interior point downstairs can also lift to another copy of the disk.

Consider the outward probe
$$
 C+t e^{i\theta},\qquad t\ge0,\qquad -\pi/2\le\theta\le0
$$
lifted from $\widehat C$. Its sufficiently far tail lies on the $Y$ side. This holds on the circle, where the ray leaves the disk across the suffix at $C$. Transport the three lines by the fixed-triangle deformation of A55 §3. It can be taken through closed disk charts. Indeed the conformal circles there use the restrictions of a conformal map on the whole smaller disks, with the limiting boundary extension. Increasing clock changes extend radially, and the normalizations and supported corrections are plane homeomorphisms. Thus the lifted interior and its three lines continue together, with the prescribed final suffix lift by A56 §1. A single far truncation avoids all these bounded projected disks. Its sides relative to the three lines cannot change. Equivalently, its intersections modulo two along a path from a moving interior point are constant for each line.

With the sign convention of A56 the three signed intersection counts on this lifted probe are therefore
$$
\begin{array}{c|rrr}
 \text{state}&\widehat x&\widehat y&\widehat z\\\hline
 I&0&1&0\\
 X&-1&1&0\\
 Y&0&0&0\\
 Z&0&1&-1
\end{array}                                                     \tag{1}
$$
Indeed a crossing out of the disk is positive, a crossing into it negative. For a single proper line just the initial and final sides determine its signed sum. All counts are independent of probe angle. States are locally constant on marked contacts with $C$ off the curve. One can continue the three lifts locally from the normalized suffix using a fixed disk chart downstairs, moving its three marked parameters by small increasing clock changes. The compact portions relevant to intersections stay away from all three punctures, so ordinary local lifting and the isolation argument of A56 apply.

## 2. A second passage

In state $X$ every outward ray meets $\widehat x$ and then $\widehat y$ in strictly increasing radial distance. In fact **every** hit of $\widehat x$ is followed farther out by a hit of $\widehat y$, since the first line is on the $H$ side of the second and the tail is on the opposite side. State $Z$ has the same property with $\widehat z$ in place of $\widehat x$. On the diagonal this gives projected points
$$
 P=t(1-i),\qquad Q=u(1-i),\qquad 1<t<u,
$$
with $P$ on the indicated side arc and $Q$ on the suffix.

Both arcs have passages through the quadrant $\Re W>1,\ \Im W<-1$ with ends on its two bounding rays. This follows by the compact continuation in the angle from A55 §5, using each nonzero entry of (1). Indeed the coincidences with the specified lift give a compact set since the arc ends, probe origin and far truncation are excluded. Nonzero degree forces a connected subset spanning the angles by separation and homotopy invariance. Its projection to the arc is an interval of hits. Extract a subinterval between the two boundary rays with all intermediate points strictly in the quadrant.

The whole selected passage on $x$ or $z$, including its two ends, lies strictly inside the convex hull of the closed suffix. Indeed $C$ is interior to the triangle $B,D,Q$, and each selected side hit is strictly between $C$ and a farther suffix point on its ray.

There is also an exact winding test. For each such selected side hit $P$ the suffix closed by $D\to B$ has winding **one** about $P$. This holds even for an individual preferred side hit outside the selected passage. Follow its boundary time in the fixed-triangle deformation of §1, starting at a point $P_0$ of the corresponding circular arc. The change of argument on the moving suffix about this moving observer is a continuous real lift of the angle of
$$
 (D-P)/(B-P)
$$
as the observer moves. Initially it equals the principal straight-chord change from $B$ to $D$, since the circular segment cut off by the suffix misses $P_0$.

The observer path is homotopic relative to its ends in the punctured plane to the straight segment from $P_0$ to $C$ followed by the outward probe to $P$. Indeed the first segment runs through the original disk interior and ends on its preferred suffix lift. The second ends at the specified lifted hit, exactly where the transported observer ends. Equality of lifted endpoints in the universal cover proves the path assertion. The segment meets the open chord $BD$ once, going from its left side to its right side. At this crossing the principal chord change switches from near $+\pi$ to near $-\pi$. The continuous lift gains $2\pi$ relative to the principal value, and the outward probe does not cross back. Thus closing the final suffix by the straight return gives winding one.

## 3. Prescribing any of the three gaps

Now suppose the curve has no square in any order. For $e=x,y,z$ and $S=I,X,Y,Z$ let $m_e(S)$ be the contact degree modulo two for the marked triangles in state $S$ with gap $e$ fixed at any one value in $(0,1)$. Use the shape equation
$$
 (B-A)/(D-A)=-i
$$
before normalization. Its two variables are one starting time and the split ratio of the other two gaps in cyclic order. On compact bands for $e$ all three times at solutions stay apart, since if two images coincide the triangle equations force all three to coincide. The mark and state isolate compact parts. The degree is independent of the gap value by homotopy invariance. A nonzero entry forces a connected family spanning all values of that gap as in [A54 §4](suffix.md). The mod-two count also persists on any odd-winding loop of the corresponding directed chords by the same pullback argument.

We have
$$
 \begin{aligned}
 (m_x(Y),m_y(Y),m_z(Y))&=(1,0,1),\\
 \sum_{S\in\{I,X,Z\}}(m_x(S),m_y(S),m_z(S))&=(1,0,1),\\
 m_x(S)+m_y(S)+m_z(S)&=0\qquad\text{for each }S .
 \end{aligned}                                                  \tag{2}
$$
For $e=z$ the first two assertions are exactly A56 §4 at forward gap $1-z$, by (1). For $e=x$ reverse the traversal and reflect the plane. In our normalized triangle the reflection is $W\mapsto-i\overline W$, which exchanges $B,D$ and fixes $A,C$. Take the new triangle in the order of the reflected $A,D,B$. Its gaps are $z,y,x$. The mark is preserved by applying reflection and reversal to the fixed-triangle deformation from a circle, and the inverse transformation gives the converse. The normalized suffix lift is preserved under this correspondence by uniqueness in A56, since the diagonal is fixed and both orientations are reversed. Thus $Y$ is unchanged, and $X,Z$ exchange. The contact equations have equal local mod-two degrees under this correspondence. In the shape coordinate $w$ the change is $w\mapsto 1/\overline w$, locally a homeomorphism fixing $-i$. This proves the $x$ assertion.

For the last assertion use the three-time domain with all gaps at most $1-\epsilon$, for $0<\epsilon<1/2$. There are no solutions near the collision faces. Truncate there as well. There is an open neighborhood isolating the marked zeros in state $S$ from all the other zeros. The sum of the degrees on the three end faces $e=1-\epsilon$ is zero, by the boundary degree argument for the two-real-equation map on this three-dimensional domain. Equivalently, after a small regular perturbation on an isolating neighborhood the compact solution one-manifold has evenly many ends. The truncations introduce no new ends. This gives the last assertion and hence the remaining $y$ entries.

## 4. Interior contacts or nested passages

For either of the two adjacent gaps $x,z$, (2) forces at least one of the following on any odd-winding test loop.

1. There is a marked triangle in state $I$. Then $C$ is interior, and the two sides $AB,DA$ are weak chords in the sense of [A4](free-group.md). For both, the comparison word in that test is trivial.
2. There is a marked triangle with a second passage as in §2. In particular every ray from $C$ in the indicated quadrant has two **ordered** hits, first on the same chosen side arc and then on the suffix. The suffix has winding one about each of the preferred side hits.

For the word assertion, join $B$ or $D$ to $C$ through the interior and compare to the straight side. In the deformation of §1 use a path of observer parameters in the closed disk chart from the initial circular parameter of $C$ to the final interior preimage of $C$, interior at intermediate times. The projected observer path begins and ends at $C$ and lifts from $\widehat C$ back to $\widehat C$, since its final point is in $H$. Thus it is null-homotopic in the plane minus the three vertices. Join the fixed boundary parameter of $B$ or $D$ to the varying observer parameter by open interior paths in the chart, using straight chords of the parameter disk. These paths deform the initial straight side up to homotopy, with the observer endpoint tracing a null loop. Forget the puncture at the chosen boundary endpoint. The final path therefore agrees with the straight side up to homotopy relative to its ends in the plane minus the two remaining punctures, as claimed.

In particular a loop excluding both second passages forces an interior family spanning that adjacent gap. Such a family then has a second gap with odd degree in the same state, by the last line of (2). The spanning continua for two different gaps may be different. If all three interior degrees vanish, every prescribed value of either adjacent gap forces a second passage. When in addition one kind of second passage has odd degree for the middle gap $y$, so does the other kind by (2).

The [finite computation](../CHAMBERS.md) compares the preferred three signed counts with the actual inside test. For a polygon it follows the boundary between hits with small detours through the interior at the intervening punctures. This gives the three lines of the same disk by §1. A state applies to an entire connected component of marked contacts at the prescribed gap if that component has no fourth-corner hit in any order. The global identities (2) require the hypothesis on the whole traversal. We have no general argument excluding the two alternatives.
