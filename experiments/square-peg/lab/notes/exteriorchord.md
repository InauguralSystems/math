# Full chord support from exterior approximations

Status: Proof draft

## 1. Result

Let $\Gamma$ be **any** Jordan curve of diameter $D$ with bounded
open domain $\Omega$. Normalize the area of the **closed** domain
$\overline\Omega$ to $\pi$. Use the corrected exterior levels
$\Gamma_j$ of [L301 §2](sideslope.md), converging as positive
traversals, and their ordinary real-time objects $E_j$ on the
displacement plane. They have a limit $E$ with the following
closed reduced microsupport, in the notation of [L298](chordtime.md).
Write $L$ for closure after normalizing the time covector to one
and forgetting time, and put
$$
 A(\bar V,R)=(u,p),\qquad u=R-V,\qquad p=-i(R+V)/2 .
$$
Then
$$
 \boxed{\displaystyle
 A^{-1}L(E)=
 \{(\bar V,R):V,R\in\Gamma\}
       \ \cup\ \{(\bar V,V):V\in\overline\Omega\}.}              \tag{1}
$$
In particular the limiting lifetime $B$ of L301 for these models
satisfies
$$
                      B(s)>0\qquad(0<s<D).                      \tag{2}
$$
At each such $s$ every sufficiently late model has two distinct
chords with equal displacement and record, with real action gap
converging to $B(s)$ as in L298 (5). In particular the positivity
hypothesis in the finite partition assertion of L301 is automatic
on compact subintervals of $(0,D)$ for this choice of $B$.

The component theorem of [L299](chordcomponent.md) now holds
regardless of trace area. At every $0<s<D$ a connected component
of the record set
$$
 M_s=\{(\theta,h):V,R\in\Gamma,\ R-V=s e^{i\theta},
                            \ h=(V+R)\cdot e^{i\theta}/2\}
$$
has positive area, has at least three complementary domains on
the compactified cylinder, or is invariant under
$(\theta,h)\mapsto(\theta+\pi,-h)$. Consequently **outside the
countable set $T\cup\{w\}$ of L299**, nullity of each individual
component suffices for an inscribed rectangle of side $s$.

The lower inclusion in (1) is the main point. The approximating
charts can vary freely in a test near two specified endpoints.
We use the exterior isotopy for convergence and a separate choice
of chart for the test. There is no assumption of a limiting
area-preserving homeomorphism.

## 2. The limit and the upper inclusion

