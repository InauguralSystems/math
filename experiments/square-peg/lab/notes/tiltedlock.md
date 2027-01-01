# A335 · Tilting the exits while keeping the deep circles equal

Status: Proof draft

## 1. A test of exact alignment

In [A334](roundlock.md) we can keep the nominal radii equal
and give the limiting square the null motion
$$
                       P_j=1+i^j c,\quad j=0,1,2,3
$$
for some **fixed** small real $c>0$. Label the corners $X,Y,Z,W$
in counterclockwise order. The positive exits have directions
$P_j$. The limiting offsets can be $q=(1,1,1,1)$.
Thus $\theta_0=\pi/4$ but $\delta_0=\pi/4-\arctan c$ in
[A328](connectedexits.md). The mismatch can be very small.
It does not go to zero along the groups.

We use the freedom of [A331 §1](roundtails.md), including the
choice of the ray of the last join. This tests the inference
from connected exits to exact equality of angles. A334 separately
addresses the case of equality.

## 2. Change only the outer part of the profile

Use the rounded lines $M_N$ of A334 §2 with $N\ge10$, choosing
[A301 §4](twincoils.md) smoothing charts shrinking as $N\to\infty$.
Put $f(t)=\exp(-100e^t)$. Choose a smooth cutoff $\chi(R)$,
zero up to $1+f(4)$ and one from $1+f(3.5)$ on. Put
$$
         D_j(z)=z+i^j c\,\chi(|z|)z,\qquad M_{j,N}=D_j(M_N).
                                                               \tag{1}
$$
For small $c$ these are diffeomorphisms by a global derivative
bound on the perturbation. Its Lipschitz constant is $O(c)$ with
a possibly enormous **fixed** coefficient. Applied to the same
point $z$, the four maps give a square tuple, allowing zero side.

Apply (1) also to the unrounded lines. It acts by multiplication
by $P_j$ near both mouths and on both rays, by the identity
near the terminal connector. In the frame with positive ray
$P_j$ and radius unit one the terminal angle is
$2\pi N-\arg P_j$. Both legs remain polar graphs with strictly
decreasing positive heights. On the affected compact time
intervals the angular derivative was one and the radial derivatives
strictly negative. The original heights and the two interleaving
differences have positive minima on fixed compact comparison
intervals. It suffices to check through $4+4\pi$ by continuity,
since farther out we have just the common change of angular origin
within that slot. Shrink $c$ independently of $N$, also keeping
the active parts within $1.005$. Thus the heights decay uniformly.
The four rounded charts remain graphs of shrinking diameter.

## 3. No additional offset solutions

Two assertions hold uniformly for all sufficiently small $c>0$.

* Each $M_{j,N}$ with its rays has no positive square.
* In the disk of radius 50, any square tuple
  $(D_j(z_j))_{j=0}^3$ with $z_j\in M_N$ has all $z_j$ equal.

All four points must lie in the disk for the second assertion.
For the first assertion two vertices lie in the bounded active
part since the rays are collinear, giving a uniform bound too.

Suppose either assertion fails as $c\to0$. Some argument of
(1) must have radius above $1+f(4)$, by square exclusion on
$M_N$. Pass to limits. For fixed $N$ the limiting line contains
no positive square. For $N\to\infty$ the only possibilities are
the two unrounded infinite legs, the rays and the unit circle.
This set contains **no positive square with any radius above one**.
Use [A49 §§2–4](interleaved.md) with $h>0$ and give unit-circle
points infinite clock and zero height. The ray and circumradius
bounds are unchanged. In the large case a ray still dominates
its two neighbors, or the earliest finite clock dominates, since
other finite clocks differ by more than $.4$. In the small case
take the leading group at the least finite clock. All nonleading
heights are bounded by $h^6$, including zero heights. The same
leading-pair contradiction applies. There is no last connector case.

Thus all preimages collapse at one point of radius at least
$1+f(4)$. Subtract the tuple obtained by using $z_0$ in every
map (or in the same map four times for the first assertion).
This preserves the square equations. Divide by
$\max |z_j-z_0|>0$. By the Lipschitz estimate in §2 the limit
is a positive square on the rescaled **common** line.
Near this point the preimages are confined to a single local
chart by simplicity and separation from the deep turns. At a
smooth point its limit is a tangent line. At a shrinking mouth
it is a convex or concave graph in a fixed frame, possibly a
line. Indeed A301 §4 gives a uniformly Lipschitz graph differing
from a rounded broken line by a function of Lipschitz constant
$o(1)$ on the shrinking neighborhood. Translation and rescaling
preserve that estimate. No such graph carries a square, since
its vertices of extreme abscissa would be opposite and the two
others on different sides of their chord. This proves both
assertions. No uniform lower bound on deep turn spacings was used.

## 4. Break the synchronized squares

