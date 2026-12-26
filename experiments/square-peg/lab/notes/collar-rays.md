# Relative phase along a simple ray of missing corners

Status: Proof draft

This supplements [the collar phase test](collarphase.md). Under an
additional finiteness hypothesis one continuous choice of phase works
for **every** sufficiently shallow passage, with a quantitative error
given by area. A separate example shows why even this conclusion need
not give a connected set of marks for the horizontal reference primitive
if one uses only the action identity along a ray.

## 1. A residue defined by first hits

Use one side rectangle of the collar test, truncated at a fixed positive
depth $r_0$. Write $W(u)$ for the physical area of its strip of depths
between $0$ and $u$. Thus $W(u)\to0$ by nullity of the base arc. Use
the primitive $\lambda=(x\,dy-y\,dx)/2$ and the anchored passage
primitive $P_\eta$ of that test. Residues are taken modulo $A$.

Let $\beta$ be a simple arc from a point $p$ in the relative interior
of the bottom to a point in the relative interior of the top, otherwise
in the open rectangle. Orient it from $p$ and assume it is locally
regular $C^1$ away from $p$. Suppose a continuous phase $g$ along the
positive-depth arc satisfies
$$
             g(V)-g(U)=\int_{\beta[U,V]}\lambda\pmod A.          \tag{1}
$$
For a passage $\eta$ let $Q_\eta$ be its first hit **in the order
along $\beta$ from $p$**. This exists by separation and compactness.
There is a residue $b=b(\beta,g)$ such that for every passage of
maximum depth $u<r_0$,
$$
           d_A\big(g(Q_\eta)-P_\eta(Q_\eta)-b\big)\le W(u).     \tag{2}
$$
No integral of $\lambda$ along $\beta$ all the way to $p$ is assumed.

Indeed let $\xi$ be a passage whose maximum depth is strictly below
the minimum depth of $\eta$. The first hit of $\xi$ precedes that of
$\eta$ on $\beta$, since $\eta$ is in the upper component cut out by
$\xi$. For now require that $\xi$ meets $\beta$ only once. Use the
loop formed by

* the prefix of $\xi$ to $Q_\xi$,
* $\beta$ from $Q_\xi$ to $Q_\eta$,
* the reversed prefix of $\eta$ from $Q_\eta$,
* the left end segment back to the start of $\xi$.

This is a Jordan loop by the first-hit rule for $\eta$ and the single
hit of $\xi$. Before $Q_\eta$ the ray stays on the bottom side of
$\eta$, hence within depth $u$. The whole loop and its bounded
interior lie in the closed strip through depth $u$, which is a
topological disk. By (1) and the common anchor, its signed area is
$$
        \big(g(Q_\eta)-P_\eta(Q_\eta)\big)
        -\big(g(Q_\xi)-P_\xi(Q_\xi)\big)\pmod A .
$$
Thus the two residues have distance at most $W(u)$. There are passages
meeting the ray just once at arbitrarily small maximum depths, as
shown below. Comparing any two passages to a third such passage below
both gives a Cauchy limit $b$ as depths tend to zero. Sending $\xi$
to depth zero in the original comparison proves (2).

## 2. Finitely many rays

Suppose finitely many such rays start at the same $p$ and are mutually
disjoint except there. There exist arbitrarily shallow passages meeting
each exactly once, transversely.

To see this, order their top endpoints from left to right. Consecutive
rays and the top arc between them bound Jordan disks. At the two ends
use the outer rays and the corresponding rectangle boundary arcs
through the left and right sides. These are the complementary sectors,
by successive applications of the crosscut theorem. Choose crossing
points on the rays tending to $p$. In each intermediate sector connect
the chosen neighboring points through its interior by an arc shrinking
to $p$. In each outer sector connect the chosen point to a point on
the vertical end tending to the bottom corner, staying arbitrarily
close to the corresponding bottom arc. These choices follow by mapping
each closed sector homeomorphically to a closed disk. On the disk use
chords for the shrinking arcs and slightly inset boundary arcs with
short radial ends for the outer sectors. The boundary arcs in the
latter construction tend to the prescribed bottom subarcs.

At each chosen crossing take a short transverse segment in a regular
chart, and at the rectangle ends take short physical normal segments.
The incident arcs can be joined to these segments in arbitrarily
small neighborhoods within their respective sectors, since each
boundary is locally a regular graph there. For detail, in each sector
join the two inner ends of the segments by a polygonal path in the
open sector within the chosen depth bound, using the preceding arcs
and small graph neighborhoods for access. Erase loops and trim at the
first contact with the terminal segment and the last preceding contact
with the initial one. The remaining portions of both end segments
have positive length since the polygonal path is compact in the open
sector. Round the finitely many corners there. Distinct sectors give
disjoint open arcs, so this constructs the desired smooth passage.

