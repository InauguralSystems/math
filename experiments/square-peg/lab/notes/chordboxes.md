# Prescribed sides from a box cover of the trace

Status: Proof draft

## 1. Result

Let $\Gamma$ be a Jordan curve of diameter $D$ with bounded open
domain $\Omega$. If the **upper box dimension of the trace** is
$p<3/2$, the set of lengths in $(0,D)$ missing as sides of inscribed
rectangles has Hausdorff dimension at most $2p-2$. In particular
almost every length in that interval occurs.

This removes the need in [L293](chordmesh.md) to cover the
**clock** by arcs of small image diameter. A trace box may contain
arbitrarily many passages of the curve. For rectifiable curves
[L292](chordaction.md) already gives every side.

Here is the single-length test behind the result. Assume the trace
has area zero, and use $r_j=2^{-j}$. Take all closed squares of the
axis-aligned grid of mesh $r_j$ meeting $\Gamma$. Enlarge each of these
by $r_j$ on every side. Let $N_j(s)$ count
ordered pairs of enlarged squares for which a point in the first and
a point in the second have distance $s$. Then, outside the countable
set $T$ of L293 §2, for $0<s<D$,
$$
 \sum_j r_j^2 N_j(s)<\infty\quad\Longrightarrow\quad
 \text{there is an inscribed rectangle with one side }s.          \tag{1}
$$
One can also use grids translated independently at each stage.

Use the notation
$$
 P=\gamma(a),\quad Q=\gamma(b),\quad Q-P=\rho e,\qquad
 e=e^{i\theta},\quad m=(P+Q)/2,\quad F=(\theta,h),\quad h=m\cdot e
$$
on the cylinder $X$ of ordered distinct clocks of a positive
traversal. Put $X_s=\{\rho=s\}$, $U=\{\rho>s\}$ and $M=F(X_s)$.
The target cylinder has orientation $dh\wedge d\theta$, the source
has $da\wedge db$. Write $d$ for the degree of $F$ on $U$, defined
off $M$. It is locally constant there, zero near either end, since
$\overline U$ is compact in $X$.

Under the sum condition $M$ is null. Indeed the part of $X_s$ in
one pair of squares has record diameter $O_s(r_j)$ by smoothness
of the spatial formula away from zero displacement.

## 2. An integrable degree from the open set

For free variables $\theta,h,z$ set
$$
 P=(h-s/2)e+z\,ie,\qquad Q=(h+s/2)e+z\,ie.
$$
For a smooth compactly supported function $f$ on the plane write
$u=f(P)$, $v=f(Q)$ and
$$
 L_f=\int_{\mathbb R} v\,\partial_z u\,dz,\qquad
 G_f=\int_{\mathbb R} uv\,dz,\qquad
 Z_f=\int_{\mathbb R} zuv\,dz .
$$
These are functions of $\theta,h$. We have
$$
               s L_f=-\partial_\theta G_f-\partial_h Z_f .       \tag{2}
$$
Indeed $(\partial_\theta+z\partial_h)(uv)$ equals
$(h+s/2)\partial_z(uv)-s v\partial_z u$. Integrate in $z$.

Take $f_j$ to be $\mathbf1_\Omega$ convolved with a fixed smooth
nonnegative unit-mass kernel scaled to support in the disk of radius
$r_j$. We claim
$$
                \|L_{f_{j+1}}-L_{f_j}\|_1\le C_s r_j^2 N_j(s)    \tag{3}
$$
for all sufficiently large $j$. Expand the difference as
$$
 \int (v_{j+1}-v_j)\partial_z u_{j+1}\,dz
             -\int (u_{j+1}-u_j)\partial_z v_j\,dz .
$$
Here integration by parts has placed a derivative on the unchanged
factor. Each integrand is $O(1/r_j)$ and can be nonzero only where
both endpoints are within $r_j$ of the trace. Thus they lie in the enlarged
squares of a counted pair. A given pair for the two free endpoints has volume $O_s(r_j^3)$
in $(\theta,h,z)$. The angle varies by $O_s(r_j)$, and at fixed
angle $P$ varies in area at most $9r_j^2$ with unit Jacobian.

Thus $L_{f_j}$ converges in $L^1$ to some $L$. In distributions
$sL$ is the right hand side of (2) for $f=\mathbf1_\Omega$,
since the products converge in $L^1(d\theta\,dh\,dz)$. All
integrals have common bounded spatial support and at fixed angle
each of $P,Q$ has unit Jacobian in $(h,z)$. In particular this
distribution is independent of the regularization.

## 3. The polygon identity and localized cancellation