Fix this $c$, then fix $N$. Move only the last line a sufficiently
small amount to its left as in A334 §3, with center displacement
$i\epsilon$ and the same straight directions $P_3$. At the mouths
use initial velocity $P_3+i$ in place of $1+i$, tapering to $i$
on the rays. It still has positive left normal component throughout
the bends for small $c$. Near the terminal connector (1) is the
identity, so use the same map as A334, giving terminal angle
$2\pi N-\arg P_3-\arctan(2\epsilon)$ in the new frame. The proof
there gives disjointness from $M_{3,N}$, simplicity, positive
decreasing heights, interleaving, graph roundings and individual
square exclusion. For uniform decay require the additional change
of the radial graphs to be at most $1/N$.

No mixed square tuple in the disk remains for sufficiently small
$\epsilon>0$. Otherwise let $\epsilon\to0$ at this fixed $N$.
By §3 the preimages limit to one common point. With the first
point $X$ fixed, solve
$$
                       Z-(1+i)Y+iX=0
$$
for the two parameters of the second and third lines. At
synchronization the two real columns are independent. In a common
unit-speed parameter their values are $-(1+i)d+O(c)$ and
$d+O(c)$ with $|d|=1$, by the fixed derivative bound in §2.
The implicit function theorem gives uniqueness near the limiting
parameters. Synchronization always solves the equation, so the
fourth position would have to belong to the undisplaced last line,
contrary to disjointness. Choose such an $\epsilon_N<1/N$.

## 5. Connect the four lines

In the interval example of A334 §4 keep the same vertical
displacement $\mu\epsilon_N$ at $W$. Change the four local
horizontal paths relative to the reference points to
$$
            F_j(t)=t+i^j c\, t\,\xi(t/\delta)
$$
plus that displacement at $W$. Here $\xi$ is a smooth cutoff,
one for $|t/\delta|\le1/8$, zero from $1/4$ on. At each common $t$
the undisplaced tuple is a square. These graphs are uniformly
$O(c)$ perturbations in derivative of horizontal lines.
Use the lines of §§2–4 scaled by $\mu$ on the four slots
of half-length $1.5\mu$ along the actual directions. The slots
are straight and all insertions fit there.

We give the localization details because the four support
inequalities of A334 no longer hold exactly. Take $\delta$ small
and $c>0$ sufficiently small, with $\mu\le\delta^3$.
Localization to the four reference neighborhoods still holds
uniformly. Indeed in the contrary limit $\delta,c\to0$ the
positive limiting square and the collapsing cases at the bends
are unchanged from A334. For a collapsing square of span
$l\gtrsim\delta$ on a horizontal branch, moving points to the bare
model gives $l\le O(c+\mu)(l+4\mu)+4\mu$, impossible. For
$l=o(\delta)$ on such a branch the only possible square uses an
active point, by the slope bound. It lies entirely in the affine
window of that slot and is excluded by §§3–4. The vertical and
bend charts have not been altered.

In the four neighborhoods use offsets $x+ia,y+ib,z+id,w+ie$
as in A334, now in **unit piece coordinates**. Write $D$ for
the maximum modulus. Each of $a,-b,d,-e$ is at most
$H=2\mu+2cD$ by the slopes and the original one-sided bounds
elsewhere. Since they sum to zero, each has magnitude at most
$3H$. All abscissas differ by at most $6H$ by the square
equations. With any active vertex one abscissa has magnitude at
most $2\mu$. Thus $D\le2\mu+9H$, hence $D<50\mu$ for sufficiently small
$c$ (after absorbing $18cD$). This puts all offsets in the
affine windows. Division by $\mu$ now contradicts §4.

With no active vertex, if none is in a modified window, A334's
original support argument applies. Otherwise one abscissa has
magnitude below $\delta/3$ and all four signed heights are
bounded above by $c\delta$ using the cutoff. The same argument
puts all abscissas within $\delta/2$, well inside the graph
intervals around the four reference points. Fix $t_X$.
The first triple equation in §4 determines $t_Y,t_Z$ uniquely
on these intervals. Its linear part at $c=0$ is invertible and
the perturbation has Lipschitz constant $O(c)$. Thus both equal
$t_X$. The fourth point would have to equal $F_3(t_X)$, impossible
on its vertical translate since its real coordinate is strictly
increasing. This covers the bare model too.

Use these pieces in A334 §5. At $\mu=0$ the same argument gives
only synchronized squares in the modified region, with rank three
by §4 and common parameter motion. Elsewhere the horizontal
tangents at any limiting square are unchanged, including at
the ends of the cutoff. The limiting models converge as there
since the graph perturbations are fixed in unit piece coordinates.
The arm separation, comparability, simplicity and cuts between
groups are unchanged. At the four centers the synchronized
velocities are exactly $P_j$. The radius unit in (1) remains
one even though the *straight* velocities have unequal moduli.
This proves §1. As in A334 there are turn-calm tails.
