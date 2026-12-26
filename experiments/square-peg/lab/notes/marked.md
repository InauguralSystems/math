# A55 · Marking the four triples of a square

Status: Proof draft

In [A54](suffix.md) one counts turns of a subarc about the missing fourth corner. Here we retain only certain crossings, using the order of turns about **two** punctures. A square on one side of the resulting test is distinguished by a condition on all four triples of vertices. We show that even absence of just these distinguished squares forces two connected families with complementary crossing parities.

## 1. A preferred lift for each triple

Let $p$ be a positive Jordan traversal, of period one. For three distinct parameters in positive cyclic order, write $P,Q,R$ for their images and put
$$
 g(P,Q,R)=\frac{Q-P}{R-P}\in Z=\mathbb C\setminus\{0,1\}.
$$
We regard $g$ as a function of the times. The slit domain
$$
 U=\mathbb C\setminus\big((-\infty,0]\cup[1,\infty)\big)
$$
is simply connected, for example by contraction along segments to $1/2$. Choose a copy $\widetilde U$ in the universal cover $\widetilde Z$. On the standard counterclockwise circle all the triple shapes are in the lower half-plane, so lift them into this copy. Deform the parametrized circle to $p$ through embeddings, lifting the triple shapes along the way. Such a deformation exists by the rescaled conformal maps and reparametrizations in A54 §2, using the continuous boundary extension at the last time. Call a triple **marked** if its lift for $p$ belongs to $\widetilde U$.

The choice of deformation does not matter. To see this, consider a loop of parametrized embeddings based at the standard circle. The triple shapes at the two ends are in the lower half-plane. The homotopy class of the resulting loop in $Z$, based by paths in that half-plane, is independent of the triple since the space of cyclic triples is connected. Cycling the three times replaces the shape by
$$
 T(z)=1-1/z.
$$
This map preserves the lower half-plane and cyclically permutes the three real intervals separated by $0,1$.

Here the fundamental group can be read on a graph with two vertices for the two half-planes and three edges for crossings of these intervals. For example, cover $Z$ by the two open half-planes each enlarged across the three intervals by a small open strip of variable half-width $\min(|x|,|x-1|)/3$ at real part $x$. Each enlarged half-plane is contractible by vertical deformation, and the intersection has three contractible components. The fundamental group is that of the indicated graph by van Kampen with a basepoint in each component, or by dividing paths into passages between half-planes and cancelling backtracks. In particular a transverse representative based in the lower half-plane has a unique reduced edge itinerary. An itinerary fixed by the permutation from $T$ must be empty since its first edge could not be fixed. Thus every loop of embeddings gives a trivial loop of triple shapes. Applying this to one deformation followed by the reverse of another proves independence.

For shapes in the lower half-plane, being marked is unchanged by cyclic permutation of the triple. Indeed the starting lift for the circle and its cyclic image agree under the lift of $T$ preserving the chosen copy of the lower half-plane. Homotopy lifting propagates this identity. The mark varies continuously as a discrete label as long as the shape stays in $U$.

For a polygon one may start the three times very close together on one edge. Such a triple is marked. One justification uses the polygonal ear deformation in [A41 §2](lifts.md) down to a triangle and then an equilateral triangle. Throughout each ear motion sufficiently short parameter intervals meet at most two successive edges. Their triple shapes avoid the two cuts, since three collinear points there must lie on a single straight portion in order. At the equilateral triangle use a convex deformation to a circle. Parametrize its boundary by outward ray angle about an interior point and take the radial functions of the Minkowski combinations with a centered disk. These convex boundaries converge continuously, and a cyclic triple on any of them is either positive or collinear in order when the points are confined to a sufficiently short parameter interval. Indeed a collinear triple lies on a supporting face, whose parameter length in angle is less than half a turn. Increasing reparametrizations do not change lifts at the corresponding points. A common small time bound works through these finitely many deformations by uniform continuity, so the small triples start on the preferred sheet. All triples on one edge then follow by connectedness.

## 2. Two crossing counts