We show $L=d$ almost everywhere and
$$
       \int d(\theta,h)\,\partial_h(\chi(\theta,h)h)\,dh\,d\theta=0 \tag{4}
$$
for smooth compactly supported $\chi$ locally constant on a
neighborhood of $M$. Its values near different parts of $M$ may differ.

First take a positive simple polygon and a generic positive $s$.
In the edge-pair cells the levels are smooth conic arcs or straight
lines. Exclude the finitely many critical distances on the cells
and their faces, the vertex distances and the distances between
parallel supporting lines. The boundary of $U$ consists of finitely
many piecewise smooth closed contours oriented with $U$ on the left.
The signed area formula and Stokes give, for smooth compactly
supported $\varphi$ and $\partial_h\Psi=\varphi$,
$$
 \int d\,\varphi\,dh\,d\theta=\int_{\partial U}\Psi\,d\theta .
$$
For almost every angle the contributing incidences $Q=P+se$ avoid
vertices and parallel edges. In the last integral each has sign
$\operatorname{sgn}\det(P',Q')$ in increasing angle. Indeed the
displacement has Jacobian $\det(-P',Q')$ in positive polar coordinates
$d\rho\wedge d\theta$, and the outward side is toward smaller $\rho$.
Along the positive traversal of $P$, the jump of
$\mathbf1_\Omega(P+se)$ there is $\operatorname{sgn}\det(Q',P')$.
Integration by parts in the first clock therefore gives
$$
 \int d\,\varphi\,dh\,d\theta
  =\int_0^{2\pi}\oint_\Gamma \mathbf1_\Omega(P+se)
                  \varphi(\theta,P\cdot e+s/2)\,d(P\cdot e)\,d\theta .
$$
This is the pairing with $L_f$ for $f=\mathbf1_\Omega$, interpreted
by (2). Indeed in the $P$ plane the distributional derivative of the
indicator in the $ie$ direction is the boundary measure $d(P\cdot e)$
for this orientation. Mollify both factors. In the derivative term
move the convolution onto the other factor times the test function.
At almost every angle the finitely many incidences have zero boundary
length, so dominated convergence on the fixed boundary applies, with
a uniform bound from the perimeter.

Now take $\Psi=\chi h$. On each contour $\chi$ is constant, while
$$
 s h\,d\theta=d\left[A(b)-A(a)+\tfrac12\det(P,Q)\right],
 \qquad dA=\tfrac12\det(\gamma,d\gamma)
$$
by [L292 (1)](chordaction.md). Take the forward lift of the two
clocks, so the bracket is single valued even around the cylinder.
This proves (4) on polygons.

For the original curve take simple positive polygonal traversals
converging uniformly, with generic polygon levels tending to $s$.
Such approximations can be made by first using analytic inner
conformal levels and then approximating the regular levels by
polygons. The polygon indicators converge in $L^1$ by winding
stability and trace nullity. Thus (2) gives distributional
convergence of their degrees to $L$. This also works with varying
levels since translation is continuous in $L^1$.

The polygon record sets eventually stay in any neighborhood of
$M$ by compactness. Off $M$ the degrees agree with the original
degree locally for all sufficiently late polygons. Indeed near
a fixed target off $M$, no preimage can lie in a sufficiently
thin closed band $|\rho-s|\le\epsilon$, also throughout a short
homotopy of the record maps. Excise that band and use stability
on the fixed set $\rho>s+\epsilon$. Hence $L=d$ off $M$ almost
everywhere, which suffices by nullity. For (4) the same $\chi$
works on every sufficiently late polygon, so distributional
convergence gives the identity.

## 4. What a loop in the complement measures

Compactify the record cylinder to a sphere with poles $h=\pm\infty$.
Suppose **every continuum contained in $M$** has at most two
complementary domains on this sphere. We claim (4) forces $d=0$
everywhere off $M$.

Take a smooth simple closed curve $C$ in the cylinder missing $M$.
Write $E$ for either side on the sphere, with boundary orientation
from $E$, and put
$$
                  A(E)=\int_{\partial E}h\,d\theta .
$$
Then
$$
                     \int_E d\,dh\,d\theta=d(C)A(E).              \tag{5}
$$
In fact smooth the indicator of $E$ across $C$ inside a collar
where $d=d(C)$, and cut off beyond the support of $d$ and $M$.
Use it as $\chi$ in (4). The term with $\partial_h\chi$ tends
after integration to $-d(C)A(E)$ by Stokes, proving (5).

For a continuum $K\subset M$ separating two points $p,q$ off
$M$, with $q$ a pole, write $E_p(K)$ for the component containing
$p$. Fix $R$ with $M$ in the open band $|h|<R$. Define
$$
 A_p(K)=|E_p(K)\cap\{|h|\le R\}|
                     -2\pi R\,\mathbf1_{\{E_p(K)\text{ contains a pole}\}} .
                                                                    \tag{6}
