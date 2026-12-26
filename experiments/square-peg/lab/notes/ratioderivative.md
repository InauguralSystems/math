# The derivative of the directed action reads a rectangle size

Status: Proof draft

## 1. Result

Use the directed action $\lambda(k)$ of [L309](sideratio.md)
on a Jordan curve of trace area zero, diameter $D$ and enclosed
area $A$. At every $k>0$ where $\lambda'(k)>0$ exists, the
curve has an inscribed rectangle of sides
$$
                   x=\sqrt{2\lambda'(k)},\qquad y=kx.             \tag{1}
$$
In particular, **in the absence of a square** $\lambda$ is
differentiable at $1$ and $\lambda'(1)=0$. More strongly the
Lipschitz constant on a shrinking neighborhood of $1$ tends
to zero in that case.

Write $\theta=\arctan k$ and $C(\theta)=\lambda(\tan\theta)$,
extended at $0,\pi/2$ by $0,A$ respectively. There is a measurable
choice $d(\theta)$, zero or an actual rectangle diagonal at that
angle between a side and diagonal, with
$$
                  C'(\theta)=d(\theta)^2/2\ \text{a.e.},\qquad
                  \int_0^{\pi/2} d(\theta)^2\,d\theta=2A .        \tag{2}
$$
One can take $d$ zero wherever $C'$ does not exist or is zero.
For the largest possible diagonal $Y(\theta)$, zero if absent,
this gives on **any Jordan curve**, including a trace of positive
area,
$$
           \int_0^{\pi/2} Y(\theta)^2\,d\theta
                                      \ \ge\ 2|\overline\Omega|. \tag{3}
$$
A circle has equality. This last integral bound does not rely
on choosing a labeling of the shorter side. Both angles of a
nonsquare rectangle count. We make no novelty claim for the
integral inequality. The selector used here records the real
forward integrals of L309.

## 2. Parameter covectors

Use $A=\pi$ for the proof and the ordinary positive representatives
of [L298](chordtime.md). Take arbitrary smooth approximations
converging as positive traversals with the same area. By
[L308](sidecharts.md) we can choose the charts to converge
uniformly to one fixed area chart. For the smooth objects $E_j$
use the ordinary family
$$
 V_j=Rq_*\operatorname{Hom}^{\star}(E_j,G_k E_j),\qquad
      (G_k E_j)(u,t)=E_j(u,t+k\psi(u)),\qquad \psi(u)=|u|^2/2 ,
$$
where $q$ forgets $u$ and $k$ varies in a bounded open interval
of positive ratios. The first input is constant in $k$.
Write $t$ for output time minus input time in $V_j$.

Every nonzero covector $(k,t;\sigma,\tau)$ satisfies
$$
 \tau>0,\quad \frac{\sigma}{\tau}=\psi(u),\quad
 p_i=p_o+ku,\quad t=t_o-t_i-k\psi(u)                           \tag{4}
$$
for two positive covectors at the same displacement in $E_j$,
with normalized momenta $p_i,p_o$ and original times $t_i,t_o$.
Indeed the new output has parameter component $\tau\psi$ by
pullback. Use the internal Hom and proper image estimate of
[L301 §3](sideslope.md) with the full displacement in place
of angle. Projection is proper on closed parameter intervals by
compact supports at each fixed $j$. There is no nonzero pure
parameter covector in the output slot or the internal Hom, so
the same extraordinary restriction argument gives the claimed
slice calculation. For $u\ne0$ these data give a rectangle of
sides $|u|, k|u|$ with real directed action $-t$, by L309 §3.

Use
$$
   Q^i_{j,k}(t)=H^i R\operatorname{Hom}(E_j,T_{-t}G_kE_j).
$$
As in L301 (4), the degree $-1$ stalk on each parameter slice
is the right germ of $Q^0_{j,k}$, since that slice has compact
time support and no negative covectors. Stalk maps on vertical
lines lower $t$. For $-A<t<0$ a class is a witness if its
central restriction to $\operatorname{Hom}^0(J,T_{-t}J)$ is
nonzero. In this band the central maps are isomorphisms,
so the test also makes sense on germs and commutes with lowering.
There is a germ witness for $t<c_j(k)=-\lambda_j(k)$ in the
band, and none for $t>c_j(k)$, by the strict-sided tests in
L307 §2. L309 gives uniform convergence $c_j\to-\lambda$.

## 3. Uniform ranks

At fixed $k$ the maps of $Q^i_{j,k}$ across a fixed positive
gap have uniformly bounded rank for all late $j$. As in L301
§4 interleave both inputs with a fixed late pair to reduce to
finite rank at one smooth model. This works because $G_k$
preserves interleavings. Here are details of the change from
the angular base to the plane.

On a sufficiently small open convex box compare both inputs
with spatially constant families of their fibers over a single
nearby generic displacement. For the first object these fibers
are compactly supported finite constructible complexes on the
line by L301 §4. For the second they are translates. Pull back
both sheaves by the straight contractions of the box to that
displacement as there. Their normalized spatial momenta have
a fixed bound, also for the second object by the formula for
$G_k$. Thus D Proposition 3.9 gives comparison costs tending
to zero with box diameter, taking the generic displacement
inside the box. The Hom groups of the two constant families
at one fixed level are finite-dimensional by contractibility
of the box. This proves finite rank locally across any given
gap on sufficiently small boxes.

For the global step cover the compact spatial support by finitely
many slightly enlarged open square mesh cells, with cells in
each of the four parity classes of indices disjoint. On their
union the global Hom calculation is unchanged because the
internal Hom is supported over the original compact set. Every
intersection of color classes is a finite disjoint union of
small open boxes. For a cover by $n$ such colors, finite rank
on all intersections at gaps of size $g/2^{n-1}$ suffices to
obtain finite rank globally across $g$. Induct using the two-set
Mayer–Vietoris step of L301 §4 with the first color and union of
the remaining ones, splitting the gap in half. The intersection
with that union has a cover by at most $n-1$ colors with the
same intersection property. This proves the claim. Right germs
are covered as well by using two intermediate levels.

## 4. Selection across a missing slope

Fix $k_*>0$ and $t_*=-\lambda(k_*)$, strictly between $-A$
and zero. We claim that if $\lambda'(k_*)=p>0$ then every
sufficiently late approximation admits data of (4) with
$$
                (k_j,t_j,\psi(u_j))\to(k_*,t_*,p).               \tag{5}
$$
In particular the approximating ratio here is allowed to vary.
If this failed, along a subsequence a box about $(k_*,t_*)$
would miss a closed interval about $p$ in its interior in the
normalized slopes of (4). All slopes lie in $[0,M]$ with
$M$ strictly larger than all $D_j^2/2$ and $D^2/2$.

Use the **lower** fixed stalk argument of
[L238 §§4–6](splitangle.md). We detail the inputs to distinguish
this test from the dual version of L301. Use the split into
the two slope ranges on either side of the gap, with the same
two cutoff Hamiltonians. The parameter interval can be extended
by smooth reparametrization outside the box as in L301 §5.
Take the box compactly inside the central test band.
The [exact rectangle](rectglue.md) identifies the image at a
fixed lower stalk from a higher diagonal point with the
intersection of the two mixed-corner images in degree $-1$.
On a smaller box they lie in the image through a fixed
intermediate point on the central vertical. This last space
has uniformly bounded cardinality by §3 over $\mathbb F_2$.

Across $c_j(k)$ the image strictly shrinks as the test time
increases. Indeed take a witness germ just below $c_j(k)$.
If its image also came from above, lower both at the same $k$
to a vertical level below the fixed lower stalk in the two
orders, still above $-A$. By composition along ordered paths
this gives equality of two vertical continuations. The central
restriction of the first is nonzero, and the second cannot
have this property. No compatibility in varying $k$ of the
central tests is required.

Consequently $c_j(k)$ is among the finitely many thresholds
for membership of an element of the common image space.
Joint membership is the intersection of two downward closed
conditions, so each threshold is a minimum of two suprema.
As in L238 §6 each supremum has negative secant slopes in its
own closed slope range away from clipping at the box endpoints.
Uniform finiteness and the common Lipschitz bound allow passage
to a finite list for $-\lambda$ near $k_*$. Discard formulas
differing there and shrink so the others are interior. One
formula recurs on a sequence approaching $k_*$ and therefore
its negative secant range contains $\lambda'(k_*)$. This
contradicts the gap and proves (5). Since $p>0$, compactness
of the vertices gives (1) on the original curve.

## 5. Area and the square ratio

The angle function $C$ is locally Lipschitz on the open
interval by L309. Where differentiable with positive derivative,
(1) and the chain rule give
$$
              2 C'(\theta)=2(1+k^2)\lambda'(k)=x^2+y^2.
$$
Thus $0\le C'\le D^2/2$ almost everywhere. Integrate first
on interior intervals and use L309 (3) at both endpoints.
This proves (2) and the global Lipschitz bound. Rescale as
in L309. If there is no square, every rectangle with ratio
tending to one must have diagonal tending to zero, by compactness.
Consequently the essential upper bound of $\lambda'$ tends to
zero on shrinking intervals about one. Absolute continuity proves
the asserted vanishing of the Lipschitz constants, hence also
of the derivative there.

For (3) the maximum diagonal extended by zero is upper
semicontinuous on the open angle interval, again by compactness.
Approximate an arbitrary Jordan curve from outside by the
analytic levels of [L300 §4](sideintegral.md), whose enclosed
areas decrease to the closed-domain area. At fixed interior
angle the limsup of the maximal diagonals on the smooth levels
is bounded by the maximal diagonal on the original curve.
Use (2) and reverse Fatou with a common diameter bound.
For a circle all angles have diagonal equal to the diameter.

In particular (2) gives an exact area integral through selected
sizes on null traces, including the possibility of zero values.
It does not force positive slope at the square ratio.