Use the contacts of A54. Thus $a=p(s)$, $d=p(s+h)$, $b=p(s+uh)$ with $0<h,u<1$ and $b=a-i(d-a)$. Normalize by subtracting $a$ and dividing by $d-a$, so
$$
 A=0,\qquad B=-i,\qquad D=1,\qquad C=1-i.
$$
The suffix from $B$ to $D$ has normalized points $X=\alpha_{s,h}(v)$ with $u<v<1$. Intersect it with the ray
$$
 X=\rho(1-i),\qquad 0<\rho<\infty . \tag{1}
$$
At each hit, test the four chronological triples $ABX,ABD,AXD,BXD$ and keep the hit if all are marked. Their four shapes are respectively
$$
 \frac{1-i}{2\rho},\qquad -i,\qquad \rho(1-i),\qquad
 \frac12+i(1/2-\rho).
$$
They stay in $U$, including at the collinearity $\rho=1/2$. The retained set is relatively open and closed in the compact hit set. Compactness holds because the suffix avoids $A$, is bounded, and its two ends are off the ray.

At $\rho=1$ the four points form a positive cyclic square. Call such a square marked if all four triples are marked. This is invariant under cyclic relabeling by §1, since at a square every chronological triple has shape in the lower half-plane. Assume from now on that the curve has no marked square. The retained hit set splits into two compact parts, inward for $\rho<1$ and outward for $\rho>1$. Write $I,O$ for the respective degrees modulo two of
$$
 (v,\rho)\longmapsto \alpha_{s,h}(v)-\rho(1-i)
$$
localized to those parts. For transverse finite hits these are simply the parities of the numbers retained. The degrees are locally constant on contacts, even if some unmarked hits occur at $\rho=1$. Indeed all exclusions just used persist in compact parameter neighborhoods of each contact, by separation and continuity of the lifts. In a varying interval one can use $v=u+(1-u)w$ with $0<w<1$.

**Claim.** For every prescribed gap $h$, the marked contacts $ABD$ with $(I,O)=(0,1)$ have odd degree in $(s,u)$ for the contact equation $\alpha_{s,h}(u)+i=0$. So do the marked contacts with $(I,O)=(1,0)$. These are the only two possibilities for a marked contact. Each type has a connected family spanning all gaps. In particular either type must occur on each winding-one loop of chords.

This yields a sufficient test for a marked square. It suffices to exclude one type on a single such loop. On an arbitrary polygon the computation at a fixed gap can also be used without the global hypothesis, as discussed in §6.

## 3. The whole ray at one contact

First count on the entire ray, allowing hits at $\rho=1$ during the argument. If $ABD$ is unmarked no hit is retained. Otherwise we show that the degree modulo two on the entire ray is one.

Keep the three times fixed. Take a deformation from the standard circle to the given curve through positive embeddings. Normalize throughout so that $A=0,D=1$. We may arrange that the starting circle has $B=-i$ too. Indeed choose a positively oriented circular parametrization with these three values by increasing reparametrization. Its triple shapes are all in the lower half-plane. The moving point $B(t)$ now describes a loop based at $-i$ in $Z$, where $t$ denotes deformation time. Its lift starts and ends at the same point of $\widetilde U$ by the mark on $ABD$, so the loop is null-homotopic.

Modify the deformation to keep $B=-i$ throughout. Take a null homotopy of the loop relative to its two ends. Its compact image stays a positive distance from $0,1$. Divide the contraction time into finitely many steps with uniformly small displacement. At each step move the old point to the new one by a homeomorphism supported in a small disk away from $0,1$, continuously in $t$. For example add the displacement times a Lipschitz cutoff equal to one at the old point and zero off the disk, with the added function of Lipschitz constant below one. This is a homeomorphism by the contraction mapping theorem for its inverse equation. It is the identity at both ends of the loop. Composing the steps gives the required deformation fixing all three vertices. The lifted marks at the end still agree by §1.

