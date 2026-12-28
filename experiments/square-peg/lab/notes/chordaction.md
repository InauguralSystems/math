# Every side below the diameter on a rectifiable Jordan curve

Status: Proof draft

**This original argument hasn't been checked in Lean.** [L292](../../../../lemmas/analysis/L292-chordaction.md) is Formalized by the [Lean proof](../../../../lean/L292.lean), which covers every prescribed length in the open interval. That proof keeps the outline below but proves the key steps a different way, using grid squares, continuous logarithms and a count of chords. The [paper](../../../../conjectures/square-peg/Prescribed_Side.md) follows the Lean proof. This note keeps its original section numbers.

## 1. The interval and the record

**Claim.** On any rectifiable Jordan curve of diameter $D$, every
$0<s<D$ occurs as one side of a nondegenerate inscribed rectangle.
The other side is unrestricted. The endpoint $D$ is impossible,
since the diagonal is longer. This includes critical distances and
the invariant length of [L287](chordmedian.md) when it is below $D$.

Use a rescaled arclength traversal $\gamma$ of period one.
On the cylinder of distinct ordered clocks $(a,b)$ write
$$
 V=\gamma(a),\quad R=\gamma(b),\quad u=R-V=\rho e,\quad
 e=(\cos\theta,\sin\theta),\quad m=(V+R)/2,\quad
 h=m\cdot e,\quad z=m\cdot ie .
$$
Let $X_s=\{\rho=s\}$ and $F=(\theta,h)$ be the record of
[L282](chordcylinder.md). Reversal $\iota$ acts on records by
$J(\theta,h)=(\theta+\pi,-h)$. Distinct points of $X_s$ with a
common record give two chords differing by a nonzero perpendicular
translation, hence the rectangle.

Assume for contradiction that $F$ is injective on $X_s$. Compactify
each cylinder by adding its two ends as distinct poles, giving a
sphere. Call a complementary domain of a compact subset **polar** if
it contains a pole. We will show two things.

* No compact $K\subset X_s$ can have exactly one nonpolar complementary
  domain, by a signed area calculation on that domain.
* A minimal compact subset of $X_s$ separating a diameter chord from
  both poles has exactly one such domain, unless the first assertion
  is already violated on a union of at most two Jordan curves.

The second point is needed because the level can be very far from
a regular one-dimensional manifold.

## 2. A restriction on the complementary domains

Suppose $K\subset X_s$ is compact with just one nonpolar domain
$U$. Its closure is compact in the clock cylinder. The functions
above are Lipschitz nearby, using local angular coordinates.

With $\det$ the oriented plane determinant, form the one-forms
$$
 \begin{aligned}
 \lambda&=\det(m,\mathrm du)
       =\rho h\,\mathrm d\theta-z\,\mathrm d\rho\\
       &=\tfrac12\big(\det(R,\mathrm dR)-\det(V,\mathrm dV)
                             +\mathrm d\det(V,R)\big),\\
 \beta&=(\rho-s)(h\,\mathrm d\theta+\mathrm dz)
       =\lambda+\mathrm d((\rho-s)z)-s h\,\mathrm d\theta .
 \end{aligned}                                                    \tag{1}
$$
This is the determinant calculation behind [L174 §1](sidefan.md).
Since $V,R$ each depend on just one clock, $\mathrm d\lambda=0$.
Consequently
$$
                \mathrm d\beta=-s\,\mathrm dh\wedge\mathrm d\theta .
$$
These are weak exterior derivatives. For Lipschitz data the product
identities follow by local mollification, with the first derivatives
converging in $L^2$ and their products in $L^1$.

Now $\rho=s$ on $\partial U$, so $|\beta|$ is bounded almost
everywhere in $U$ by a constant times distance to $\partial U$.
Integrate the last identity against a cutoff vanishing within
$\epsilon$ of the boundary and equal to one at distance at least
$2\epsilon$ inside $U$, with gradient bounded by $2/\epsilon$.
Lipschitz cutoffs suffice by smoothing. After integration by parts
the bound is a constant times the area of the inner collar, tending
to zero. Thus
$$
                    \int_U F^*(\mathrm dh\wedge\mathrm d\theta)=0. \tag{2}
$$
This argument uses no rectifiability of the boundary of $U$.

The set $X_s$ has planar measure zero in the clock coordinates. Its
sections over distinct first clocks intersect in at most two second
clocks, by intersecting two circles of radius $s$. Thus at most
countably many sections have positive measure. Apply Fubini.
In particular the Lipschitz image $F(K)$ is null.

The signed area formula for a Lipschitz map gives the left side
of (2) as the integral of its degree off $F(K)$, with
target orientation $\mathrm dh\wedge\mathrm d\theta$. Indeed almost
every target has finitely many preimages in $U$, all differentiable
with invertible derivative by the area formula and the null-set
property. Their local signs give the degree by excision.

