# A thin annulus with repeated turns

Status: Proof draft

## 1. How much winding is allowed?

Suppose $\Gamma$ is square-free, normalize its open area to
$\pi$ and use the area chart $\phi$ of [L221](balancedlevels.md).
Write the model point as $z(t,u)=\sqrt{1+2u}\,e^{it}$.
The following strengthens [L225](fourcurves.md) and gives an
independent way to prepare the test curves.

For a Jordan curve $\Lambda$ making one positive turn about zero
write
$$
 N(\Lambda)=\frac1{2\pi}
     \sup_{s\le s'\le s+1}|T(s')-T(s)|,
$$
where $T$ is a lift of the angle of a period-one traversal,
so $T(s+1)=T(s)+2\pi$. This measures the largest angular
excursion over a subarc, including the whole lap. It is independent
of choice of starting point, lift and positive clock. It does
not count the total angular variation.

**Claim.** There is a constant $\delta>0$ with the following
property. For each of four Jordan curves $C_i$ let
$\Lambda_i=\phi^{-1}(C_i)$ enclose zero and lie in $|u|\le e_i$.
Assume
$$
       \max_i e_i(1+N(\Lambda_i))<\delta,\qquad
                       A_X+A_Z=A_W+A_Y,                         \tag{1}
$$
where the $A_i$ are enclosed open areas. Then there is a square
$$
 (W,Y)=(m+iv,m-iv),\qquad m=(X+Z)/2,\qquad v=(X-Z)/2
$$
with each point on its assigned $C_i$. A constant configuration
is allowed only if the four curves have a common point.

For instance, in a collar of width tending to zero one can
allow unboundedly many complete turns provided the largest
excursion times the width tends to zero. Even one backward
turn prevents uniform convergence to the circle as traversals.
It is important to apply the change with unequal areas **last**.
Then no control on the angular displacement of each individual
preparation is necessary.

## 2. A single area-corrected test

First take analytic regular model curves. Write
$\beta_i=(A_i-\pi)/(2\pi)$ and
$b=(\beta_X+\beta_Z)/2=(\beta_W+\beta_Y)/2$.
Thus $|\beta_i|\le e_i$ and $|b|\le\max e_i$. For one test
omit the index, writing $e=e_i$ and $\Lambda=\Lambda_i$.
We claim that the level circle $u=b$ can be sent to the curve
$\Lambda$ translated in height by $b-\beta_i$ at cost
$$
                          O(e(1+N(\Lambda))).                   \tag{2}
$$
When $e=0$ there is nothing to do.

