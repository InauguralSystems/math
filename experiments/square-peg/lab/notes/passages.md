# A19 · Squares between two passages

Status: Proof draft

The argument uses a finite-dimensional generating function. One identity controls how a linking plane moves, even when the tested middle passages have no graph parametrization and may wind arbitrarily often. Only the two end tests use a graph assumption. In fact each end needs graphs only in two short windows at the possible corner positions.

## 1. Statement

Let $A,B$ be disjoint compact Jordan arcs in $[l,r]\times[-H/2,H/2]$, $H>0$, going from the left to the right side, with interiors in $l<x<r$. Pick
$$
 l+H/2<x_-<x_0<x_+<r-H/2.
$$
At each $x=x_-,x_0,x_+$ use the slab $I_x=[x-H/2,x+H/2]$. Let
$$
 d_x=\min_{B\text{ in }I_x} y-\max_{A\text{ in }I_x} y,\qquad
 D_x=\max_{B\text{ in }I_x} y-\min_{A\text{ in }I_x} y.
$$
Assume $d_x>0$ at the three tests. At each end test $x=x_\pm$ require that both arcs be single graphs of continuous functions on open neighborhoods of the following two intervals:
$$
 [x-D_x/2,x-d_x/2],\qquad [x+d_x/2,x+D_x/2]. \tag{G}
$$
Being a single graph means that every vertical fiber there meets the arc exactly once. No graph condition is required at the middle test or between the tests, except where a window in (G) overlaps.

**Claim.** There is a square with two adjacent vertices on each arc, with center abscissa in $[x_-,x_+]$, under either of these strict inequalities:
$$
 d_0>\max(D_-,D_+), \tag{H}
$$
$$
 D_0^2<\min\{d_-^2-(D_--d_-)^2,\ d_+^2-(D_+-d_+)^2\}. \tag{L}
$$
Here subscripts abbreviate the three test points. The middle and both intervening regions may have folds in either coordinate.

For example, suppose the two passages have vertical thickness at most $\delta$ each near each end, with a large intervening gap $h$. The graph windows there have widths at most $\delta$, no matter how large $h$ is. The hypothesis still needs a consistent separation at the three tested slabs, which a general winding in a round annulus need not provide.

## 2. Generating functions for the passages

First work with smooth proper embedded lines that agree with the horizontal axis outside a compact set and stay in $|y|\le H/2$. We only need agreement with the actual passages on $[x_--H/2,x_++H/2]$. Each line can be extended and adjusted far away as explained below. Denote their generating functions by $s(q,\xi)$ and $t(q,\eta)$. We give the construction for clarity.

We need a function
$$
 s(q,\xi)=Q_A(\xi)+R_A(q,\xi)
$$
where $Q_A$ is a nondegenerate quadratic form and $R_A$ is smooth, bounded and has bounded derivatives. Solutions of $\partial_\xi s=0$ correspond bijectively to points on the first line at abscissa $q$, with $\partial_q s$ equal to their ordinate. Along this critical locus the change of value of $s$ equals the integral of $y\,dx$ along the corresponding line arc.