**Why this degree cannot vanish everywhere.** Identify each cylinder
with the punctured plane by exponentiating the height and using
the angle as argument. The poles are zero and infinity. Recall the
following form of Alexander duality for a compact planar set $T$.
Its $\check H^1(T;\mathbb Z)$ has one generator for each bounded
complementary domain, the class of the direction from a point of
that domain. This follows from duality with reduced $H_0$ of the
spherical complement and naturality for inclusion in the sphere
minus that point and infinity. In particular the angular class is
nonzero exactly when the poles are separated. Modulo this class
the remaining generators are indexed by the nonpolar domains.

The homeomorphism $F:K\to F(K)$ induces an isomorphism on these
groups. It pulls the target angular class back to an odd multiple
of the source angular class. Indeed on the full cylinder the chord
direction has odd degree on the generator of half-lap chords, since
a half turn of the first clock negates the chord. Consequently the
poles are separated on one side exactly when they are separated on
the other. Both complements have the same finite number of domains.
Thus there is exactly one nonpolar domain $U'$ in the target as
well. The class of direction from any point $y\in U'$ pulls back
to a class outside the span of the source angle, even over the rationals.

If $\deg(F,U,y)=0$, that pulled-back direction would extend up to
homotopy to the whole source cylinder, a contradiction. Here are
details in plane coordinates. Keep the vector $F-y$ on a compact
band containing $K\cup\overline U$ in its interior and extend it
as a planar vector to the whole sphere, for instance cutting off
outside the band. Approximate uniformly by a smooth vector with
zero a regular value, nonvanishing on $K$, retaining the degree in
$U$ and the direction class on $K$. There are finitely many zeros.
Enclose the zeros in $U$, if any, in a closed disk inside $U$ by
taking a thin neighborhood of an embedded finite tree joining them.
On its boundary the direction has winding zero and so extends over
the disk. In each polar domain similarly enclose all its zeros and
one pole in a disk inside the domain. The direction extends over
that disk punctured at the chosen pole regardless of winding.
These replacements give the claimed extension to the cylinder.
Every such class on $K$ is a multiple of the restricted angle.

Hence the degree is nonzero on $U'$. On the polar domains it is
zero, since the image of $\overline U$ is compact in the cylinder.
The integral of the degree is therefore nonzero, contradicting (2).
This proves the first assertion of §1.

## 3. How many partners can accumulate?

In this section use the two **endpoint** clocks $a,b$ as local
coordinates. For almost every $a$, the set of partners
$$
                       E_a=\{b:|\gamma(b)-\gamma(a)|=s\}
$$
has **at most two accumulation points**. The same holds with the
clocks interchanged.

Indeed fix a differentiability clock $a$ with nonzero velocity.
We claim that, outside a null set of first clocks, any accumulation
point $b$ of $E_a$ satisfies
$$
                       (\gamma(b)-\gamma(a))\cdot\gamma'(a)=0.     \tag{3}
$$
This leaves just two possible points on the radius-$s$ circle.
The differentiability and speed assumptions hold almost everywhere
in arclength.