Now take an interval and side on which the assertion (1) of
[the collar test](collarphase.md) holds. Suppose in this rectangle at
depths $0<r<r_0$ the domain of the phase relation $\mathcal G$ is
precisely the union of these rays. Suppose also that on each ray a
finite list of phases satisfying (1) exhausts the fibers of
$\mathcal G$, with each listed value belonging to the fiber. Then
**one ray and one phase on it have $d_A(b)=\tau$**. Indeed apply the
collar test with tolerances tending to zero to the singly crossing
passages just constructed, choosing each sufficiently shallow. Pass
to a subsequence fixing the ray and phase. The selected contact is
necessarily the first hit there, so (2) gives the assertion. For this
fixed choice every passage of maximum depth $u<r_0$ satisfies
$$
        \left|d_A\big(g(Q_\eta)-P_\eta(Q_\eta)\big)-\tau\right|
                        \le W(u).
$$
If the hypotheses hold on both sides of the selected interval with
the same tip, the conclusion applies separately to each side there.

For example, (1) holds on a smooth family of exact completion triples
whose three old corners run on smooth regular trace patches with their
ordinary primitive increments. Indeed $X^*\lambda+Z^*\lambda
=Y^*\lambda+\beta^*\lambda$ by [L215 §3](spiralgates.md). In general
one must check the hypotheses on rays and lifts separately. Smoothness
of the trace away from finitely many points alone has supplied neither
finiteness assertion. Even a continuous phase label need not specify a
continuous choice of triples.

## 3. A ray that loses the horizontal phase marks

Here we construct an **abstract phase relation**. We do not claim it
comes from completion triples on any Jordan curve. Use the identity
chart on the unit square, anchor zero at $(0,0)$, $A=1$, and
$0<\tau\le1/2$. The horizontal reference is $H(x,y)=-xy/2$.

Start with the upward vertical diameter $x=1/2$. For $j\ge1$ use
disjoint disks of centers $c_j=(1/2,2^{-j})$ and radii
$\rho_j=2^{-j-3}$. In each disk replace the upward diameter as
follows, giving coordinates relative to its center. Put $\rho=\rho_j$,
$q=\rho/2$, $N=\lceil10/\rho^2\rceil$. First follow the spiral
$$
  z(t)=\rho(1-t+t^2/2)
          \exp\big(i(-\pi/2+2\pi N t^2)\big),\qquad 0\le t\le1.
$$
Next follow
$$
  (x(v),y(v))=\big((q/4)\sin(2v),-q\cos v\big),
                         \qquad 0\le v\le\pi .
$$
Finally follow $-z(t)$ with $t$ decreasing from one to zero.

The two spirals are disjoint by strict radial monotonicity and
antipodal positions at each common radius. The connector has strictly
increasing height and lies strictly inside radius $q$ except at its
ends, since $\cos^2v(1+\sin^2v/4)<1$ for $0<v<\pi$. The two outer
tangents point upward and the tangents at the connector joins point
right. All pieces are regular, so arclength gives a regular $C^1$
parametrization locally off the bottom. The disks shrink to the bottom
point $p=(1/2,0)$ and meet no other portion of the resulting ray
$\beta$.

The two centered spiral integrals cancel, and the connector integral
is zero by central symmetry reversing its orientation. Translation
adds the same endpoint term as for the original diameter. Thus every
complete replacement preserves the primitive increment. Set
$g(1/2,y)=\tau+y/4$ on the untouched portions, extending by (1) across
each replacement. Use just this one phase on the ray and empty fibers
elsewhere. The relation is closed relative to positive depths. On
horizontal levels between disks the first hit has
$g-P_\eta=\tau+y/2$, so $b=\tau$ modulo one. Hence (2) gives the
passage test with error at most $u$ on **every** passage of maximum
depth $u<1$.

Nevertheless, the centered integral on the inward spiral alone is
at least $\pi N q^2\ge 5\pi/2$. Translation changes this by at most
$|c_j|\rho_j<1$, and $H$ varies by at most $1/2$. Thus on each
inward spiral a real lift of $g-H$ changes by more than one and
attains an integer. For every $0<e<\tau$ this gives a point missing
from the horizontal marks
$$
              M_e=\{Q\in\beta:\ |d_1(g(Q)-H(Q))-\tau|\le e\}.
$$
These omissions occur arbitrarily close to $p$. A connected subset
of the ray corresponds to an interval in its arc parameter, so no
connected subset of these positive-depth marks has distance zero
from the bottom. The example shows why the action identity and a
uniform first-hit estimate alone do not remove the extra hypothesis
in the horizontal barrier argument of the collar test.