$$
The $p$ side contains at most one pole. This is independent of
increasing $R$. The same formula gives $A(E)$ on smooth loops
separating $p,q$ in this band by Stokes. It is positive if the
$p$ side contains no pole.

Among **components of $M$** separating the poles, at most one has
zero signed area on its lower side. In fact their lower domains
are strictly nested, with positive area differences. A second such
component lies in one of the two domains of the first. If in its
upper domain, the lower domain and the whole first component lie in
the lower domain of the second by connectedness. This latter open
set also meets the upper domain of the first near a boundary point
of that upper domain. This gives strictness. The two sides have
opposite signed areas by nullity.

Suppose $d(p)\ne0$. If a zero-area separating component exists,
take $q$ to be the pole on the same side of it as $p$. Otherwise
take either pole. Then **every continuum $K\subset M$ separating
$p,q$ has $A_p(K)\ne0$**. Indeed its containing component also
separates $p,q$. The two domains for that component are contained
in the respective domains for $K$, so their areas agree within
the band by nullity and their poles agree.

Take compact smooth neighborhoods $W_j$ of $M$ inside successively
smaller metric neighborhoods, missing $p,q$ and staying in the open
band. Use smooth cutoffs and regular levels. Their finitely many
boundary circles split the sphere into a tree of regions, with a
circle for each edge. This follows by adding one separating circle
at a time. On the tree path from $p$ to $q$, each region outside
$W_j$ has constant degree, agreeing with the values on its adjacent
circles. Since $d(p)\ne d(q)=0$, some connected piece of $W_j$
has **two facing boundary circles on the path with different degrees**.

Take a subsequential Hausdorff limit $K$ of these compact connected
pieces. It is a continuum in $M$ separating $p,q$, since any compact
path avoiding the limit would eventually miss the pieces. It therefore
has exactly two domains. For each of the two circles the indicator
of its $p$ side converges pointwise off $K$ to that of $E_p(K)$.
In fact every point there can be joined to $p$ or $q$ by a compact
path missing $K$, hence eventually missing both circles.

Apply (5) to these two sides. Their left sides converge to the same
limit by integrability. By (6) their area factors converge to the
same **nonzero** number, using also the eventual side of the other
pole. Thus the two integer degrees approach one another. This
contradicts their being distinct and proves the claim.

## 5. A nonzero degree and the size of the exception

Suppose no rectangle of side $s$ exists. Then $F:X_s\to M$ is
a homeomorphism. Indeed two distinct equal records give two
parallel chords with the same perpendicular bisector, hence a
positive rectangle. For $s\notin T$, every continuum in $X_s$
has at most two complementary domains on the source sphere.
The same holds in $M$ by Alexander duality, since the reduced
zeroth homology of the complement is the first Čech cohomology
of the continuum. Section 4 therefore gives $d=0$ everywhere off $M$.

Here is a direct contradiction that uses the full open set $U$.
Identify the source cylinder with the punctured plane by an
orientation-preserving chart. For a diameter chord $c\in U$ take
the planar vector field $B(x)=x-c$. On $M$ prescribe the vector
$B\circ(F|_{X_s})^{-1}$. Extend continuously to the target cylinder
coordinatewise, then approximate near $F(\overline U)$ by a smooth
planar vector map $T_0$ having zero as regular value. Keep the
approximation on $M$ closer than the minimum magnitude there.
By homotopy on $\partial U\subset X_s$ and the composition rule,
$$
 1=\deg(B,U,0)=\deg(T_0\circ F,U,0)
   =\sum_{\substack{y\in F(\overline U)\\T_0(y)=0}}
                   \operatorname{sgn}\det DT_0(y)\,d(y)=0 .
$$
Only finitely many zeros occur, all off $M$. This proves (1).

Finally take any $p<q<3/2$ under the dimension assumption of §1.
There are $O(r_j^{-q})$ trace squares, and each ordered pair of
enlarged squares has a length interval of size $O(r_j)$. Grid the
length axis at mesh $r_j$. Each pair contributes to only a bounded
number of cells. Consequently the cells containing some $s$ with
$r_j^2 N_j(s)\ge j^{-2}$ number $O(j^2 r_j^{2-2q})$. A divergent
sum in (1) requires infinitely many such hits. Their tail covers
have $t$-content tending to zero for every $t>2q-2$. Adjoin the
countable set $T$ and take $q\downarrow p$.

The length tested is a single side. The estimate gives no equality
with its companion, and at box dimension $3/2$ the dimension bound
alone yields no measure conclusion.
