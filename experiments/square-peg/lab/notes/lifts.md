# A41 · Open paths winding near a nonconvex loop

Status: Proof draft

A long winding near a loop can force a square even when there is no point from which the loop is a radial graph. The key question is whether a labelled inscribed square can move all the way around the reference loop. We give an exact finite test for polygons.

## 1. The obstruction

Write $\gamma:\mathbb R/\mathbb Z\to K\subset\mathbb C$ for a positive Jordan traversal, and fix a point $o$ inside. A labelled square consists of four distinct parameters $v=(v_A,v_B,v_C,v_D)$ whose images are the vertices of a positive-size square in counterclockwise geometric order. We impose no order of visits on the curve. Let $Z$ be the space of all such $v$.

**Polygon theorem.** Let $K$ be a simple polygon. Assume there is no closed path in $Z$ on which $v_A$ makes a nonzero net number of laps. Then there exist $\eta,\ell>0$ and $M<\infty$ such that every continuous path in the open $\eta$-neighborhood of $K$ whose lifted argument about $o$ has oscillation at least $M$ turns contains a square of side at least $\ell$.

Thus if square-free paths approach the polygon and their winding oscillations tend to infinity, the polygon carries a closed family of labelled squares. In fact we can choose a **simple closed family making one net lap**. Each label visits every boundary point and the squares attain every direction. This conclusion requires only that the paths stay close to the polygon. They may reverse direction or intersect themselves. Their endpoints are free.

**Regular curves.** For a regular $C^1$ Jordan curve the same sufficient condition is that $v_A$ admit a continuous real lift on $Z$. Failure of this condition forces closed paths of nonzero net winding in every open neighborhood of $Z$ in parameter space. We do not infer the existence of such a path in $Z$ itself in this generality.

In particular the conclusion forcing a square holds for either class if the curve has finitely many squares, misses a square direction or has a point lying on no inscribed square. Compare the convex case of [A34](directions.md), where two turns suffice under the direction hypothesis. Here the winding threshold can depend on the reference curve and $o$.

## 2. Compactness and parity

Use the equations
$$
 F(A,B,C,D)=(A-B+C-D,\ B-D-i(A-C)) .
$$
Their zeros are counterclockwise squares or quadruples at a single point. Under the cyclic shift $T$ to $(B,C,D,A)$ the residual transforms as $(u,w)\mapsto(-u,-iw)$. Put $G(v)=F(\gamma(v_A),\ldots,\gamma(v_D))$. Away from time collisions we may use the mod-two degree of the resulting section on the cyclic quotient, as in [L5](../../../../lemmas/topology/L05-isolated-parity.md).

For a simple polygon the positive solutions form a compact set. A small enough parameter interval sees only one edge or two rays from a shared vertex. Such a set contains no square. Three vertices cannot be collinear, and two on each ray would require parallel opposite sides or two diagonals meeting in their relative interiors. Compactness and injectivity therefore exclude a sequence of squares of sizes tending to zero.

The total degree on the quotient is odd. Here is a deformation argument including nongeneric polygons. Remove redundant collinear vertices, then take a triangulation and an ear. Move its tip linearly to the midpoint of the diagonal across the ear, keeping the parameter subdivision fixed. This preserves simplicity including at the last instant, by the empty ear triangle and the interior diagonal. The short-interval argument still applies uniformly. Indeed any sequence collapsing in size has a convergent time and parameter subsequence, and at the limit all four parameters coincide by injectivity. A single short parameter window works for the whole deformation. Drop the new redundant vertex and repeat, allowing an increasing polygonal reparametrization between stages. This reduces to a triangle, which deforms to an equilateral triangle by an orientation-preserving affine isotopy. Throughout, the positive zeros remain uniformly away from collisions, so L5 transports the quotient degree.

There are exactly three geometric squares in the equilateral triangle. Two vertices must share a supporting side and hence form a square side. The opposite pair must be the endpoints of a parallel section at distance equal to its length. The section length decreases linearly from the base to zero, giving one solution per base, with all four vertices in open edges. Each labelled solution is isolated in an open product of edges. Its equations there are affine in edge times, so the linear part is invertible. Each orbit counts once.