Use a smooth parametrized isotopy of the horizontal line onto the desired line, fixed outside a common compact interval. The two lines are treated separately. They may coincide outside the part of interest. Here we use the standard smooth planar isotopy theorem for proper arcs in a disk agreeing near the boundary, equivalently the smooth Schoenflies theorem and path connectedness of the disk diffeomorphism group relative to the boundary (see Smale, [Diffeomorphisms of the 2-sphere](https://doi.org/10.1090/S0002-9947-1959-0112149-8)). For an isotopy $c_\tau$, arrange $\int_{c_\tau} y\,dx=0$ at all times by adding a graph bump on a fixed remote part of the horizontal line of integral $-\int_{c_\tau} y\,dx$. Take its support sufficiently long to keep its height at most $H/2$. The intermediate isotopy itself need not stay in the strip. The adjustment leaves the region of interest fixed.

This modified isotopy is the restriction of a compactly supported Hamiltonian flow. Indeed write $\omega=dx\wedge dy$ and $V=\partial_\tau c_\tau$. The integral of $\omega(V,\cdot)$ on the line equals $-\partial_\tau\int_{c_\tau} y\,dx$ by integration by parts, hence vanishes. Give the Hamiltonian on the line the resulting compactly supported primitive and prescribe its normal derivative by the same one-form. A smooth tubular extension with cutoff realizes this jet, uniformly on the compact time interval. Use the convention $\omega(X_{\mathcal H},\cdot)=d\mathcal H$.

Divide the flow into finitely many $C^1$-small steps. For one step $(x,p)\mapsto(X,P)$ the mixed coordinates $(X,p)$ are global, and
$$
 (P-p)\,dX+(x-X)\,dp
$$
is closed by preservation of area. Its primitive $S_j(X,p)$ can be chosen compactly supported. With $x_n=q$, form
$$
 s(q,\xi)=\sum_{j=1}^n\big[(x_j-x_{j-1})p_{j-1}+S_j(x_j,p_{j-1})\big],
 \quad \xi=(x_0-q,\dots,x_{n-1}-q,p_0,\dots,p_{n-1}).
$$
The mixed quadratic part is nondegenerate by the triangular difference matrix. Differentiation in the variables $x_j,p_j$ with $j<n$ gives $p_0=0$ and the successive flow equations. The final momentum is $\partial_q s$ at a critical point. Each point on the line has a unique history by invertibility, smooth in the point on the line. This proves all stated properties, including the integral formula by the chain rule. Construct $t$ in the same way.

## 3. Four copies and an exact homotopy

For fixed horizontal center $x$ and $0\le\lambda\le1$, use independent auxiliary variables in the four copies and let
$$
 F^\lambda_x(w)=s(x-\lambda a,\xi_A)+t(x+\lambda a,\eta_C)
        -s(x+\lambda b,\xi_B)-t(x-\lambda b,\eta_D)-2ab,
$$
where $w$ consists of $a,b$ and all auxiliary variables. This is a fixed nondegenerate quadratic form $Q(w)$ of split signature $(m,m)$ plus a bounded function with bounded $w$-derivatives. All bounds are uniform for $x$ in the tested interval and $\lambda\in[0,1]$. At a critical point in $w$ denote the ordinates of the represented points by $y_A,y_C,y_B,y_D$ respectively. Here the subscripts label corners, so the first passage carries corners $A,B$ and the second carries $C,D$. We have
$$
 2a=\lambda(y_D-y_B),\qquad 2b=\lambda(y_C-y_A),\qquad
 \partial_\lambda F^\lambda_x=\lambda(y_D-y_B)(y_C-y_A). \tag{1}
$$
In particular $|a|,|b|\le \lambda H/2$. At any tested slab
$$
 \lambda d_x^2\le\partial_\lambda F^\lambda_x\le\lambda D_x^2
 \qquad\text{on }\{\nabla_w F^\lambda_x=0\}. \tag{2}
$$
Bounded height, without any derivative control on the passages, gives this estimate.

At $\lambda=1$, a critical point in both $x$ and $w$ additionally satisfies
$$
 y_A+y_C=y_B+y_D .
$$
Thus the two diagonal pairs are
$$
 A=(x-a,y-b),\quad C=(x+a,y+b),\quad
 B=(x+b,y-a),\quad D=(x-b,y+a)
$$
for their common center $(x,y)$. They give the desired square. Collapse is excluded by disjointness in the region of the tests.

## 4. An interior linking plane without any graph selection

At $x=x_0$ write $f_\lambda=F^\lambda_{x_0}$. The linear plane
$$
 L=\{\xi_A=\xi_B,\ \eta_C=\eta_D,\ b=0\}
$$
has dimension $m$ and $f_0=Q=0$ on $L$. For every $\epsilon>0$ there is a homeomorphism $\Psi$ of $\mathbb R^{2m}$ at bounded distance from the identity such that
$$
 d_0^2/2-\epsilon\le f_1(\Psi v)\le D_0^2/2+\epsilon,\qquad v\in L. \tag{3}
$$

In fact integrate a time-dependent vector field in the $\lambda$ direction. For $c=\partial_\lambda f_\lambda$ let $c_*$ be its clipping to $[\lambda d_0^2-\epsilon,\lambda D_0^2+\epsilon]$. Use
$$
 \dot w=(c_*-c)\frac{\nabla f_\lambda}{|\nabla f_\lambda|^2}
$$
with zero value where the gradient vanishes. By (2) the vector field vanishes on a neighborhood of each such zero. Elsewhere it is locally Lipschitz. It is uniformly bounded because $|c|=O(1+|w|)$ and $\nabla f_\lambda=\nabla Q+O(1)$ grows at least linearly at infinity. Its flow is global for this finite interval, invertible by reversing time, and moves every point a bounded distance. The derivative of $f_\lambda(w(\lambda))$ along it is $c_*$. Integration from $L$ gives (3).

## 5. The end estimates

At either end $x=x_\pm$, put $d=d_x$, $D=D_x$. For any critical point in $w$ of $F^1_x$ we have $d/2\le a,b\le D/2$ by (1). The two points on the first passage have abscissas $x-a,x+b$, and on the second $x-b,x+a$. By (G) each of these four abscissas is attained just once on its corresponding passage. The intervening subarc stays between its endpoint abscissas, with strict inequalities in its interior, by continuity and uniqueness. In particular it stays within the tested slab.

For a simple smooth arc from a left endpoint to a right endpoint with this property, the integral of $y\,dx$ lies between the minimum and maximum ordinates times the horizontal displacement. Close the arc by dropping at the right endpoint to a line strictly below its minimum, returning along that line and ascending at the left. This is a Jordan curve enclosing an area between the corresponding two rectangular areas. Green's theorem gives the bounds. No monotonicity in the interior of the arc is needed.

Apply this to the action formula of §2 on both passages. It gives
$$
 d(a+b)-2ab\ \le F^1_x(w)\le\ D(a+b)-2ab .
$$
Using $c(a+b)-2ab=c^2/2-2(a-c/2)(b-c/2)$ we get
$$
 \frac{d^2-(D-d)^2}{2}\le F^1_x(w)\le\frac{D^2}{2}. \tag{4}
$$

## 6. Relative degree forces a true square

For (H) take $F=F^1_x$ as a function on the whole slab $[x_-,x_+]\times\mathbb R^{2m}$. Choose a threshold $T$ strictly between the end upper bounds in (4) and the middle lower bound in (3), with $\epsilon$ small enough. For (L) instead take $F=-F^1_x$ and use the opposite bounds. In either case:
* all critical values of the restrictions of $F$ to the two end faces are below $T$,
* $F>T$ on $\{x_0\}\times\Psi L$.

Suppose there is no full critical point in the open slab. Then the slab admits a descending flow, tangent to the end faces, which carries every compact set below $T$ in finite time and fixes points already sufficiently far below $T$. Here are details. Choose $T'<T$ still strictly above all end critical values. The field $-(\chi(x)\partial_x F,\nabla_w F)$, where $\chi$ is nonnegative, positive in the interior and zero at both ends, decreases $F$ at rate
$$
 R=\chi(x)|\partial_x F|^2+|\nabla_w F|^2>0
$$
on $F\ge T'$. Divide by $R$ there and multiply by a smooth cutoff in $F$ zero near and below $T'$, one for $F$ at least $(T'+T)/2$. Extend by zero below the cutoff. The field is bounded since the quadratic gradient dominates at infinity, and the flow decreases $F$ at unit rate above the latter level. Choose $\chi$ smooth, for instance the product of distances to the two faces.

Let $N$ be a negative definite $m$-plane for the quadratic part of the chosen $F$. It complements $L$ since the quadratic part vanishes on $L$. For large $R_0$, flow the compact cylinder
$$
 [x_-,x_+]\times\{v\in N:|v|\le R_0\}
$$
until it lies in $F<T$. Its lateral boundary remains fixed because there $F$ is uniformly below $T'$. Its end faces stay in their respective slices. Write the resulting map as $(X(x,v),W(x,v))$. With $\pi_N$ the projection onto $N$ along $L$, consider
$$
 (x,v)\longmapsto\big(X(x,v),\ \pi_N\Psi^{-1}(W(x,v))\big).
$$
This map has degree one at $(x_0,0)$. Indeed interpolate linearly to $(x,v)$. On the end faces the first coordinate stays separated from $x_0$. On the lateral boundary the second coordinate differs from $v$ by a bounded amount independent of $R_0$, by the displacement bound for $\Psi^{-1}$. Choose $R_0$ greater than this bound. The degree therefore equals that of the identity.

A preimage has $X=x_0$ and $W\in\Psi L$, impossible below $T$. There must be a full critical point, proving the smooth case.

## 7. Passage to compact Jordan arcs

Approximate the original compact arcs by disjoint smooth embedded arcs, keeping single graphs on slightly smaller open neighborhoods of the four closed windows in (G). Choose finitely many disjoint closed abscissa intervals inside the graph neighborhoods with the test windows in their interiors, merging overlaps. Each chosen interval corresponds to a single subarc crossing it from left to right, and all remaining portions lie in the complementary vertical slabs. Use the simple polygonal interpolation theorem of Boedihardjo and Geng as stated in [Asano–Ike, Lemma 3.2](https://arxiv.org/abs/2609.11598v3), prescribing every cut time on each arc. The mesh tends to zero, giving uniform convergence. Each complementary part stays in its vertical slab by convexity, and the retained graph pieces have strictly increasing horizontal coordinate. Round corners in small disjoint disks, maintaining strict horizontal increase on the interior graph neighborhoods. For instance smooth the two affine pieces by local convolution with an even nonnegative kernel, using that the two nonopposing velocities have a common positive projection. Disjointness persists by the positive distance between the compact arcs.

Extend the smooth arcs to proper lines outside the part needed by the slabs, continuing past their outer ends and returning to the horizontal axis far to the left and right. These extensions can be taken in strips of heights $H+o(1)$ and cannot enter the tested region. For example the outer cut endpoints can be rounded to horizontal straight segments before extending. The remote Hamiltonian adjustment of §2 changes no tested fibers. Take a common enclosing strip of height $H+o(1)$ centered on the same axis. By compactness the new $d_x$ have lower limits at least their original values and the new $D_x$ have upper limits at most their original values. Hence the strict inequalities persist, and all corner windows at the ends still lie inside the retained graph neighborhoods.

The resulting squares lie on the approximating pieces. Indeed their center abscissas are between the two end tests and their horizontal distances from their centers are bounded by half the strip height by (1). By compactness a subsequence converges to a square on the original pair. Adjacent vertices lying on different passages have a uniform positive separation, ruling out collapse.

## Scope

The signed action in this proof can be arbitrarily large on other auxiliary critical branches at the middle test. Transport of $L$ avoids any need to bound those branches. At the end tests the relative degree proof does require control of critical values of possible partial squares. Condition (G) is a convenient sufficient condition for that control. The argument has no general bound on those end values in a passage with unrestricted winding around its possible corner points.

[Exact test for polygonal passages](../PASSAGES.md)