For integers $k,l\ge1$ keep the incidences $(a,b)\in X_s$ satisfying
$$
        |\rho(a',b)-s|\ge |a'-a|/k
                         \qquad (|a'-a|<1/l)
$$
in local clocks. Split further into countably many chart rectangles
of first width less than $1/l$, with the estimates taken inside
fixed larger charts. On each piece $a$ is a Lipschitz function of
$b$. In fact for a second incidence $(a',b')$ use
$\rho(a',b')=s$ and the Lipschitz bound in the second clock.
Extend that function to the second interval. By the one-dimensional
area formula almost every first clock has only finitely many
preimages on this piece. Remove the exceptional null sets for all
pieces.

If (3) fails at an accumulation point, the first derivative of
$\rho$ there is nonzero. The first-order expansion in the first
clock at that same $a$ is uniform for all nearby second clocks,
since the displacement stays away from zero and the norm is smooth
there. Hence infinitely many of the partners belong to **one**
of the pieces just used. This contradiction proves the claim.

## 4. A minimal separator and any extra complementary domain

Take a diameter chord $c$ in the clock cylinder. The distance
function extends by zero at the poles, and $\rho(c)=D>s$. Hence
$X_s$ separates $c$ from both poles. Take a minimal compact subset
$K\subset X_s$ doing so. A decreasing chain of compact separators
has separating intersection, since a compact path missing the
intersection misses one member. This gives minimality by Zorn's
lemma.

Let $U$ be the component of the spherical complement containing
$c$ and $A,B$ the ones containing the poles, possibly $A=B$.
Both $\partial U$ and $\partial A\cup\partial B$ separate $c$
from both poles. Thus
$$
                       K=\partial U=\partial A\cup\partial B .
$$
If there are no further domains this contradicts §2.

Take any further domain $O$ and put $P=\partial O$. Every point
of $P$ belongs to the boundaries of at least three distinct domains,
namely $O,U$ and at least one of $A,B$. Also $P$ is a continuum.
Indeed $S^2\setminus O$ is connected, being the union of $\overline U$
and the remaining complementary domains other than $O$, each with
boundary in $K$. The intersection of this continuum with $\overline O$
is connected by unicoherence of the sphere, or by the reduced
degree-zero part of the Čech Mayer–Vietoris sequence and $H^1(S^2)=0$.

Only countably many first clocks can have a point of $P$ isolated
in the corresponding section of $K$. Indeed at such a point $(a,b)$
take a small rational open interval $I_2$ around $b$ whose closure
on this vertical line meets $K$ at just $b$. The two punctured
halves belong to at most two complementary domains. Choose one of
the at least three distinct domains $G$ among $U,A,B,O$ whose
boundary contains $(a,b)$ and which misses that closed segment.
The top and bottom ends are off $\overline G$,
so take a rational interval $I_1$ around $a$ with
$I_1\times\partial I_2$ missing $\overline G$. Use boxes small enough
that $G$ also has points outside the box.

The projection of $G\cap(I_1\times I_2)$ onto $I_1$ is a union
of at most two intervals. Indeed each of its points can be joined
in $G$ to a point outside the box. Until the first exit the path
stays in the box, and it can exit only across a vertical wall.
Thus every projected value belongs to an interval reaching the
left or right end. The missing value $a$ lies in the closure of
this projection, hence is an interval endpoint. There are only
countably many boxes and at most four choices of $G$. All these arguments
use local endpoint coordinates away from the diagonal.

It follows from §3 that almost every vertical line meets $P$ in
at most two points. The same holds horizontally. In particular
$P$ cannot contain infinitely many disjoint subcontinua of diameter
bounded below. Otherwise on a subsequence one clock projection of
each contains the same open interval, by compactness and connectedness.
This contradicts the finite sections.

Consequently $P$ is locally connected. Indeed in a compact connected
metric space failing local connectedness, a component of an open set
fails to be a neighborhood of one of its points. There are points
converging to that point in infinitely many other components, since
components are relatively closed. Intersect with a smaller closed
ball inside the open set. The components in this ball through the
converging points reach the sphere by boundary bumping, giving
disjoint subcontinua of diameter bounded below. The boundary bumping
step follows by separating any component missing the sphere from
the sphere by a clopen subset in the compact ball intersection.
This would disconnect the whole continuum.

A locally connected separating continuum in the sphere contains
a Jordan curve separating any two given points it separates.
Put a fixed point of $O$ at the origin
and the chosen pole at infinity. Arbitrarily small neighborhoods of $P$
contain a polygonal loop winding nontrivially about zero. One can
take a fine square mesh, block the closed squares touching $P$ and
follow the oriented boundary of the unblocked region reachable from
zero. Its boundary cycles have total winding one. By compact local
path connectedness replace short successive steps by small paths
in $P$ between nearby points, keeping the winding. Here we use the
standard Peano continuum theorem that locally connected metric
continua are locally path connected. Lift this loop to the universal
cover of the punctured plane. Its distinct endpoints differ by a deck
transformation. Extract a simple arc in the path image joining them.
On that arc take two parameters projecting to the same point with
least positive separation. The minimum exists by uniform continuity
and separation of distinct deck translates in lifted angular
coordinates. The projected subarc is a Jordan curve winding
nontrivially, as required.

Apply this argument to each pole to obtain Jordan curves $L_1,L_2$
in $P$ separating the fixed point of $O$ from the respective poles.
An inessential Jordan curve in $X_s$ is already impossible by §2,
since it cuts off exactly one nonpolar disk. Thus each $L_i$
separates the poles, so the two curves are distinct. If they have
at least two common points, take a component of $L_1\setminus L_2$.
It is an open arc with distinct ends on $L_2$. It cuts one of the
two disks of $L_2$ into two disks. That original disk contains only
one pole. The part without this pole has boundary an inessential
Jordan curve in $X_s$, again impossible.

Finally, if the two loops are disjoint or meet at just one point,
their union has three complementary domains, by Alexander duality
for two circles or their one-point union. Two domains are polar
since even $L_1$ separates the poles. Thus $L_1\cup L_2$ violates
§2. This rules out the extra domain and completes the proof.

## 5. Scope

This gives all lengths strictly between zero and the diameter on
rectifiable curves, without using the Hamiltonian displacement
bound of [L286](chordrange.md). It does not prescribe a traversal
order or compare the two sides. The rectangle for a given length
can be very thin. In particular this argument supplies no
intermediate value theorem for the *other* side as $s$ varies.

For an arbitrary Jordan curve two uses of arclength remain. They
are the signed area calculation on a whole complementary domain
and the finite bound on the accumulation points of sections.
Passing from inscribed rectangles on polygonal approximations at a
fixed length can lose the other side in the limit.
