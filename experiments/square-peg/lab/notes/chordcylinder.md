# Every sufficiently short length is a side, with opposite clock directions

Status: Proof draft

## 1. Statement and cylinder

Let $\gamma:\mathbb R/\mathbb Z\to\Gamma$ be a positive Jordan traversal.
For every sufficiently small $s>0$ there are two oriented chords of
length $s$, parallel and pointing the same way, with a common
perpendicular bisector. Their two oriented clock differences (end
minus start) belong respectively to $(0,1/2)$ and $(-1/2,0)$ using
the shortest lifts. In particular they are distinct, and their four
endpoints form a genuine rectangle with side $s$. Their cyclic order on the traversal is left open.

Use $e=e^{i\theta}$ and record an ordered chord $z\to z+s e$ by
the point
$$
             (\theta,h),\qquad h=z\cdot e+s/2,
$$
on the cylinder $S^1\times\mathbb R$. Reversing the chord acts by
$\iota(\theta,h)=(\theta+\pi,-h)$. Equality of two records means
that the chords differ by a perpendicular translation. As the common
oriented vector is nonzero, for two distinct chords this gives four
distinct rectangle vertices.

We prove the following test for all sufficiently small $s$ on smooth
curves enclosing area $\pi$ and contained inside $|z|<R-2$, $R>3$.
Every smooth embedded essential circle $C$ in $|h|<R$ with
$\int_C h\,d\theta=0$ meets their chord records. The smallness
threshold depends only on $R$, allowing passage to arbitrary Jordan
curves, including positive-area traces, in §4.

## 2. Applying a test by one auxiliary angle

Take $s<1$, $sR<1/10$. Use $F$ quantizing the product of the smooth
curve with itself as in [L237 §3](angleinterval.md), the image of the unit circle
product object under the two smooth chart actions. We use the sheaf
conventions of [L228](annular.md), with AI denoting Asano and Ike,
[arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5). It suffices to
take smooth Hamiltonian images of the unit circle. This is the
ordinary product of two copies and needs no mixed-sign quantization.

Suppose first $C$ is analytic regular. Use its auxiliary exact
Lagrangian
$$
          L_C=\{(\theta,p):(\theta,h)\in C,\ p=-s h\}
                             \subset T^*S^1 .
$$
It lies near the zero section with $\int p\,d\theta=0$, so
[L228 §2](annular.md) applies. It corresponds via
$(\theta,p)\mapsto\sqrt{1+2p}\,e^{-i\theta}$ to an analytic
essential circle of area $\pi$. Let $G$ be its ordinary simple
quantization. On the enlarged spatial base $S^1\times\mathbb R^2$
form the twisted object
$$
                E=(\ell_! G)\boxtimes^\star F.
$$
Write $q$ for projection forgetting the angle. By [L228 §§2, 4](annular.md),
$\mathrm{MS}(E)\subset L_C\times\Gamma^2$ and $q_! E$ has a
translated and shifted $F$ as a direct summand. Correct that one
translation and shift on $E$, which does not affect its reduced
microsupport. No bound on either correction is needed.

In the conventions of L228 write $z=x+i\xi$ in the first physical
factor and use the autonomous Hamiltonian
$$
          H=s(\xi\cos\theta-x\sin\theta).
$$
Use a compact cutoff equal to one on a neighborhood of all trajectories
in question. Indeed the first factor translates by $s e$, the second
factor is unchanged, $\theta$ is constant, and the momentum $p$
changes at rate $s(z+u s e)\cdot e$ in flow time $u\in[0,1]$, with
$z$ the initial point. Thus
$$
      z'=z+s e,\qquad p'=p+s(z\cdot e+s/2).
$$
The formula follows from $\dot x=H_\xi$, $\dot\xi=-H_x$,
$\dot p=-H_\theta$. In particular $|p|$ along the sweep is bounded
by $2sR$. Use a cutoff between zero and one within $|z|<2R$
and a larger compact range of the other variables. Then the
oscillation is at most $4sR$.

Act by the GKS kernel $K$ and put $D=q_! K E$. By the same proper
image and Hamiltonian estimates as L228 §4,
$$
 \begin{split}
 d(q_!E,D)&\le4sR,\\
 \mathrm{MS}(D)&\subset
 \{(z+s e,z_2):z,z_2\in\Gamma,\ (\theta,z\cdot e+s/2)\in C\}.
 \end{split}
$$
Indeed projection requires $p'=0$. This is exactly the reason to
use the momentum $-s h$, with the midpoint correction $s/2$ in the
test. The bound is independent of the geometry of the auxiliary loop.

If $C$ misses all chord records on $\Gamma$, these reduced
microsupports are disjoint from that of $F$. In particular
$\operatorname{Hom}(F,T_b D)=0$ for all $b$, by the disjoint
reduced support argument of [L223 §2](localenergy.md) or [L234 §2](selector.md) (the projected line
object of the pair has no positive microsupport).