For a regular $C^1$ curve interpolate linearly to a sufficiently fine inscribed polygon in the given clock. On all sufficiently short parameter windows, all forward chords throughout the interpolation lie in a common cone of half-angle strictly below $\pi/4$. Indeed use continuity of the nonzero tangent on slightly enlarged windows to include the mesh segments meeting them, then integrate the velocities. This excludes local collisions and perpendicular chords, hence squares in a window. Compactness away from the parameter diagonal gives injectivity on the remaining pairs for fine mesh. The same compactness and parity argument applies.

## 3. Choosing just one labelling

More generally suppose we have a compact cyclically invariant **isolated group** $S$ of positive solutions of odd quotient degree and a continuous real lift $\lambda$ of $v_A$ on $S$. In §2 we take the entire positive locus when the lift exists. This part also works for any Jordan curve with such a group.

Extend $\lambda$ continuously as a real function to the parameter torus by Tietze's theorem. In a neighborhood of $S$ its reduction modulo one differs from $v_A$ by less than a quarter turn. Correct by the unique small signed difference to get an actual lift there. By intersecting cyclic translates and shrinking, choose an invariant open neighborhood $V$ of $S$ whose closure lies there, avoids collisions and contains no other zeros.

At every point of $\overline V$ the four numbers $\lambda(T^jv)$, $0\le j<4$, are distinct because their reductions are distinct parameters. Select the representative at which the least value occurs. This gives a continuous section of the quotient. In particular
$$
 U=\{v\in V:\lambda(v)<\lambda(T^jv),\ j=1,2,3\}
$$
has no boundary zeros. The ordinary mod-two degree of $G$ on $U$ is the odd quotient degree, since the chosen sheet trivializes the section there. The four lifts $\lambda_j(v)=\lambda(T^jv)$ on $\overline U$ have bounded ranges.

## 4. Transferring the degree to an open path

Take a closed annular collar of $K$ avoiding $o$, with $K$ in its interior. By Jordan–Schoenflies there is a projection $\pi$ from that collar to the parameter circle with $\pi(\gamma(t))=t$, given by projection in annular coordinates. On the collar the polar angle about $o$ in turns differs from $\pi$ modulo one by a continuous real function $h$, since both circle maps have degree one on the core. Also
$$
 \sup_{\operatorname{dist}(z,K)<\eta}|z-\gamma(\pi(z))|\longrightarrow0
 \qquad(\eta\downarrow0)
$$
by compactness, taking $\eta$ small enough to stay inside the collar.

Let $W$ be the largest range length of the four lifts in §3. Choose $M>W+3+\operatorname{osc}h$. A path $z$ as in §1 then has a real lift $\alpha$ of $\pi(z)$ with oscillation greater than $W+3$. Restrict to a compact subinterval, reverse if needed and rescale to $[0,1]$ so that $\alpha(1)-\alpha(0)>W+2$. Shift the four lifts by individual integers so each range lies strictly between these endpoint values.

On $U\times(0,1)^4$ use the eight real equations
$$
 F(z(t_A),z(t_B),z(t_C),z(t_D))=0,\qquad
 \alpha(t_j)-\lambda_j(v)=0\quad(j=A,B,C,D). \tag{1}
$$
Here the four labels index the lifts in cyclic order starting at $A$. The time faces are excluded by strict signs. Whenever the last four equations hold, each $z(t_j)$ is uniformly close to $\gamma(v_j)$ by the collar estimate. We may therefore homotope the first group linearly to $G(v)$ without boundary zeros. Choose $\eta$ once so that the residual error is less than the positive minimum of $|G|$ on $\partial U$. Next homotope the second group linearly to $2t_j-1$, preserving the time face signs. The final map has odd product degree. Hence (1) has a zero. These degree calculations may equally be made in real coordinates using the four lifted times on $U$.