During this deformation the retained degree on the entire ray is invariant. The suffix stays uniformly away from $A$ by compactness and injectivity, its image remains bounded, and neither end is on the ray. No hit can change its mark along the zero set since all four shapes stay in $U$. On the starting circle the arc from $B$ through $C$ to $D$ has exactly one transverse hit, at $C$, with every triple marked. Thus $I+O=1$ modulo two for a marked contact on the original curve with no marked square.

## 4. The restricted mixed degree

Include the contact equation and vary $(s,u,v,\rho)$ at a fixed $h$. Use the two complex residuals
$$
 \alpha_{s,h}(u)+i,\qquad \alpha_{s,h}(v)-\rho(1-i). \tag{2}
$$
Use only retained zeros with $\rho>1$. The same argument below works with $0<\rho<1$.

Compactness is uniform on any compact band of gaps. The times $u=0,1$ are excluded by the first equation and $v=u,1$ by the second on the contact set. At $\rho=0$ a simultaneous zero would return to $A$ after the distinct hit $B$ and no later than $D$, impossible. The radius is bounded at all solutions. On $\rho=1$ an unmarked square is separated from the retained zeros by the lift test. Thus on either range retained zeros form a compact isolated set as long as there are no marked squares. The same reasoning applies to a compact family of embeddings, lifting the shapes continuously along the family.

Choose smooth positive approximations along the deformation of A54 §2, taking a tail converging uniformly to $p$. One can approximate the lift of the boundary circle homeomorphism by smooth convolution and mix in a vanishing multiple of the identity to ensure strictly positive derivative. This gives a continuous family up to the limiting embedding. On this tail all marked squares must eventually have their parameters in a single interval shorter than any prescribed positive length, one interval for each square. Otherwise a subsequence limits to a noncollapsed square, still marked by continuity of the four lifts. This uses only absence of **marked** squares on $p$. In particular for fixed $0<h<1/2$, the restricted degree on $p$ equals that on a sufficiently close approximation $P$ with all marked squares confined to intervals shorter than $h/2$.

On $P$ the quotient degree of the marked positive cyclic squares is odd. Use the compact deformation of regular embeddings to the noncircular ellipse as in A54 §2. On the full positive cyclic square locus every triple lies over the lower half-plane, so the mark condition cuts out a relatively open and closed subset invariant under cyclic relabeling. Strict local progress in a projection excludes collapse uniformly throughout the deformation. The unique square orbit of the ellipse is transverse and marked, since the stretch from the circle preserves strict convexity and all cyclic triples along it have shapes in the lower half-plane. Excision and homotopy invariance give the assertion.

Use the gap as a fifth variable, from a tiny positive gap to $h$. Initially there are no contacts on $P$. The only face besides the two gap faces that can contribute is $\rho=1$. At that face exactly one labeling per marked orbit contributes by the span argument of A54 §2. Its total degree is one modulo two. Indeed the four marked conditions select a clopen subset of the compact zero set on the prism even at $\rho=1$. Isolate it from the other zeros and apply the boundary-degree argument there. The restricted mixed degree at $h$ is therefore one. Returning to $p$ and varying the gap proves this for all $0<h<1$.

## 5. What the degrees force

The product calculation in A54 §3 applies to (2) with these additional restrictions. Near each contact take open neighborhoods of the retained fiber zeros with compact closure inside the radial range and zero-free fiber boundary, separated from the unretained zeros. For nearby contacts the same neighborhoods capture precisely the retained zeros by compactness and the lift test. This also works after small perturbations of just the first equation, since the open tests on shapes in $U$ are locally constant there and the relevant exact shapes stay in a compact subset of $U$. Perturb to finitely many regular roots near the compact contact set. Freezing the base argument in the second equation near each such root gives the sum of contact degrees weighted by $O$ as in A54. Thus the marked class with $O=1$ has odd degree. Using the inward range gives the same conclusion for $I=1$, and §3 makes these complementary types.

Continuing each type as in A54 §4 gives connected families spanning all gaps and the winding-one loop assertion. If there are no ordered squares of any kind one may further fix the ordinary suffix winding on each selected family. We do not infer that those two ordinary windings have different parities.