Use the field $\mathbf F_2$ and the conventions of L298 §§1–3.
In particular D denotes [Asano–Ike, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4)
and AI denotes [their rectangle paper](https://arxiv.org/pdf/2412.21057v5).
Let $E_0$ be the round object of L298 §2. In its support formula
L298 (2) the whole diagonal disk occurs. Indeed at $(u,t)=(0,0)$
the sheaf is locally the closed epigraph of $g(|u|)$ with
$g(r)/r\to1$. For $|p|<1$ its support lies locally in
$t+p\cdot u\ge0$. Its nonzero stalk there thus gives nonzero
local cohomology with this support, so $(p,1)$ occurs. Use closure
for $|p|=1$.

Use the compact two-factor Hamiltonians of L301 §2 including the
initial smooth chart. Denote the composed forward kernels by $S_j$
and their inverses by $R_j$, so $E_j=S_j\bullet E_0$.
The same telescoping bound in L301 §2 works for the kernels
themselves by D Theorem 5.11. It works for the inverses as well,
by inversion of the short intervening motion and invariance
under composition with a common invertible action. Take limits
$S,R$ by D Corollary 4.5 using the shifted telescope construction.
As in L298 §3, the two composites are at distance zero from the
identity kernel, hence isomorphic to it by L298 §1(ii). Thus
$E=S\bullet E_0$ is indecomposable and $d(E_j,E)\to0$.

At each smooth stage the closed reduced support is the right
side of (1) for that curve and its disk, in the coordinates $A$,
by smooth transport. These sets lie in a fixed compact set. The
upper limit is contained in the proposed set since the traversals
converge uniformly and any point in the open exterior stays exterior
on a neighborhood for all late curves by winding stability.
The shifted telescope and D Lemma 2.9, as in L298 §4, give the
upper inclusion of (1). They also give a common bound
$|\xi|\le C\tau$ with $\tau\ge0$ on the full microsupports, where
$\xi$ is the spatial covector. In particular every nonzero
covector still has $\tau>0$.

## 3. The object is independent of the smooth chart

Pass temporarily to the physical cotangent planes. Choose
$\widehat A$ as in L298 §3 agreeing with $A$ on an open ball
containing the swept round support for all the original chart
motions in L301 §2, including their initial chart. This is possible
by the fixed compact bounds there. Put
$$
 B_0=K(\widehat A)^{-1}E_0,\qquad
 B_j=K(\widehat A)^{-1}E_j,\qquad
 B_\infty=K(\widehat A)^{-1}E .
$$
Here the symbols $B_j$ without a length argument denote physical
objects, distinct from the scalar functions $B_j(s)$ in L301.
The symbol $K$ denotes the smooth Hamiltonian action. Its inverse is an
isometry. In particular $B_j\to B_\infty$ in distance, and the
closed reduced supports transform by $\widehat A^{-1}$, also for
the limit by the proper graph calculation of L298 §3. On all
the relevant sets this is $A^{-1}$.

For a smooth compact Hamiltonian plane diffeomorphism $\psi$ put
$$
       P_\psi=(C\psi C)\times\psi,\qquad C(z)=\bar z .
$$
Write $U(\psi)$ for its action by the two separate kernels with
the other variable passive, as in L298 §3. This is a group action
up to isomorphism by the one-factor kernel composition and endpoint
independence, D (3.23), (3.27) and §5.2. The two actions commute
by composition of direct images with proper supports.

We record the cutoff justification. For a generating isotopy
$\psi_v$ with Hamiltonian $H_v$, the physical product generator
is $H_v(R)-H_v(V)$. On a compact input with nonzero covectors
only in $\tau>0$, the separate action agrees with the compact
product action obtained by cutting off this generator with cutoff
one near the sweep of the reduced support. Indeed the separate
movie has parameter covector
$$
                \sigma=-\tau\big(H_v(R)-H_v(V)\big)
$$
at the moving output, by D (3.21). One can first use independent
parameters and then restrict to their diagonal, adding the two
covectors. The strict time sign makes this noncharacteristic.
Apply the inverse compact movie with the same parameter. Its
parameter covector cancels the displayed one because the generators
agree on the sweep. This is the composition estimate of L298 §3
with parameter covectors added. At $\tau=0$ the graph is the
identity with zero parameter covector, so there is no new pure
parameter covector. Properness holds on compact parameter intervals
by the same graph bounds. The composite movie is constant by
Kashiwara–Schapira Proposition 5.4.5 as used in D (A.21)–(A.22).
This proves the agreement. The same comparison after the fixed
action $K(\widehat A)$ applies to cutoffs in displacement coordinates
since $\widehat A=A$ near the original sweep. Consequently for the
original plane charts $\phi_j$,
$$
                        B_j\simeq U(\phi_j)B_0 .                \tag{3}
$$

**Stabilizer.** If a smooth compact Hamiltonian map $\chi$
preserves the unit circle, it can be reached by a compact
Hamiltonian isotopy preserving the circle throughout. Here are
details of the surface facts used in this assertion.

First take an orientation-preserving smooth isotopy, with no area
constraint. The restriction of $\chi$ to the circle can be undone
by interpolating its increasing angular lift to the identity and
extending the velocity in a collar. Once the circle is fixed
pointwise, straighten the map to the identity on a smaller collar.
In angle and signed normal coordinates interpolate to the identity
there. At the circle the derivatives are triangular with positive
diagonal, so the interpolations are embeddings on a uniformly small
collar by compactness and injectivity on the circle. Use smooth
isotopy extension. On the inner disk use path connectedness of the
smooth disk diffeomorphism group relative to the boundary (Smale,
[Diffeomorphisms of the 2-sphere](https://doi.org/10.1090/S0002-9947-1959-0112149-8)).
On the annulus out to a circle beyond the support the only relative
mapping classes are powers of a Dehn twist (Farb–Margalit,
*A Primer on Mapping Class Groups*, Proposition 2.4).
One may keep smaller collars fixed in the relative isotopies by
collar straightening. Realize the remaining twist by rotating
the inner disk through an integral number of turns with an angular
cutoff in the annulus. This preserves the circle as a set. These
steps give a compact isotopy $f_v$ from the identity to $\chi$
preserving the disk.

For the area correction let $\omega=dx\wedge dy$. Choose a compact
primitive $\beta_v$ of $f_v^*\omega-\omega$, smoothly in $v$ and
zero at the end parameters. Explicitly for a density $c\,dx\wedge dy$
of integral zero set $F(x,y)=\int_{-\infty}^x c(q,y)\,dq$,
$G(y)=\int_{-\infty}^y F(+\infty,r)\,dr$. Use
$F\,dy-d(\zeta(x)G(y))$ with $\zeta$ transitioning from zero to
one. The integral of $\beta_v$ on the unit circle is zero because
the disk is preserved. Subtract the differential of a collar
extension of its circle primitive, normalized at one point. Now
the Moser fields for $\omega+\lambda(f_v^*\omega-\omega)$ with
contraction $-\beta_v$ are tangent to the circle. Precompose
$f_v$ with their time-one maps in $\lambda$. This gives the
required area-preserving isotopy with unchanged endpoints.
It is Hamiltonian since a compactly supported closed one-form
on the plane has a primitive normalized to zero at infinity.
The same construction without a circle condition makes any
compactly supported orientation-preserving area-preserving plane
diffeomorphism Hamiltonian, starting with the disk isotopy above.

Along the stabilizer isotopy the Hamiltonian is constant on the
unit circle. Thus its product generator vanishes on the round
torus and on the entire diagonal disk, which contain the swept
support of $B_0$. The parameter covector is zero, so the constant
family criterion gives $U(\chi)B_0\simeq B_0$. Taking
$\chi=\phi_j^{-1}\psi$ in (3) proves
$$
          B_j\simeq U(\psi)B_0
           \qquad\text{whenever }\psi(S^1)=\Gamma_j .            \tag{4}
$$
This equality uses the actual smooth chart object and requires
no estimate on the cost of $\psi$.

## 4. Fitting two fixed patches into two prescribed neighborhoods

Let $X,Y$ be distinct points of $\Gamma$ and $U,V$ disjoint open
neighborhoods. There are **fixed** open disks $D_1,D_2$ about
distinct unit circle points such that for all sufficiently late
$j$ one can choose a chart $\psi_j$ in (4) satisfying
$$
                  \psi_j(D_1)\subset U,\qquad
                  \psi_j(D_2)\subset V .                        \tag{5}
$$
Here only uniform convergence as traversals and equality of
enclosed areas are needed.

**A crossing with room on both sides.** Work first near $X$.
By Jordan–Schoenflies take topological coordinates on a neighborhood
in $U$ containing the square $[-3,3]^2$ in those coordinates,
with $X$ at zero and the trace the horizontal axis, traversed
left to right, interior above. Inside this chart take a smooth
closed disk approximating the coordinate square $[-2,2]^2$.
Its boundary has four successive marked sides uniformly within
$1/8$ in these coordinates of the respective sides of the square,
with matching parametrizations. One construction is by the
interior conformal circles of the physical image of the square,
using the Carathéodory boundary correspondence. By a further
arbitrarily small physical translation take this boundary transverse
to every $\Gamma_j$, by Sard applied to the difference maps of
the two boundary clocks and countable intersection of full
measure sets. Keep the stated tolerance. The disk contains
$[-1,1]^2$ by winding stability.

For late $j$ the part of $\Gamma_j$ in the disk lies in $|y|<1/4$
in chart coordinates. All its left-side hits occur in a small
clock interval about the limiting left crossing, and its right-side
hits in a disjoint interval about the right crossing. More precisely
use the clock intervals of the limiting arc with
$-5/2<x<-3/2$ and $3/2<x<5/2$, respectively. These assertions
follow from uniform convergence, compactness and the coordinate
bounds on the sides. The central clock of $X$ is inside the disk
on $\Gamma_j$. In the time order from a fixed clock outside the
chart the left interval precedes the central clock and the right
interval follows it. Thus the component of the traversal in the
disk at the central clock is a left-to-right proper arc. It is
the only spanning arc. Any other left-to-right passage would
contain the same central clock, and a right-to-left passage would
run through the fixed exterior clock.

There are just finitely many proper arcs by transversality.
Each remaining arc cuts off a disk along a subarc of one lateral
side, away from the spanning arc and both the top and bottom.
Hence the two faces adjacent to the spanning arc reach the top
and bottom respectively. This follows also by adding the disjoint
return arcs one by one, each cutting a pocket off a lateral side.
These two faces contain fixed small closed physical balls about
the chart points $(0,3/4)$ and $(0,-3/4)$. Indeed these balls
can be joined to the top and bottom in the disk away from
$|y|\le1/4$, for example along the central vertical up to the
first boundary hit. The two balls lie respectively inside and
outside $\Gamma_j$ by winding stability.

**Prescribing both areas.** Choose two small positive areas,
each less than the area of its corresponding ball. There is a
smooth closed disk inside $U$ whose intersection with $\Gamma_j$
is one properly crossing arc with transverse ends, with the two
pieces of the disk having precisely those areas. To construct it
take a short transverse segment across the spanning arc and
continue its two ends by simple smooth paths in the two adjacent
faces to the balls. Such paths exist by open connectedness, by
first using polygonal arcs and smoothing, and can be terminated
radially in the balls. Start with very small concentric disks in
the balls and take a thin smooth disk neighborhood of their union
with the joining arc. Away from the one transverse crossing all
the compact pieces can be kept off the trace. Near that crossing
use a straightened chart so the strip meets the trace in just one
arc. Both areas can initially be made smaller than prescribed.
In each ball apply a radial diffeomorphism, supported in its
interior, expanding the small disk until it alone has more than
the desired area. Continuity along the expansion and independence
of the two operations give the two exact areas.

Do this in both $U$ and $V$. Take the model disks to be small
round disks centered at two distinct points of the unit circle,
with disjoint closures. Choose them small enough that the two
areas they cut out, inside and outside the unit circle, are
admissible for the respective target balls. These choices are
independent of $j$. Use exactly those areas in the construction.

**Matching the configurations.** There is a compactly supported
orientation-preserving smooth plane diffeomorphism carrying the
model circle and the two disk boundaries to the smooth target
configuration. Indeed the two crossings for each disk are consecutive
along the main circle, and the incoming and outgoing crossings
give matching cyclic orders at the vertices. Match the transverse
crossings in smooth coordinate boxes and extend along the intervening
edges by tubular strips, respecting the two sides of each strip.
One may choose the boxes as the end charts of the strips by
extending their positive transverse fields along each arc.
The remaining bounded faces after taking a small rounded regular
neighborhood are disks, and the outside up to a common large circle
is an annulus. Extend by smooth Schoenflies and the smooth annulus
theorem, keeping the large outer collar fixed. To match prescribed
collars, straighten them first as in §3 and interpolate any
orientation-preserving boundary reparametrization on a smaller
collar by an increasing angular lift.

All corresponding bounded faces have equal area, using also the
common total area $\pi$ inside the main circle. For this map $f$
take a compact primitive $\beta$ of $f^*\omega-\omega$ as in §3.
Its integrals around all cycles of the model graph vanish by
Stokes, since the bounded face boundaries generate the cycles.
It therefore integrates to a continuous function on the graph,
smooth along each of the three circles. Extend this function
smoothly to the plane with compact support. At a crossing in
straightened axes use the sum of the two restrictions minus their
common value at the crossing, then use a partition of unity.
Subtract the differential of this extension from $\beta$. The
resulting Moser field is tangent to every edge, zero at the
crossings, and preserves the configuration. Precomposition as
in §3 gives a compact area-preserving diffeomorphism, hence a
Hamiltonian map. This proves (5).

We will also use the simpler interior version. For $X\in\Omega$
and a neighborhood $U$ one can send a fixed disk compactly inside
the unit disk into $U$ by charts in (4). A small fixed closed
ball in $U\cap\Omega$ stays inside all late curves. Match it to
a model disk of the same area. The same construction uses two
nested circles, with an annulus between them. The Moser primitive
has zero period on each circle separately.

## 5. Recovering the support by local Hamiltonians

Fix $X,Y,U,V$ as in §4. There is a smooth compact Hamiltonian
motion $Q$ supported inside $(C D_1)\times D_2$ moving one point
of the round torus off $L(B_0)$. Choose the point over the two
distinct disk centers and use a short translation transverse to
the torus with a local cutoff, away from the diagonal. Then
$$
                          c=d(B_0,K(Q)B_0)>0 .                   \tag{6}
$$
Indeed a zero distance would imply equality of their positive
microsupports by the ordinary upper limit estimate underlying AI Proposition
2.3 (Guillermou–Viterbo, *The singular support of sheaves is $\gamma$-coisotropic*, Proposition 6.26), applied in both directions to constant sequences. This
contradicts exact smooth transport.

Use $\psi_j$ from (5) in (4). Cut off its product isotopy with
cutoff one near the sweep of both $L(B_0)$ and the compact support
of the probe motion. Denote the resulting compact time-one map by
$P_j$. The comparison in §3 gives $B_j\simeq K(P_j)B_0$.
The conjugate probe $Q_j=P_j Q P_j^{-1}$ has its whole conjugated
motion supported inside $(C U)\times V$. By the compact kernel
group law and isometry,
$$
                         d(B_j,K(Q_j)B_j)=c .
$$
If $L(B_\infty)$ missed $(C U)\times V$, these probe motions
would have generator zero near $L(B_\infty)$, and
$K(Q_j)B_\infty\simeq B_\infty$ by the same zero parameter
covector argument. This applies to the possibly time-unbounded
limit by the properness over the output in L298 §3 and the
strict time sign in §2. We would have
$$
                            c\le2d(B_j,B_\infty)\longrightarrow0 .
$$
Consequently the closed reduced support meets every such product
neighborhood, proving the assertion for distinct endpoints.

For $X\in\Omega$ use the interior version of §4 in both factors
with the same model disk. Move a point of the open diagonal disk
off the diagonal by a local translation away from the torus.
The identical argument puts $(\bar X,X)$ in $L(B_\infty)$.
Closure supplies the boundary diagonal as well. This proves (1).

## 6. Passing to lengths and record components

For $0<s<D$ both spatial restrictions to $|u|<s$ and to
$|u|>s$ are nonzero, using a short chord and a diameter in (1).
The closure in $L$ suffices because these are open conditions.
Thus the restriction to $|u|=s$ cannot vanish by indecomposability
and the open–closed triangle of L298 §5. Its lifetime is positive
by L298 §1(i). Restriction preserves the Cauchy comparisons, so
the smooth lifetimes converge to it. This proves (2), and L298 §6
on the individual smooth charts gives the claimed real action
gaps. For the collapse estimate L298 (6) use primitives in the
uniformly converging clocks of the corrected levels. A positive
reparametrization leaves the forward chord action unchanged.

Finally the smooth restrictions are compact in space and time,
have the strict positive sign, and their reduced supports approach
the scaled record set in the upper-limit sense by uniform
convergence of the traversals. Together with the Cauchy comparisons
and (2), these are exactly the three inputs of L299 §2.
Its splitting and return argument therefore proves the three
component alternatives in §1. The exceptional-length deduction
of L299 §1 is topological and applies unchanged. Undoing the area
normalization rescales the side lengths and record heights by
the same factor and the lifetimes by its square.

Even with full support, the two chords given by the smooth action
gap can converge to one chord. The positive-area component case
and the named exceptional lengths remain open in this argument.
