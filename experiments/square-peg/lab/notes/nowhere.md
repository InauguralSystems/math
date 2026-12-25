# A50 · Preserving every square while destroying regularity on every subarc

Status: Proof draft

Let $P$ be a parametrized simple polygonal arc or a simple closed polygon. Write $X=[0,1]$ or $\mathbb R/\mathbb Z$ for its parameter space. A square means four distinct points on the trace forming a Euclidean square. We impose no condition on the sides between the vertices.

**Theorem.** Suppose $P$ has just finitely many squares, possibly none. For every $\epsilon>0$ there is an embedding $g:X\to\mathbb R^2$ with the following properties.

* The uniform distance to $P$ is less than $\epsilon$. The endpoints of an arc are fixed.
* The squares are exactly the original squares, with the original vertex parameters and positions.
* The image has Hausdorff dimension one and planar measure zero.
* No nontrivial subarc is Liouville regular.

In particular a segment gives a square-free Jordan arc with no regular subarc. The triangle with corners $(-2,0),(2,0),(0,1)$ gives a Jordan curve with **exactly one square** and no regular subarc. In this note regularity always means Liouville regularity in the sense of [Asano–Ike, Definitions 1.2 and 1.5](https://arxiv.org/abs/2609.11598v3). On an arc it requires approximating $C^1$ embeddings converging uniformly, with their normalized integrals of $y\,dx$ also converging uniformly. The limiting primitive restricts to each subinterval, up to an additive constant.

A large integral in an approximating sequence need not persist in a limit. We will retain simple polygonal paths witnessing the large increments, even though every open piece of the approximating polygon is eligible for later changes.

## 1. One replacement preserving the squares

Let $K$ be the current polygonal embedding. Mark a point $p$ in the interior of an edge $E$ that is not a vertex of any inscribed square. Write $K_0$ for the union of the remaining closed edges and both endpoints of $E$. As in [A47 §1](attachment.md), with $J$ a positive quarter turn, use the compact set
$$
 T=\{A+C-B:A,B,C\in K,\ C-B=J(B-A),\
                   \{A,B,C\}\cap K_0\ne\varnothing\}.
$$
It includes $K_0$ by collapsed triples and misses $p$. Choose
$$
 0<\eta<\min\{\operatorname{dist}(p,T),\operatorname{dist}(p,K_0)/5\}.
$$
There is no old square vertex in this ball. Indeed such a vertex must be on $E$, and its remaining three vertices cannot be collinear, so it belongs to $T$.

Replace a short interval in $E$ around $p$ by the compact arc of [A49 §1](interleaved.md), translated to $p$, scaled by $\lambda\le\eta/4$ and rotated to align the two exits with the directed edge. Cut at the images of its two ends or farther out on the two rays still inside the ball. The whole alteration stays in $B(p,\eta)$ and can be parametrized on just the deleted interval. Its scale can be fixed before choosing the number $N$ of turns.

The changed edge is simple and square-free by A49, including both remaining straight parts. It misses $K_0$ except for the unchanged endpoints. A new square involving $K_0$ and just one new vertex puts that vertex in $T$. With two or more new vertices its diameter is below $2\sqrt 2\,\eta$, insufficient to reach $K_0$ from the ball. This proves preservation. The [exact checker](../NOWHERE.md) handles one replacement for closed polygonal input, even when there are continuous families of squares.

For a directed piece $C$ write $I(C)=\int_C y\,dx$ when the ordinary integral exists. On the returning arm $V$ the absolute value of the signed area after closure by a chord exceeds $\pi N\lambda^2$. This follows from the centered polar formula in A49 §6, invariant under rigid motions. The chord contributes a bounded integral independent of $N$ since all changes stay in a fixed box. Thus $|I(V)|$ can exceed any prescribed bound inside this one ball.

## 2. Returning to a polygon

For fixed $\lambda,N$, interpolate the two smooth arms by inscribed polygons on meshes tending to zero, retaining every join, the connector and the straight pieces. We claim that for sufficiently fine meshes the entire changed edge remains simple and square-free. This is a qualitative assertion for a fixed, possibly very large $N$.

On each smooth piece the velocity is continuous and nonzero up to the ends. At a join the two rays from the join pointing into the incident pieces have distinct directions. Indeed the spirals have nonzero angular velocity where they meet radial segments. Near an interior point of one piece, all forward chords of the interpolants lie in an arbitrarily narrow cone around the forward tangent, by integration and convexity of the cone. The one-sided assertion holds up to each join. Locally this gives simplicity on each piece, and the two pieces at a join are in disjoint cones apart from their common end. Since distinct limiting parameters give distinct points, compactness yields simplicity for all sufficiently fine interpolants.

If a sequence of these changed edges contained squares, take limits of the parameters. A positive limiting diameter would give a square on the changed edge before interpolation. Otherwise all four parameters tend along a subsequence to one point. On just one piece the chord cones exclude perpendicular sides. At a join used from both sides, translate the join to zero and divide by the square diameter. The vertices remain bounded in these coordinates. Indeed points of two separated cones have distance at least a positive constant times the larger of their distances to the join. The limiting unit-diameter square would lie on the two outgoing rays, by the one-sided chord estimates.

Two rays from the same origin cannot carry a square. On distinct noncollinear rays one would need two points on each, with no point at the origin since three vertices cannot be collinear. Opposite sides would require parallel lines and the diagonals would have to meet at the origin in the interior of both segments. Both are impossible. Collinear rays are immediate. This proves the claim.

The ball and completion argument of §1 now applies to the polygonal change as well. The integral on the interpolated $V$ tends to $I(V)$ by convergence of the secant velocities to the smooth velocities on this fixed interval. We may therefore produce a polygonal subarc $C$ with $|I(C)|$ as large as desired, trimming a little at either end so both ends are in open edges. Its parameter interval lies inside the prescribed slot.

## 3. A fixed path witnessing a large increment

Fix an open square box $Q$ containing the closed one-neighborhood of $P$, with area $B$. Keep total perturbation below $1/2$. For the polygonal $C$ in §2 choose a simple polygonal path $\beta$ in $Q$ in the same direction between its endpoints, disjoint from $C$ except at its ends. It need only avoid this subarc.

For example, merge collinear edges and offset the edges a small distance to the left. Intersect consecutive offset lines and attach short normal segments at the two ends. To check simplicity, use disjoint small disks around the vertices meeting only incident edges. Outside the disks the truncated edges have positive pairwise separation. Inside each bend disk the two offset rays from the offset intersection lie in the open sector on the chosen side of the original rays. For a convex sector each stays in both inward half-planes and for a reflex sector each stays in its own inward half-plane. Their sole common point is the offset intersection, which tends to the bend as the offset decreases. The end disks have the two normal connections. This also works for a single segment.

Green's theorem on $C$ followed by the reverse of $\beta$ gives
$$
 |I(C)-I(\beta)|\le B. \tag{1}
$$
Suppose a later **limit** arc $D$ in $Q$ has the same endpoints, meets $\beta$ only there and admits a limiting primitive $F$ on its parameter interval $[a,b]$. Then
$$
 |F(b)-F(a)-I(\beta)|\le B. \tag{2}
$$
Here is the closing argument of [A38 §1](gates.md). Take small disjoint disks of radius $r$ about the two ends in $Q$. On both $D$ and $\beta$ the preimages of the closed disks of radius $2r$ lie in disjoint end intervals shrinking with $r$ by injectivity. The compact parts of $D$ and $\beta$ outside the open disks of radius $r/2$ are disjoint. Approximate $D$ in $Q$ to within less than half that separation and less than $r/2$, also approximating its primitive uniformly to within $r$.

On both the approximant and $\beta$ keep the part from last exit at the first closed disk of radius $r$ to first entry at the last. These portions are disjoint, and joining corresponding contacts by chords inside the disks gives a piecewise smooth Jordan loop in $Q$. Its integral has magnitude at most $B$. The chord contributions vanish as $r\to0$. The discarded primitive increments vanish by uniform convergence and continuity, proving (2).

Thus if $|I(C)|>n+2B$, the estimates force $|F(b)-F(a)|>n$. It suffices to preserve the endpoints and disjointness from the open arc. No smooth piece of $C$ has to survive.

## 4. Countably many replacements

Choose a countable basis of open intervals in $X$ away from the endpoints of an arc, using proper intervals on the circle. List these as $U_n$, $n\ge1$, repeating each infinitely often. Begin with $K^{(0)}=P$. At step $n$ use §§1–2 in $U_n$ to obtain a polygon $K^{(n)}$ and a closed parameter interval $[a_n,b_n]\subset U_n$ with
$$
 |I(K^{(n)}|_{[a_n,b_n]})|>n+2B.
$$
On the circle use a lift of each interval. Fix the path $\beta_n$ of §3 and protect the parameters $a_n,b_n$ from all future changes.

Choose the point for each operation inside an edge, avoiding the finitely many square vertices and protected parameters to date. Keep the slot within $U_n$ and disjoint from these parameters. For each earlier protected interval containing the slot, keep the ball of the alteration disjoint from its path $\beta_j$. This is possible since the chosen point lies on the open subarc, which by induction misses $\beta_j$. For an interval disjoint from the slot its subarc is unchanged. The uniform size of any such operation can be made arbitrarily small by decreasing $\eta$, since the old and new pieces both lie in the ball.

Choose $0<\delta_0<\min(\epsilon,1/2)$, make the $n$th change smaller than $\delta_{n-1}/2$ in uniform distance, and then choose $0<\delta_n<\delta_{n-1}/4$. The limit $g$ exists, and the entire remaining error after step $n$ is less than $\delta_n$. Impose the following finitely many additional conditions on $\delta_n$, ignoring empty tests.

1. For pairs of parameters at distance at least $1/n$, take twice $\delta_n$ smaller than the minimum image separation for $K^{(n)}$. Use the usual interval or circle metric.
2. Let $S\subset X^4$ consist of the original parameter tuples in counterclockwise square order, including cyclic relabelings. Use tuples with mutual distances at least $1/n$ and maximum-metric distance at least $1/n$ from $S$. When $S$ is empty omit only the distance-to-$S$ restriction. At the four images $A,B',C,D$ the residual is $(C-B'-J(B'-A),D-A-C+B')$. On this compact test set its minimum norm is positive since at this stage precisely $S$ gives noncollapsed squares. Keep $\delta_n$ small enough to preserve nonvanishing under uniform errors up to $\delta_n$.
3. For each $j\le n$, trim a fraction $1/(n+2)$ of the parameter length from each end of $[a_j,b_j]$. Take $\delta_n$ less than half the distance from this compact subarc to $\beta_j$.
4. Cover $K^{(n)}$ by balls of radius $r_n/2$ with $2r_n<1/n$, so the sum of $(2r_n)^{1+1/n}$ over the balls is below $1/n$. This is possible using at most $2+2L_n/r_n$ balls by arclength subdivision, where $L_n$ is the finite length at this stage. Require $\delta_n<r_n/2$.

The first two conditions give injectivity and exclude every new square in the limit. Any new square has distinct parameters and a counterclockwise labeling a positive distance from $S$, so eventually enters the test. All original tuples retain their positions. The third condition keeps each open subarc disjoint from its fixed path in the limit, since every interior parameter eventually lies in the trimmed intervals. The fourth gives covers of the limit by the doubled balls with arbitrarily small sum of diameter powers for each fixed exponent above one. Projection onto a line joining two distinct image points gives the lower bound one on Hausdorff dimension.

If any nontrivial subarc were regular, take a compact subinterval of it containing one basis interval. Its continuous primitive would have increments of magnitude greater than $n$ at all the visits to that interval, by (1)–(2). This violates boundedness and proves the theorem.

## 5. The example with exactly one square

In a triangle some two square vertices share a side of the triangle. These must be adjacent since the side is a supporting line. The other two must be the endpoints of the parallel section at distance equal to the side of the square. For a base of length $b$ and altitude $h$ the length equation $s=b(1-s/h)$ has the unique solution $s=bh/(b+h)$. Projecting the section onto the base fits precisely when the altitude foot belongs to the base segment, as is seen by interpolating the section endpoints toward that foot. For the stated obtuse triangle only the length-four base qualifies. The square has bottom corners $(\pm2/5,0)$ and top corners $(\pm2/5,4/5)$.

Thus the absence of even a single regular subarc is compatible both with a square-free open arc and with a closed curve having the smallest positive number of squares. The argument preserves the squares of its starting polygon. It leaves the existence question for general Jordan curves open.