The required persistent self-map is
$$
       \tau_{0,c}(F):F\longrightarrow T_c F,\qquad 0\le c<\pi.
$$
It is nonzero by L234 §3 (8). The assertion is invariant under the smooth chart
equivalence and overall translation. On the unit circle product
the reduced lifts over the same spatial point differ only by
integer multiples of $\pi$. Equivalently, [L274 §2](oneside.md) identifies
$H^1\operatorname{Hom}(F,T_{-t}\mathcal R_\pi F)$ throughout
$0<t\le\pi$ with $H^0\operatorname{End}(F)=\mathbb F_2$, with
all lowering maps there isomorphisms. Using
$\mathcal R_\pi F\simeq F[1]$ and $T_\pi=[2]$, lowering
$\pi$ to $\pi-c$ carries the identity to the indicated map.

A comparison with sum of shifts $c<\pi$ gives a round trip
$q_!E\to T_bD\to T_cq_!E$ equal to the structure map on $q_!E$.
Only one starting-object round trip of a weak interleaving is
needed. Precompose with inclusion of $F$, and postcompose with
translated projection onto it. By naturality the composite is the
preceding nonzero self-map. This contradicts the vanishing of
$\operatorname{Hom}(F,T_bD)$. Thus $C$ meets the records.

A smooth essential circle can be approximated in $C^1$ by analytic
regular embedded essential circles. Use Fourier approximation for
the periodic height and for the angular lift minus its linear part.
Correct the integral to zero by subtracting the mean
$\int h\,d\theta/(2\pi)$ from the height, using positive angular
degree. This tends to zero and preserves embeddedness. Compactness
gives the test for smooth $C$.

## 3. Opposite clocks

Take $s$ less also than
$\min_t|\gamma(t+1/2)-\gamma(t)|>0$. The two compact sets
of records $M_+,M_-$ corresponding to the two open clock signs
are exchanged by $\iota$. Suppose they are disjoint. There exists
a smooth anti-invariant function on the closed band $|h|\le R$
strictly positive on $M_+$ and the top circle, strictly negative
on $M_-$ and the bottom circle. Separate the disjoint compact sets
smoothly then subtract the pullback by $\iota$. One may take zero
a regular value by adding small multiples of $\cos\theta$ and
$\sin\theta$. Indeed the evaluation family is a submersion in
the two parameters, so Sard on the zero set gives regularity for
almost all such choices, with the strict signs retained.

The zero set consists of finitely many disjoint embedded circles
inside the open band. An odd number of these circles are essential,
as is seen by a transverse arc between the two boundary circles.
Hence at least one essential circle is carried to itself by the
involution. It is preserved in orientation, since projection to
the angle has degree one and $\theta\mapsto\theta+\pi$ has degree
one. Thus its signed integral of $h\,d\theta$ equals its negative,
so is zero. This contradicts §2 and proves the assertion.

## 4. Arbitrary curves

Take smooth positive Jordan approximations converging as traversals.
For instance use the analytic boundaries of inner conformal disks
approaching the Jordan boundary by the Riemann mapping theorem and
Carathéodory extension, reparametrizing to the given timing. The
enclosed areas stay bounded above and below away from zero by
exhaustion. The dilations normalizing each area to $\pi$ have
positive uniformly bounded factors and inverses, and all normalized
curves remain in one fixed ball. They are smooth Hamiltonian images
of the unit circle, by the smooth equal-area Jordan domain result
used in AI, or by relative Moser as in [L213 §2](completiongate.md). More explicitly,
take a compactly supported smooth oriented ambient isotopy from
the circle to the target, dilating the intermediate curves to have
area $\pi$. The normal velocities then contract with the area form
to exact one-forms on the respective curves, since their integrals
equal the area derivatives. Extend their primitives smoothly in
a moving tubular collar with compact cutoff to generate the
required Hamiltonian isotopy of images.

Apply §§2–3 at the dilated length with the original $s>0$
sufficiently small independently of all late approximations.
In fact their unscaled half-lap minima have a common positive
lower bound by convergence as traversals. Undo the rescalings.
Taking limits at fixed $s$ preserves the two clock signs because
a limit gap of zero is impossible at positive length, and a gap
of half a lap is excluded by the strict bound. Thus the two chords
remain distinct. The same argument with a fixed test circle
(dilating heights as well) proves the essential test on the
original curve in each prescribed bounded band for sufficiently
small lengths.

## 5. A stronger topological consequence