This is the annular argument of [Asano and Ike, Lemmas 5.2–5.3](https://arxiv.org/pdf/2412.21057v5)
written for the actual Hamiltonian acting on one factor. Map a
round annulus conformally onto the annulus between $u=-2e$ and
$\Lambda$, matching the inner boundaries. The analytic boundaries
give a smooth regular extension by boundary correspondence and
reflection. Use the images of concentric circles to obtain a
nested family $P(s,\alpha)$ for $0\le s\le1$, with $s$ affine
in log radius increasing from inner to outer and $0\le\alpha\le
2\pi$. Write $T_s(\alpha)$ for lifted polar angle, $B(s)$ for
enclosed area. Then
$$
               \operatorname{osc}_{[0,2\pi]} T_s
                           \le 2\pi(N(\Lambda)+2).
$$
Indeed $T_s(\alpha)-\alpha$ is periodic and harmonic on this
cylinder. Its boundary oscillations are at most
$2\pi(N(\Lambda)+1)$, using monotonicity of the angular
parametrization of the inner circle. Add an affine function of
$s$ to make the minima on the two ends agree. The maximum
principle bounds the oscillation on each slice. Adding $\alpha$
back gives the assertion.

Translate each $P(s,\cdot)$ vertically in the $(t,u)$ chart
by $b-(B(s)-\pi)/(2\pi)$, obtaining $Q(s,\cdot)$ of constant
enclosed area $\pi+2\pi b$. The initial and final curves are
the ones in (2). With $\omega=du\wedge dt$ the normal velocity
form along this path has coefficient
$$
 \omega(Q_s,Q_\alpha)=
       \omega(P_s,P_\alpha)-\frac{B'(s)}{2\pi}\partial_\alpha T_s .
$$
Subscripts on $P,Q$ mean derivatives. The first term is positive
and integrates to $B'(s)$, by the annular parametrization and
the area formula. Thus the coefficient integrates to zero on a
lap. On every subinterval of $[0,2\pi]$ its integral has magnitude
at most $B'(s)(N(\Lambda)+3)$. Take the negative primitive to
give the Hamiltonian on the moving circle. Its oscillation is
bounded by this same quantity. Normalize it to vanish at the
initial angle, extend constantly in the transverse direction
in smooth tubes and cut off to zero within the tubes. Compactness
in $s$ gives smooth tubes for the whole family. The Hamiltonian
flow has the prescribed normal velocity, hence takes the initial
curve to each indicated image, allowing reparametrization.
Integrating the oscillation proves (2), since
$B(1)-B(0)\le6\pi e$.

## 3. Balance after preparation

Apply §2 independently to the two factors of each product.
All intermediate curves stay in a fixed compact subannulus.
Use compact cutoffs in the other factor equal to one there.
Then apply [L221 §2](balancedlevels.md) with the constant
profiles $\beta_i$ of each pair. On the smaller angular band
the motion adds $\beta_i-b$ to each height. This statement
also holds when the starting heights are already $O(\max e_i)$,
by the same radial cutoff calculation. On the entire product
the angles during this **last** operation are fixed and all
heights stay $O(\max e_i)$. The cost of both stages on either
product is $O(\max_i e_i(1+N(\Lambda_i)))$.

Conjugate by the smooth product approximations of the area
chart as in L221 §3. On any sequence with this cost bound
tending to zero and chart indices tending to infinity, persistence
gives an intersection on every sufficiently late test. At all
intersections the angles just **after** the preparation in §2
must approach one another modulo a lap. Otherwise, taking limits
of these angles and using the final height bounds gives a
positive square on $\Gamma$. Thus for sufficiently small (1)
and large chart index both pairs are in the smaller band.
The last operation has then exactly undone the constant shifts.
Fixing the tests and taking the chart index to infinity gives
the claimed intersection on the actual curves. This is the
uniform sequential argument of L225 §4.

For rough tests use the inner conformal exhaustion and individual
area correction of L225 §4. Its model curves are analytic regular
since each parameter circle lies inside the disk. Heights converge
uniformly in the retimed parametrizations. The angular lifts can
also be taken uniformly close, with periodic differences, so
$N$ converges by its definition. In particular the strict bound
in (1) passes to every sufficiently late approximant, taking
its actual maximal absolute height in place of $e_i$. Compactness
proves the claim including for positive-area test traces.

## 4. How much area can be reached without a completion?

Fix three tests $C_X,C_Z,C_W$ satisfying the individual smallness
condition above. In the model chart record all possible last
points as the compact set
$$
 B=\{\phi^{-1}(m-iv): X\in C_X,\ Z\in C_Z,\ m+iv\in C_W\}.
$$
Include degenerate tuples. Put $A_*=A_X+A_Z-A_W$. Suppose the
horizontal circle $u=d$ misses $B$, and $A_0=\pi+2\pi d<A_*$.
Take any $k>d$ with $3\max(|k|,|d|)<\delta$ within the chart.
Slit the annulus $d<u<k$ along **any** angular line. In this
open rectangle take the component $G$ of the complement of $B$
meeting a full thin strip along the bottom. Such a strip exists
by compactness. Then
$$
                         \operatorname{area}(G)\le A_*-A_0 .     \tag{3}
$$
This is physical area since the chart preserves area. When
$A_0>A_*$ use the region below the baseline instead and reverse
the difference.

Here are details of the detour argument. If $G$ has larger area,
choose finitely many separated small closed squares inside $G$
with total area greater than $A_*-A_0$, by a fine grid and slight
shrinking. Connect them in $G$ to one short base interval on the
bottom edge by thin strips forming a tree. To see this, take
finitely many polygonal paths in the connected open set to the
chosen squares, starting with a vertical entrance through the
clear bottom strip. Subdivide at intersections and at square
boundaries, contract each square to a vertex, take a spanning
tree and prune unused branches. Thicken its edges and vertices
slightly, keeping the squares. The result is a polygonal disk
meeting the bottom in an interval and otherwise contained in
$G$, since every new branch joins disks by just one strip.
It stays clear of the slit and top. Its area exceeds the target
difference.

Inside this disk take a smaller disk of area exactly $A_*-A_0$
with the same base. For example identify the closed unit square
piecewise linearly with the disk, taking the bottom to the base.
Images of subrectangles of increasing height have continuously
increasing area from zero to the full area. Replace the base
interval of $u=d$ by the other boundary arc of this smaller
disk. This gives an essential Jordan curve avoiding $B$ and
enclosing exactly $A_*$. Starting its traversal at the slit,
all lifted angles stay in one interval of length $2\pi$, so
even across a lap boundary $N\le2$. Its maximal height therefore
satisfies (1). Using its image under $\phi$ for $C_Y$ contradicts
§1, proving (3).

This bounds area reachable even along paths that double back
many times, beyond the first-height estimate of L221 §5. The
assumption that the baseline misses $B$ matters. Nothing here
rules out barriers arbitrarily close to it, or supplies a
noncollapsing square on the original curve.