The minimum distance between distinct reference labels over $\overline U$ is positive by injectivity and compactness. By decreasing $\eta$ at the start we ensure the positional error is less than a quarter of this minimum. Half the minimum then works for $\ell$. This proves the transfer.

## 5. Detecting lifts

A lift on the compact space $Z$ extends to a neighborhood as in §3. Conversely if some open neighborhood has no closed path of nonzero first-coordinate winding, the circle covering criterion gives a lift on each path component of that neighborhood. The components are open, so these lifts suffice.

For a polygon take a clock linear on every edge. For a fixed assignment of four closed edges, the labelled square equations are affine on a four-dimensional box. The solution is a convex polytope when nonempty. A box with collapsed solutions cannot contain positive solutions, by §2 or by the segment between the two solutions. The remaining finitely many polytopes meet along common faces, with identifications at the parameter seam. Thus $Z$ is a finite polyhedral complex. The covering criterion applies on $Z$ itself.

Here is an elementary version implemented by the [exact checker](../LIFTS.md). Identify shared parameter vertices of the solution polytopes. Within each polytope join one vertex to each other vertex by a segment. Along each such segment the required increment of a real lift is just the difference of the two first times in that box. Propagate the lifts along a spanning tree of each graph component. Each consistency failure on another edge gives an actual closed walk with nonzero winding. Conversely if no failure occurs, the local affine first times can be shifted by one integer per polytope to match all assigned values. They then agree on the shared faces by affinity. The resulting continuous lift proves the test exact.

A closed walk with nonzero winding gives a simple closed family of degree one. Project to the cylinder of distinct directed side times
$$
 (v_A,\ (v_B-v_A)\bmod 1)\in(\mathbb R/\mathbb Z)\times(0,1).
$$
This projection is injective on $Z$, since an oriented side determines a unique counterclockwise square and $\gamma$ is injective. It is a homeomorphism onto its image by compactness. The walk has a piecewise linear image in the cylinder. Subdivide at intersections and endpoints of overlaps, then split the walk at repeated vertices into simple circuits, dropping immediate retracings. Winding is additive. A simple closed curve in an annulus has winding zero or $\pm1$ by the planar Jordan theorem. At least one circuit is essential. Reverse if necessary and take its inverse image. Its image separates the ends, so [L8](../../../../lemmas/topology/L08-separating-families.md) also gives agreement of traversal and geometric order throughout this family.

Finally, each other parameter differs from $v_A$ by a continuous forward gap in $(0,1)$, so has the same winding. On the cylinder of distinct times the direction of a chord has degree one around the cylinder, as in [L6](../../../../lemmas/topology/L06-chord-history.md). Indeed deform the circle through embeddings to $\gamma$ using concentric circles under an interior Riemann map, normalized near the center, followed by positive reparametrization. Thus the direction in turns of $C-A$ differs from $v_A$ by a continuous real correction modulo one. If one square direction is missing, the chord direction omits a point and lifts, hence $v_A$ lifts too. The same is immediate for a missing boundary point or a finite solution set. Conversely the one-lap family attains all these directions and visits all boundary points.

## 6. Cyclic symmetry when multiplicity is low

Under the hypothesis of square-free paths approaching a polygon with unbounded winding oscillation, the quotient has an odd number of components of odd local degree. Indeed there are finitely many components, each isolated from the others, and the total degree is odd. **Every** odd component must have a winding family upstairs. Otherwise the union of its labelled components would admit a lift by §5 and §§3–4 would give a contradiction. Relabelling preserves winding by the forward gaps.

Suppose in addition that some boundary point belongs to at most three geometric squares. Then one can choose an injective continuous family $v:\mathbb R/\mathbb Z\to Z$ with
$$
 \deg v_A=1,\qquad T v(s)=v(s+1/4). \tag{2}