On each connected family spanning all gaps, the two endpoints $a,d$ together visit all but at most two boundary points. For a point missed by both, membership in the open forward arc is constant by connectedness. At most one missed point can always belong, by the gaps tending to zero. At most one can always fail to belong, by the gaps tending to one. Neither endpoint is required to traverse the full curve separately.

### A passage beyond the missing corner

At a contact with $O=1$ rotate the outward part of (1) about $C$ through the rays
$$
 X=C+t e^{i\theta},\qquad t>0,\quad -\pi/2\le\theta\le0 .
$$
The quadruple $A,B,X,D$ remains strictly convex in positive order. The endpoints $B,D$ miss every ray and no retained hit is possible at $t=0$. Thus the count stays odd. Compact separation as in A54 §4 gives a connected set of retained hits reaching both extreme angles. Its projection to the suffix parameter is an interval staying in the closed quadrant, missing $C$ and meeting both bounding rays. Between a last hit of one ray and the next hit of the other we get a passage with open part in $\Re X>1,\ \Im X<-1$.

The outward diagonal hit puts $C$ in the interior of the triangle with vertices $B,D,\rho(1-i)$ and hence in the interior of the suffix hull. At the same time each of the arcs $AB,BD,DA$ in traversal order, closed by its chord, has winding **zero** about the remaining vertex of the triangle $ABD$. This follows immediately by the deformation fixing these three points in §3. The three windings are zero on the circle, and the loops never meet their observers. Thus one winding-one loop of chords on which every contact either fails this hull test or has a nonzero one of these three windings would force a marked square.

### Real angular equalities

Let $\beta(r,t)$ be a continuous real lift in radians of the direction $p(t)-p(r)$ for $r<t<r+1$. This strip is contractible. Use subscripts for the increasing time representatives. Marking gives
$$
 \beta_{ab}-\beta_{ad}=-\pi/2,\qquad \beta_{bd}-\beta_{ad}=\pi/4 .
$$
For any retained diagonal hit or point of the passage, let $x$ denote its original image and $X$ its normalized coordinate. Then
$$
 (\beta_{ax},\beta_{bx},\beta_{xd})-\beta_{ad}(1,1,1)
 =(\arg X,\arg(X+i),\arg(1-X))
$$
using principal arguments. On a marked triple of shape $z$ the first and second directed side angles minus the angle of the whole chord are the principal arguments of $z$ and $1-z$. They agree on the circle and extend uniquely as lifted arguments on the preferred copy of $U$. Apply this to $ABD,AXD,BXD$. For the middle entry use $\arg((X+i)/(1+i))+\pi/4=\arg(X+i)$ in the stated region. These are real equalities including the turn count.

## 6. A finite version

The [checker](../MARKED.md) reads a mark by crossing the two exterior real cuts. Starting in $U$, a path ending in $U$ returns to the preferred copy exactly when the cut word freely reduces to the empty word. In the two-vertex graph of §1 this amounts to contracting the edge for $(0,1)$ as a spanning tree. The other two edges give free generators. On a polygon start with $Q,R$ just after $P$ on the same edge, move $R$ forward to its target, then $Q$ to its target. This starts at a marked triple and gives a particular path for calculating the lift. Ratios are tested by determinants and dot products.

For a fixed gap on a polygon with no square at that gap, count the retained outward intersections with the local contact weights. Their total parity equals the number, with local degrees, of marked positive cyclic **labelings** of span below the gap. The prism proof starts at zero outward count on a sufficiently short arc of one or two edges. At a contact on such an arc, either $B$ is on the last edge and the suffix is straight, or the bend is on the ray from $0$ through $-i$ and the suffix stays in $\Re X\le1$. Neither permits an outward hit on (1). The face $\rho=1$ therefore gives the stated count. An isolated square with all four vertices in open edges has degree one modulo two by the affine equations there.

The infinite-curve result is a necessary condition for the absence of a marked square. There is no general exclusion of either type of contact here.
