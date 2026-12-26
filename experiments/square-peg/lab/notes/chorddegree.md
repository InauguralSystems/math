# When a prescribed side requires two rectangles

Status: Proof draft

## 1. Statement

Fix a Jordan traversal $\gamma$ of period one. Count rectangles with a marked pair of opposite edges of length
$s$, requiring opposite clock signs
for the corresponding parallel chords as in
[L282](chordcylinder.md). For every sufficiently small $s>0$ at
least one exists. We prove the following restriction on uniqueness.

**If there is only one such rectangle, then either it has a vertex
where the curve is not locally regular $C^1$, or at least one of the
two prescribed chords is perpendicular to the tangents at both ends.**
For a square, the two choices of marked edges count separately
if both give opposite clock signs. Reversing the common direction
never changes the count.

Consequently on a regular $C^1$ Jordan curve **every sufficiently
small $s>0$ occurs in two geometrically distinct rectangles** with
opposite signs. Their other sides are bounded below uniformly as
$s\to0$. No global regularity or square exclusion is needed for the
local obstruction in the nonsquare case.

The argument uses the stability under perturbation in L282 along
with an integer degree that is always zero. The degree alone would
allow all solutions to disappear.

## 2. A stable existence test

Fix a small $s$ and write $a,b,c,d$ for clocks on the unit circle
$\mathbb R/\mathbb Z$, using $A,B,C,D$ for their points. Consider the
open domain of clock quadruples with
$$
                   0<b-a<1/2,\qquad -1/2<d-c<0
$$
where the displayed representatives are taken modulo one.
Put $u=B-A$, $v=D-C$, $m=(A+B-C-D)/2$. Use the open restriction
$u\cdot v>0$ and the four equations given by the components of
$$
 T=\big(|u|-s,\ |v|-s,\ \det(u,v),\ m\cdot(u+v)\big).            \tag{1}
$$
At a zero the two vectors agree and the midpoints are separated
perpendicularly. The opposite clock signs prevent identical chords.
Thus zeros are precisely the desired rectangles with a choice of
prescribed edges and one of two directions. The sign convention fixes
which chord comes first.

The existence in L282 applies to every sufficiently close Jordan
traversal with a **common** smallness threshold for $s$. Indeed
all have a common radius bound and their half-lap distances have
a common positive lower bound. Their open areas are bounded below
by the area of one fixed interior disk by winding stability, and
bounded above by the common radius bound. These are all the bounds
used in L282 §§2–4, with room for the smooth approximations there.

In particular, suppose a single marked rectangle works at this $s$.
For every small independent translation of its four local arcs there
must still be a solution using these arcs, with the given assignment
of roles. Indeed implement the translations by smooth cutoffs in
pairwise disjoint disks, taking them constant on smaller disks at
the vertices. Small displacements give an ambient diffeomorphism
by the Lipschitz bound on its difference from the identity. Any
sequence of solutions as the displacements tend to zero has a limit
along a subsequence, still with the required signs by the half-lap
bound and $s>0$. By uniqueness all solutions must therefore be in
the constant parts with one of the two assignments, and we can
reverse both vectors and exchange the chords to select either one.

## 3. Why the local index is zero

The degree of (1) on the open domain is zero. No boundary zero is
possible by the half-lap bound, $s>0$ and the fact that parallel
nonzero vectors cannot have zero dot product. Increase the last
coordinate by a constant until it is everywhere positive. The same
boundary exclusions hold, proving degree zero by homotopy. Use the
product orientation on the clock domain.

Under the transformation $(a,b,c,d)\mapsto(d,c,b,a)$ the two lengths
exchange, the determinant flips and the last entry is preserved.
Both the domain permutation and this target transformation preserve
orientation. The two zeros for a unique marked rectangle therefore
have equal local degrees, necessarily zero since their sum vanishes.
This holds even without differentiability.

## 4. Immersed records

Suppose all four vertices are locally regular $C^1$ and neither
chord is perpendicular to both of its endpoint tangents. Use regular
coordinates on small arcs. Each length constraint has nonzero
differential, so the chords of length $s$ near each given chord
form a regular $C^1$ arc in its two endpoint clocks. Its map to
the record cylinder is an immersion. Indeed if the angular derivative
vanished, the two endpoints would have identical velocities because
the vector has fixed length. If the record height derivative vanished
too, this common velocity would be perpendicular to the chord. It is
nonzero by regularity of the chord arc, contrary to the hypothesis.

In local coordinates the two record images are now embedded arcs
with one isolated common point. The intersection index of the two
arcs has absolute value equal to the absolute local degree in §3.
To check this, change variables for each pair of endpoints to its
length minus $s$ and an arc coordinate. The first two equations are
now coordinate projections. In computing the local degree we can
set these coordinates to zero in the other two equations, by a
homotopy leaving the simultaneous zeros unchanged. On these slices,
$\det(u,v)=s^2\sin(\theta_2-\theta_1)$ is a nonvanishing factor
times the difference of angles near equality. Modulo a continuous
multiple of that difference, the last equation is $2s(h_1-h_2)$,
by expanding the two dot products of the midpoints with the unit
directions. Triangular row changes now give the degree of the
difference of the two record parametrizations, up to sign. Changing
to regular arc clocks can reverse orientations but preserves absolute
degree.

Hence the two arcs cannot cross transversely. At tangency, take
local orthonormal coordinates $(w,z)$ in an angular chart of the
cylinder, with $w$ along the common tangent. Both arcs are graphs
$z=f_i(w)$ near the origin. If their difference changed sign through
zero, eliminating the difference of $w$ coordinates would give
absolute degree one. Thus one lies strictly above the other on
both sides.

A small rigid motion applied to the two endpoint patches of the
upper chord separates the graphs. In fact rotation about the origin
changes $(\theta,h)$ by $(\alpha,0)$, and a translation by $b$
afterwards adds $(0,b\cdot e^{i(\theta+\alpha)})$. Choose a
one-parameter motion whose initial velocity in record coordinates
at the contact is the positive unit $z$ vector. The derivative of
the moved graph at **fixed** $w$ is then positive there, since the
original graph has zero slope. By the $C^1$ implicit function theorem
it stays positive on a smaller interval for all sufficiently small
times. Thus for small positive time the graphs have no common point
near the contact.

Implement this rigid motion with smooth cutoffs on the two vertex
neighborhoods, leaving the other two unchanged. The same stability
argument as in §2 applies since the perturbation is small in $C^1$
as an ambient map. All solutions would have to be arbitrarily near
the original pair of records after choosing the direction, which is
impossible. This proves the local assertion.

## 5. The globally regular case

For a regular $C^1$ curve, as $s\to0$ the endpoints of each such
chord get close in clock by injectivity and compactness. Its direction
converges uniformly to the oriented tangent at the starting point for
positive clock sign, and to its negative for negative sign. This follows
by integrating the uniformly continuous velocity in a regular clock
and using the positive minimum of its norm. The signs at short length
are unchanged by an orientation-preserving reparametrization.

In particular no short chord is perpendicular to its starting tangent.
Moreover the starts of two equally directed short chords with opposite
signs stay a fixed positive distance apart. Otherwise their tangent
limits would be both equal and opposite. Thus for small $s$ the
companion is bounded below independently of $s$, and a square is
impossible among these particular rectangles. The local assertion
gives at least two, now geometrically distinct. This lower bound
uses global regularity and does not apply to an arbitrary Jordan
traversal.