$$
To see this, take a labelled component $E$ over an odd quotient component. Its directed sides separate the cylinder ends by §5. By [L28](../../../../lemmas/topology/L28-square-multiplicity.md) we have $T^2E=E$. Otherwise the four components $T^jE$ are disjoint and each supplies a different square starting at the point in question. There is at most one half-turn invariant component by the [diagonal argument, §8](../../diagonals/conformal-barrier.md). In brief, the half turn exchanges the cylinder ends in directed diagonal coordinates. Each invariant component must separate them, because a first-time lift would have continuous, nonzero difference with its half-turn translate and that difference would take both signs. Two disjoint separating components must be ordered between the ends, so both cannot be invariant under an end exchange. Here each contains an essential simple circuit and the same reasoning applies in diagonal coordinates. Applying uniqueness to $TE$ gives $TE=E$.

Choose a polygonal path in $E$ from some $v_0$ to $Tv_0$. Its four translates form a finite invariant graph after subdividing at intersections and overlap endpoints. Subdivide equivariantly, also at the orbit of $v_0$. The action is free, so the graph covers its quotient with four sheets. The projected path is a walk whose lift advances the labels once. Split it into simple circuits. The advances of these circuits add modulo four, since advancing labels commutes with lifting the next walk. One circuit therefore has odd advance $k$.

The full preimage of that circuit is a single embedded circle, since $k$ generates the cyclic group of order four. Along the lift of one circuit the angle in turns of the first side changes by $k/4$ plus an integer. The other three lifts are translates and have the same change. Thus the total winding of the side direction is congruent to $k$ modulo four. This is also the first-parameter winding by §5. The circle projects injectively to the side cylinder, so this nonzero winding is $\pm1$. Orient it positively. Now $k=1$ modulo four. Parametrize the circle using four identical translated traversals of the lifted circuit, giving (2).

## 7. An example with a two-dimensional family

Consider the polygon with eight vertices in the following cyclic order, with edge numbers starting at zero.
$$
\begin{aligned}
 &(10,0),\ (18,0),\ (13,13),\ (7,7),\\
 &(0,10),\ (0,2),\ (1,-1),\ (7,-7).
\end{aligned}
$$
For one labelling take opposite corners $(x,0),(0,y)$ and the two others $((x+y)/2,(x+y)/2)$ and $((x-y)/2,-(x-y)/2)$. The constraints are
$$
 10\le x\le18,\quad 2\le y\le10,\quad
 14\le x+y\le26,\quad 2\le x-y\le14 .
$$
They give an octagon of solutions for the edge assignment $(0,2,4,6)$. The [finite enumeration](../LIFTS.md) checks all $8^4$ assignments including contacts at vertices. It finds four components of eight parameter vertices each. In edge units the first time ranges on these components are $[0,1],[2,3],[4,5],[6,7]$. These ranges follow from the vertex lifts because the lift is affine on each cell. The four components are cyclic translates, since the four corners of one square already place its four labellings in distinct components.

For this example **one and a half turns suffice about $o=(2,1)$**, after choosing a sufficiently small neighborhood. All eight oriented edges have $o$ strictly on the left, as direct substitution shows. Thus the polar argument increases strictly on each edge and makes one lap on the boundary. We can take this angle as the parameter and the actual polar angle on the collar as $\pi$, giving $h=0$ in §4.

Use disjoint small neighborhoods of the four components and select the one with first corner on edge zero. This is a single sheet of odd degree. Each corner stays on its own assigned closed segment on the selected component, by the first-time ranges of its translates. The polar range of each segment is strictly less than half a turn by strict separation from $o$. Thus on a sufficiently small closure of the selected neighborhood each parameter still has a lift of range length strictly less than $1/2$. An interval of length $3/2$ contains an integer translate of each of the four ranges strictly in its interior. This supplies exactly the face signs of (1). For a path on a noncompact interval one can use a slightly shorter interval since all four inequalities have slack.

## Scope

The argument needs an isolated group with odd degree and a lift. The polygon test identifies the lift obstruction exactly. Finding a winding family does not produce a square-free path, and no universal winding bound is asserted. The theorem does not require convexity, a graph parametrization or a positive lower bound on the speed of the winding path.