Let $M$ be the compact set of all records in the cylinder. It
has a connected component invariant under $\iota$. Indeed if no
component were invariant, each point $v\in M$ and its image under
$\iota$ would be in distinct components. By equality of components
and quasi-components in compact Hausdorff spaces there is a clopen
subset containing $v$ but missing $\iota v$. Subtract its
$\iota$-image to obtain a clopen neighborhood disjoint from its
image. A finite subcover of these neighborhoods and all their
images generates a finite clopen partition into atoms, permuted
by $\iota$ with no fixed atom. Taking one atom from each pair
splits $M$ into two disjoint compact sets exchanged by $\iota$.
Section 3 forbids this splitting. Such an invariant connected
component projects onto the whole angular circle, since no proper
compact subarc is preserved by a half turn. It meets
$M_+\cap M_-$ because the two closed subsets cover it and are
exchanged. The same argument remains valid for any continuous
two-valued labeling of oriented chords reversing under exchange
of endpoints.

The invariant component $P_s$ is **unique**. To see this, every
invariant continuum separates the ends of the cylinder. Otherwise
join the ends by a simple arc avoiding it. Cutting along this arc
allows a real angular lift on the continuum. The difference of the
lift after $\iota$ and the initial lift is a continuous odd multiple
of $\pi$, hence constant. Iterating twice gives a contradiction.
If two such continua were disjoint, a sufficiently small invariant
neighborhood of one would miss the other. The complementary upper
and lower end components of the first are exchanged. To see explicitly
why the second cannot lie in a bounded complementary component,
any such component admits an angular lift. Indeed an essential loop
there would separate the ends, with the first continuum on just one
side. A simple essential polygon in that component would therefore
belong to an end component, a contradiction. Here any nonzero winding
loop can be approximated in the component by a polygon and split into
simple loops, one of nonzero winding. Thus a second invariant continuum
would lie in one of the two exchanged end components, impossible.

In particular on any compact interval of sufficiently small positive
lengths the graph
$$
                  \{(s,\theta,h):(\theta,h)\in P_s\}
$$
is compact and connected. For closedness take a Hausdorff subsequential
limit of the components when $s_j\to s$. It is an invariant continuum
of records at $s$ by compactness of the pair of clocks. Its containing
component is invariant and hence is $P_s$. The graph is then connected
by connectedness of its fibers and of the interval. This graph concerns
single chord records. Only some of its points need admit the second
chord.

## 6. Changing the displacement loop

Let $c:S^1\to\mathbb R^2\setminus\{0\}$ be smooth and regular, with
$c(\theta+\pi)=-c(\theta)$. For every sufficiently small $s>0$
there are two distinct chords with the same displacement $s c(\theta)$,
opposite clock signs and difference of midpoints **parallel to**
$c'(\theta)$. In particular if $c$ is the boundary of a smooth
centrally symmetric strictly convex unit ball, centered at the origin,
this gives a parallelogram with one side of norm $s$ and the other
parallel to the supporting line at its normalized direction.

Replace $e$ in the translation of §2 by $c(\theta)$. The Hamiltonian is
$s(\xi c_1-xc_2)$, so the momentum change is $s h$ with
$$
             h=\det(z+s c(\theta)/2,c'(\theta)).
$$
Use this $h$ for the record, retaining $\theta$ even when $c$ is
not one-to-one. Reversal using $\theta+\pi$ still negates $h$.
Choose the height band larger than the new bound on $|h|$, and $s$
small enough to make every test loop in that band lift to $|p|<1/10$
and the oscillation at most $4sR\max |c|<\pi$. The same compact
cutoffs work after increasing the momentum range and requiring
$s\max|c|<1$. Sections 2–4 give the coincident records, since all
the chord lengths are bounded away from zero at fixed $s$ and less
than the half-lap minimum for small $s$. Equality of the determinants
is exactly the claimed parallelism. For the unit ball the tangent
is never radial, so the four vertices are distinct and noncollinear.

For the circular loop this argument prescribes one Euclidean side
exactly. It gives no comparison between that length and the distance
between the two midpoints.

## 7. Checking a polygon example

The [rational checker](../chordcylinder.py) takes a proposed pair of
ordered edge pairs and an interval in the unit direction chart
$e=(1-t^2,2t)/(1+t^2)$. On nonparallel edges the two endpoint
parameters of one chord are quadratic polynomials divided by
$1+t^2$. Check the edge and half-lap inequalities on the **whole**
interval by extrema of quadratics. Opposite signs and a strict sign
change of the difference of record heights then certify a rectangle
by the intermediate value theorem. The clock takes equal time per edge.

For example, from the lab directory run

```sh
echo '{"polygon":[[0,0],[1,0],[1,1],[0,1]],"s":"1/2","pairs":[[0,1],[3,2]],"t":["1/3","1/2"]}' | python3 -B chordcylinder.py -
```

The two height differences are $3/50$ and $-3/50$. The refinement
brackets $t=\sqrt2-1$ and bounds the square of the companion length
$\sqrt2-1/2$. Failure of this certificate only concerns the given
edges and bracket. It cannot exclude a tangency or a rectangle elsewhere.
