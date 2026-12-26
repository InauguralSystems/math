# A8 · Tangent restrictions on separating families of squares

Status: Proof draft

This gives necessary conditions for failure of half-turn invariance in [L8](https://github.com/InauguralSystems/math/blob/main/lemmas/topology/L08-separating-families.md). In particular, for a polygon, four disjoint relabelings of a separating component would force exact cancellations of tangent products on three separate annuli in the side cylinder and three more in the diagonal cylinder. A regular $C^1$ curve admits a related test even when the solution component has no assumed regularity. All statements presuppose an existing family of genuine squares.

## Hypotheses and a test using gap bands

Parametrize the counterclockwise Jordan curve by $\gamma:\mathbb R/\mathbb Z\to\mathbb C$. Let $E$ be a compact connected **component** of directed, nondegenerate, geometrically counterclockwise squares on this curve, separating the ends of the directed-side cylinder. Write $R$ for advancing the labels by a corner. Each point of $E$ gives four vertices $A_j=\gamma(t_j)$, $j$ modulo four. The coordinate cylinders are
$$
X=\{(s,t):s,t\in\mathbb R/\mathbb Z,\ s\ne t\},\qquad
u=(t-s)\bmod 1\in(0,1).
$$
For $k=1$ use sides and for $k=2$ use diagonals. Put
$$
E_{j,k}=\{(t_j,t_{j+k}): (A_0,A_1,A_2,A_3)\in E\}.
$$
Any pair at a specified label distance determines the full square, so each projection on the solution set is a homeomorphism onto its image. Every $E_{j,k}$ separates. Indeed the first parameter has no real lift on $E$ by separation, and each $t_j$ differs from it by a continuous real gap modulo one. A path joining the ends in the complement would give a lift by cutting the cylinder along a simple polygonal crossing. See the [annulus argument](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/spiral/annulus.md). If $R^2E\ne E$, the four $E_{j,k}$ for each fixed $k$ are pairwise disjoint, since any intersection would identify two components and every nonidentity shift generates a subgroup containing the half turn.

**Gap-band test.** Suppose $\gamma$ is regular $C^1$, or polygonal with a piecewise affine parametrization of nonzero edge speeds. Fix either $k$. Take $0<a<b<1$ such that the band $a\le u\le b$ contains all four $E_{j,k}$. Assume some real $\theta$ satisfies
$$
\operatorname{Re}\!\left(e^{-i\theta}\overline{\gamma'(s)}\gamma'(t)\right)>0
\qquad (a\le u\le b).
$$
For a polygon, require this only when both derivatives exist. Then $R^2E=E$. Equivalently, the prescribed band works if all its oriented tangent-angle differences lie in a common open semicircle. One may use bounds on the gaps, without knowing the component exactly. For polygons the test is finite, since the product is constant on each pair of open edges. In the diagonal test one can use $\theta=\pi$ when all relevant pairs make obtuse angles.

The [diagonal uniqueness argument, §8](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/diagonals/conformal-barrier.md) also gives $RE=E$ once $R^2E=E$. Below are stronger versions of the restrictions and proofs.

## 1. Exact cancellations on cycles

Suppose $E$ contains a simple closed cycle of squares, rectifiable in the four time coordinates and essential in the cylinder. For this section assume $\gamma$ is Lipschitz. Each projected cycle $C_{j,k}$ is simple and essential. Orient the original cycle so that $t_0$ winds once positively. A simple essential annulus loop has degree $\pm1$, and the continuous forward gaps imply that every other $t_j$ has the same degree. Parametrize the cycle by arclength in time coordinates.

For complex-valued Lipschitz loops $Z,W$ on this parameter circle define
$$
H(Z,W)=\oint\overline Z\,dW.
$$
Integration by parts gives $H(W,Z)=-\overline{H(Z,W)}$. Each $H(A_j,A_j)$ equals $\oint_\Gamma\overline z\,dz$, since the corner time winds once. This remains true with backtracking, by taking a primitive of $\overline\gamma\gamma'$ on the real time line. Write $A_j=M+i^j v$, where $M$ is the center and $v=A_0-M$. The differences of the self-integrals for labels $0,2$ and $1,3$ are respectively $4i\operatorname{Im}H(M,v)$ and $4i\operatorname{Re}H(M,v)$. Both vanish. Thus
$$
H(A_j,A_{j+k})=H(M,M)+i^k H(v,v)
$$
is independent of $j$.

Assume $R^2E\ne E$. For either value of $k$, let $D$ be the annulus bounded by **any two** of the four disjoint cycles $C_{j,k}$. They carry the same direction around the cylinder. Stokes' theorem applied to $\overline{\gamma(s)}\,d\gamma(t)$ gives
$$
\boxed{\displaystyle \int_D\overline{\gamma'(s)}\gamma'(t)\,ds\,dt=0.}
$$
Indeed the two boundary integrals cancel by the preceding identity. For Lipschitz $\gamma$, one may first mollify it periodically and apply Green's theorem for rectifiable Jordan boundaries. The area integrands converge almost everywhere with a uniform bound. On each boundary, the compositions converge uniformly with uniformly bounded variations. Integration by parts in one factor then gives convergence of the boundary integrals too. The area element here is ordinary product measure in the two time coordinates, equivalently $ds\,du$.

In particular the three annuli between successive cycles each have zero integral. An angular bound on any one such annulus contradicts this if the rotated real part is nonnegative almost everywhere and strictly positive on a set of positive area. Every annulus between cycles in the gap band lies within the band, so the stated gap-band test follows in this case.

### Polygonal curves

Fix closed edges for each of the four corners. The square equations
$$
A_0+A_2=A_1+A_3,\qquad A_1-A_3=i(A_0-A_2)
$$
are real linear equations in the four parameters on this product of edges. Their solutions form a convex polytope, allowing lower-dimensional pieces. Degenerate solutions are exactly the common diagonal of coincident times modulo one. In the product of four circles, the finitely many polytopes and the diagonal admit a common finite triangulation, obtained by cutting into compatible faces and subdividing.

Because $E$ is compact and disjoint from the diagonal, refine until every closed simplex meeting $E$ misses the diagonal. Every such simplex in the solution set lies wholly in $E$ by connectedness and maximality of the component. Thus $E$ is a finite connected polyhedron. If no edge cycle had nonzero first-time degree, lifting along edge paths from a fixed vertex would give a well-defined lift on the one-skeleton, extending over each simplex. This contradicts separation. Splitting a nonzero-degree edge walk at repeated vertices yields a simple essential cycle. Its time coordinates are piecewise affine, and projection to any specified pair preserves simplicity. Hence all the cancellations above hold for polygons, including components with two-dimensional cells.

## 2. The regular $C^1$ alternative

Assume $\gamma$ is regular $C^1$. If $E$ contains no square at which
$$
\mathbb R\gamma'(t_{j+1})=e^{i\pi/4}\mathbb R\gamma'(t_j)
\qquad \text{for all }j,
$$
then $E$ itself is a simple $C^1$ cycle. Here the equalities refer to unoriented tangent lines.

To prove this, use the two complex square equations above as a map of four real times into $\mathbb C^2$. The derivative has rank at least two because, for a fixed diagonal $A_0,A_2$, the other two vertices are determined by an invertible real-linear system in their plane coordinates, and each has a nonzero tangent. If the derivative has rank two, arbitrary infinitesimal displacements of $A_0,A_2$ along their tangents must be achievable in the kernel. This follows also from injectivity of the kernel projection onto those two time coordinates and equality of dimensions. Differentiate
$$
A_1=\tfrac{1+i}{2}A_0+\tfrac{1-i}{2}A_2,\qquad
A_3=\tfrac{1-i}{2}A_0+\tfrac{1+i}{2}A_2 .
$$
Varying one diagonal endpoint at a time forces exactly the four tangent-line equalities. Thus without such a square the derivative has rank at least three everywhere on $E$.

Three independent real equations place the local solution set inside a $C^1$ coordinate arc by the implicit function theorem. A nontrivial compact connected set locally contained in such arcs is a one-manifold, possibly with boundary. For detail, take a short closed coordinate interval around the point with its interior relatively open in the local arc and with some of $E$ outside the chart. At each point of $E$ inside this interval at least one entire subinterval to an endpoint must be in $E$. Otherwise two missing points would cut off a nonempty proper relatively clopen part of $E$. The local set is consequently made of intervals extending from one or both ends, and each of its points in the interior of the chart has an interval or half-interval neighborhood. Compactness and connectedness give an arc or a circle. An arc admits a first-time lift and is excluded. The circle is rectifiable by a finite cover of these $C^1$ charts. Section 1 applies.

It remains to examine a square with the four tangent-line equalities. Each successive product $\overline{\gamma'(t_j)}\gamma'(t_{j+1})$ is a nonzero real multiple of $e^{i\pi/4}$. The product of the four is positive real, whereas $(e^{i\pi/4})^4=-1$. Thus both signs occur. The opposite-corner products are nonzero purely imaginary numbers and occur in complex conjugate pairs, again with both signs. For either $k$, these directions cannot all lie in an open semicircle. This proves the gap-band test even when no regularity of $E$ was assumed.

## 3. A diagonal cancellation for a bi-Lipschitz parametrization

The following weaker scalar cancellation needs no cycle in $E$. Suppose $\gamma$ and its inverse on the image are Lipschitz in the Euclidean and circular metrics. In the directed diagonal cylinder let $K=E_{0,2}$ and $J(s,t)=(t,s)$. Suppose $K$ and $JK$ are disjoint. Interchange them if necessary so that $K$ is below $JK$, with the end $u=0$ called lower. Let $U$ be the lower end component of $X\setminus K$ and put
$$
D_*=X\setminus(U\cup JU).
$$
Then
$$
\boxed{\displaystyle \int_{D_*}\operatorname{Re}\big(\overline{\gamma'(s)}\gamma'(t)\big)\,ds\,dt=0.}
$$
The end components are disjoint. Indeed each disjoint essential continuum lies in an end component of the other's complement. A component away from both ends admits a first-time lift by the argument in [§8 of the diagonal notes](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/diagonals/conformal-barrier.md). Their order is reversed by $J$. One can also see the order by placing an essential simple polygonal loop between the disjoint continua using the level construction below. In particular $D_*$ contains an open region between the continua and has positive area.

**Approximation from the lower end.** Work in $(s,u)$ on a compact band containing $K$ and $JK$ in its interior. On a regular periodic triangular mesh of size $h$, interpolate distance to $K$ linearly. Take a level between $4h$ and $5h$ missing all vertex values. Triangles have diameter at most $\sqrt2 h$. The level consists of disjoint simple polygonal loops, each within $7h$ of $K$. Every participating triangle avoids $K$ and is contained in its $8h$ neighborhood. The total edge count $N$ satisfies $Nh^2=o(1)$ because the area of this neighborhood *minus* $K$ tends to zero, even if $K$ has positive area.

Some essential level loop $L_h$ separates the lower end from $K$. A generic path from the lower boundary to $K$ crosses the level oddly. A contractible loop cannot enclose $K$ because $K$ has no first-time lift, and so contributes evenly. Orient $L_h$ to have positive first-time winding. For small $h$, the annulus $D_h$ from $L_h$ to $JL_h$ contains $D_*$. The extra lower part is in $U$ and the upper one in $JU$. Each fixed point of $U$ can be joined toward the lower end along a compact path missing $K$, hence eventually lies below $L_h$. The analogous statement holds in $JU$. Therefore $\mathbf1_{D_h}\to\mathbf1_{D_*}$ pointwise away from the moving boundary ambiguity, which does not affect the integral.

**Boundary estimate.** Snap each vertex of $L_h$ to a point of $K$ within $7h$. Consecutive snapped diagonal coordinates differ by $O(h)$. Complete these to squares and write $A_{j,m}$ for corner $j$ at the $m$th snapped point. Their plane displacements are $O(h)$ by the linear equations. The four time displacements are $O(h)$ by the inverse Lipschitz bound. Joining each successive time by its shorter interval gives four loops of degree one. For the first this follows by closeness to $L_h$. For the others the forward gaps on $K$ are uniformly bounded away from zero and one, so the same degree follows by continuous interpolation of these gaps along the short steps.

For cyclic point lists set
$$
H_h(Z,W)=\sum_m \overline{(Z_m+Z_{m+1})/2}\,(W_{m+1}-W_m).
$$
This is the integral on linearly joined lists, so the integration-by-parts identity is exact. Each $H_h(A_j,A_j)$ differs from $\oint_\Gamma\overline z\,dz$ by $O(Nh^2)$. Indeed each short boundary arc has length $O(h)$ and replacing it by its chord costs $O(h^2)$ after subtracting the common initial point from the first factor. The four-list version of the calculation in §1 now gives $H_h(M,v)=o(1)$ and hence
$$
\operatorname{Re}H_h(A_0,A_2)=o(1).
$$
Moving the list vertices back to the original loop costs $O(Nh^2)$ in the integral. Expand the difference by linearity, putting the $O(h)$ displacement in the undifferentiated factor by integration by parts, and use the $O(h)$ step sizes. Replacing physical chords by the actual images along each parameter edge has the same error by the short-arc estimate. Therefore $\operatorname{Re}\oint_{L_h}\overline{\gamma(s)}\,d\gamma(t)=o(1)$.

On $JL_h$ with its positive orientation, the integral is the negative complex conjugate of the integral on $L_h$. Stokes' theorem now gives the claimed real cancellation on $D_h$ up to $o(1)$. Dominated convergence finishes the proof on $D_*$. In particular, strict negativity almost everywhere on any gap band containing both $K$ and $JK$ is enough to rule out their disjointness. This last test does not require controlling the other two label shifts.

## 4. A test without prior gap data

As one application, write $c(t)=e^{2\pi i t}$ and assume $\gamma$ is regular $C^1$ or piecewise affine with nonzero speeds. It suffices to have
$$
\sup_t|\gamma(t)-c(t)|\le 1/16,
\qquad
|\arg(\gamma'(t)/c'(t))|\le\pi/8
$$
wherever the derivative exists, using the principal argument. These hypotheses concern positions and tangent directions. They allow nonconvex curves and do not impose a curvature bound.

For any square on $\gamma$ with directed diagonal gap $u$, replace its diagonal endpoints by $c(s),c(s+u)$ and compute the two other vertices by the linear formulas in §2. Their displacements from the original two vertices are at most $\sqrt2/16$ since each coefficient has magnitude $1/\sqrt2$. Both computed vertices therefore have modulus at least $1-\epsilon$, where $\epsilon=(1+\sqrt2)/16$. Their squared moduli are $1\pm\sin(2\pi u)$ by direct substitution. Thus
$$
|\sin(2\pi u)|\le 2\epsilon-\epsilon^2<\sin(\pi/8).
$$
The gap is within $1/16$ of $0$, $1/2$ or $1$.

In either extreme case the diagonal length is at most $2\sin(\pi/16)+1/8$. This bounds all distances between the square vertices, so the corresponding points on the unit circle are pairwise at distance at most $2\sin(\pi/16)+1/4<2\sin(\pi/8)$. All four times lie in the arc of radius $1/8$ around the first time. On that interval the tangent directions of $\gamma$ fit in a sector of width at most $\pi/2+2(\pi/8)<\pi$, giving a strictly monotone projection. But the squares of $E$ occur in geometric order by [L8](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/spiral/annulus.md). In their linear order on this short interval, the sum of the first and third projections must equal the sum of the second and fourth, contradicting strict monotonicity. Thus all four diagonal projections lie in the central band $|u-1/2|\le1/16$. On that entire band the directed tangent difference deviates from $\pi$ by at most $2\pi/16+2(\pi/8)=3\pi/8$. The diagonal test proves $R^2E=E$.

For example $\gamma(t)=e^{2\pi i t}+e^{40\pi i t}/100$ satisfies the bounds. The second summand contributes at most $1/5$ of the unit circle's speed, so the argument error is at most $\arcsin(1/5)$. The inequality $|z^{20}-w^{20}|\le20|z-w|$ on the unit circle gives injectivity, including along interpolation from the circle. The signed curvature numerator has the sign of $\operatorname{Re}((1+\tfrac15 e^{-38\pi i t})(1+4e^{38\pi i t}))$, which takes both signs. This example has a separating component. In fact
$$
\gamma(t+j/4)=e^{40\pi i t}/100+i^j e^{2\pi i t}
$$
gives a square with moving center for every $t$. The resulting circle of solutions separates in the side cylinder. Its component is compact since traversal order is constant on a connected component and the central-band bound just proved for ordered squares rules out collapse. Thus it is the unique separating component by the test and the uniqueness argument. This does not rule out other components that fail to separate.

## 5. Alternating arc area on a connected family

This independent observation applies to **any** connected family of ordered squares on a bi-Lipschitz Jordan parametrization. Neither separation nor a path through the family is required.

Write $[z,w]=\operatorname{Im}(\overline z w)$, and let $A$ denote the area enclosed by the curve. For an ordered counterclockwise square $P_0,P_1,P_2,P_3$ define
$$
F=\frac12\left(\int_{P_0}^{P_1}[\gamma,d\gamma]
                     +\int_{P_2}^{P_3}[\gamma,d\gamma]\right)
$$
using the forward boundary arcs. Translation of the origin has no effect since $P_1-P_0+P_3-P_2=0$. Advancing the labels by a corner replaces $F$ by $A-F$ by Green's theorem.

**Claim.** $F$ is constant on every connected family of ordered squares. Invariance of the family under a one-corner shift forces $F=A/2$. If any square of the family has $F\notin\{0,A\}$, then the whole family has a positive lower bound on its side lengths.

### Local estimate

Use the two time parameters of the directed diagonal $P_0P_2$ as local coordinates. The other two physical corners are fixed linear combinations of the diagonal endpoints. The Lipschitz bounds on both $\gamma$ and its inverse imply that for two nearby squares $P$ and $Q$ at diagonal time distance $h$, all four time displacements are $O(h)$. Locally choose ordered real lifts of the four times. Subtracting the two arc expressions leaves four short signed arc integrals, one at each label, with alternating signs.

On a short arc from $P_j$ to $Q_j$ the integral of $[\gamma,d\gamma]$ differs from $[P_j,Q_j]$ by $O(h^2)$. The difference is the integral of $[\gamma-P_j,d\gamma]$ over length $O(h)$ in a ball of radius $O(h)$. But
$$
\sum_{j=0}^3(-1)^j[P_j,Q_j]=0
$$
because writing $P_j=M+i^j v$ and $Q_j=N+i^j w$ makes both constant terms and both terms linear in the quarter-turn powers cancel. Hence
$$
|F(P)-F(Q)|\le C h^2
$$
locally uniformly on the set of solutions.

### The planar estimate at exponent two

Let $K$ be a compact planar set and suppose $|f(x)-f(y)|\le C|x-y|^2$ for $x,y\in K$. Then $f(K)\subset\mathbb R$ has one-dimensional Lebesgue measure zero.

Use a square mesh of side $h$ and retain the finitely many closed cells meeting $K$. Fix $0<\eta<1/4$. In each cell where the portion of $K$ in that cell is $\eta h$-dense in the cell, join any two points of that portion by a straight segment and divide it into at most $3/\eta$ steps of length at most $\eta h$. Move the intermediate points to $K$ in the cell within $\eta h$. The estimate on the resulting chain bounds the oscillation by $27 C\eta h^2$. There are $O(h^{-2})$ cells since $K$ is bounded.

Every other retained cell contains a point whose disk of radius $\eta h$ intersects the cell in a region missing $K$, up to the circumference. Each therefore contributes at least $\pi\eta^2 h^2/4$ of missing area. The total missing area is bounded by the area of the $2h$ neighborhood of $K$ minus $K$, which tends to zero. For fixed $\eta$ the number of these cells times $h^2$ therefore tends to zero. Each contributes at most $2Ch^2$ to a cover of the image by intervals. Taking $h$ to zero and then $\eta$ to zero proves the estimate.

Apply it on countably many compact coordinate patches of the ordered solution set. Such patches exist because the set is relatively closed among distinct ordered configurations, and the local estimate holds on sufficiently small patches. Thus the full set of values of $F$ has measure zero. The continuous image of a connected family must be a singleton. Quarter-turn invariance of the family now gives $F=A-F$ as claimed.

### Quantitative consequence

Let $L$ be a Lipschitz constant of the parametrization, $K_0$ an inverse Lipschitz constant in the circular metric and $B=\sup|\gamma|$. If the side length $d$ satisfies $K_0d<1/4$, each successive gap is at most $K_0d$ or at least $1-K_0d$ and exactly one is long, because the gaps sum to one. Of $F,A-F$ one sums two short arc contributions. Its absolute value is at most $BLK_0d$. Thus
$$
d\ge\min\left\{\frac1{4K_0},\frac{\min(|F|,|A-F|)}{BLK_0}\right\}.
$$
The same bound works throughout the connected family. For background on arc integrals in the rectangular peg problem see [Greene and Lobb, §3](https://arxiv.org/abs/2404.05179). The argument here uses only elementary area estimates.

## Limitations

A general Jordan curve need not have a bi-Lipschitz parametrization. Even for a smooth parametrization the tangent products may cancel, and the rank-two configuration in §2 has not been excluded in general. These restrictions leave open whether separation alone forces half-turn invariance.
