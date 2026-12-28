# A317 · Giving priority to the innermost corner

Status: Proof draft

## 1. A different test at the first opposite-arm rate

Use the simple square-free model, square-free patch and slots of
[A311](slidingcuts.md) with $\mu_i=o(s_i)$. Assume the two arms
have the $C^1$ asymptotics of A311 (1) with phases $0,\pi$ at
the **first** opposite-arm rate of [A316](criticalspiral.md).
The model and coils need no prescribed rate or sign of phase
drift. Write $s_i$ for outward model arclength at a slot center,
on either arm.

**Claim.** Turn-calm tails exist if
$$
          \liminf_{r\downarrow0}
            \frac1r\sum_{r/10\le s_i\le 10r}\mu_i=0 .           \tag{1}
$$
A sufficiently small positive bound works too. The proof gives
a test by projected intervals that also makes sense when (1)
fails. One can have many coils in every such band, and the
radii need not be small compared with the model's error in
the square equations. The resulting tails bend away from the
model. The estimates do not assert straight restoration works.

The obstacle is that the same point on a spiral participates in
different squares as $A,B,C$ or $D$. A displacement that helps
at $C$ can hurt at $B$. We will spend more displacement on the
innermost of the moving corners. Near a cut that displacement
must go to zero, and we treat this transition separately.

## 2. The sign supplied by the model

Use arclength in units of $r$ and rotate the plane to remove the
common rotation at that scale. In these units the two models
converge on compact positive bands in $C^1$ to unit-speed
$\pm P(s/|1+i\omega|)$. Use $G_r$ for the rescaled model before
insertion and $G$ for the limit. On the two families label
the vertices $A,B,C,D$ in counterclockwise order, $A$ largest.
In one family $A,D$ are positive and $B,C$ negative. The other
is its negative. Use $q$ for the outward parameter of $C$.
The limiting parameters are $\lambda_j q$, where $\lambda_C=1$
and
$$
             2.1<\lambda_B,\lambda_D,\lambda_A<3.4 .
$$
These bounds follow from the radii in A316. There are no other
positive limiting squares or squares through zero.

Work on $1/5\le q\le 5/2$. For each family project the residual
of [A312](limitdegree.md) onto its three regular directions at
the limiting square, retaining the scalar equation along the
unit normal $n(q)$ for last. Choose $n$ by A312 §2 using the
velocity of increasing $q$ on the limiting square. Then $n_j$
is normal to the arm and
$$
                 |n_j|/|n_C|=\lambda_j .
$$
Keeping $q$ fixed makes the derivative in the other three
parameters invertible on the regular equations. This is exactly
rank three with a kernel moving $C$. The implicit function theorem
on this compact interval gives unique nearby model parameters
$u_{jr}(q)$ solving the three projected equations, with
$u_{Cr}(q)=q$ and $u_{jr}(q)\to\lambda_j q$ in $C^1$. One can
use smooth orthonormal frames locally for the projections.
Uniqueness glues the solutions. Write $H_r(q)$ for the remaining
scalar residual on these parameters. Its sign $\sigma_r$ is
constant on the interval since the uncoiled model has no square.
The two families can have different signs.

For a possible actual square near this family let $t_j$ be its
rescaled parameters, $t_C=q$, and $z_j$ the displacements from
$G_r(t_j)$, including any retained coils. Then uniformly as
$r,\|z\|\to0$,
$$
 \begin{split}
 \max_j|t_j-u_{jr}(q)|&\le K\|z\|,\\
 0&=H_r(q)+\langle n(q),z\rangle+o(\|z\|).                   \tag{2}
 \end{split}
$$
Indeed the first estimate uses the uniform local inverse bound
on the regular equations of the model with residual $-P_qQz$,
where $P_q$ projects onto the three regular directions in
$S^\perp$. In the last direction the model derivatives on this
short segment tend uniformly to zero, since $n$ annihilates
the limiting derivative. This proves the second estimate even
if the $z_j$ were taken at points with uncontrolled derivatives.
In particular there is no additive error in (2) of the size
of the background drift.

## 3. The displacement field

Use the same rescaled arclength cut $c\in[1,2]$ on both arms.
We will choose it off all slots. On each restored arm there
is **one** family with $C$ on that arm. Use its field
$$
        N(t)=\sigma_r n_C(t)/|n_C(t)|
$$
and a smooth factor $\chi$ zero through $1/5$ and one from
$1/4$ onward, between zero and one. In the restored part add
$$
 d(t)N(t),\qquad
 d(t)=\chi(t)(c/t)^6\min\{a_r,p(c-t)_+\},\qquad p=10^{-4}.     \tag{3}
$$
Set the field to zero below the support. Take $a_r\to0$
much larger than the largest scaled slot size
$\rho_i=\mu_i/r$ in (1), for instance the square root of that
maximum plus $r$. The displacement vanishes at the cuts and is
uniformly small. Its derivative is $O(a_r)$ except within
$a_r/p$ of a cut where its norm is at most $p+o(1)$.
Use short turns at the two joins of this linear ramp. The
tail is rectifiable with length $O(r)$ in original units.

Consider a sequence of positive mixed limiting squares.
Precisely, rescale first by the largest parameter. Compactness
and original square exclusion put all parameters near zero.
If the largest parameter divided by $r$ tends to infinity,
the new point normalizes to zero, impossible since the spiral
limits have no square through zero and collapse is impossible
at zero with a parameter normalized to one. Thus a positive
limit in cut units is one of the families above. The largest
parameter is at least $c$ and the smallest at most $c$.
Consequently $q>1/4$ and $q<c$ on the actual squares, since
the smallest parameter is uniquely at $C$ and some vertex
is strictly new. Also $t_j>2q$ for all other corners.

For every other **new** corner $d(t_j)\le d(q)/64$. Even if
all those displacements have the wrong sign for this square,
their combined normal cost is at most
$3\cdot3.4\,|n_C|d(q)/64$. Thus the new points contribute at
least $.8|n_C|d(q)$ after multiplying the scalar equation by
$\sigma_r$. At retained points use the original model parameter
on the straight exits and any ordered assignment to the rest
of their slot for active points. A retained displacement costs
at most $4\rho_i$. Let $m$ be the largest active retained
scale in cut units, zero if there is none. All relevant centers
are in the band in (1), since $q\in(1/4,2]$ and the parameters
are asymptotic to the stated ratios. By (2), $H_r$ has the
favorable sign and $\|z\|\le 2d(q)+8m$. Therefore
$$
             d(q)\le K_1 m,\qquad m>0.                       \tag{4}
$$
Here and below the constants are independent of $c$ and $r$.
This settles the plateau since $a_r\gg m$. Only the ramp at
$C$ remains, with all three other corners retained.

## 4. The end of the ramp

From (3) and (4) we get $0<c-q\le K_1m/p$. For a retained
corner $j$ in a slot of scale $m=\rho_i$, the first line
of (2), the slot length and the uniform derivative bounds on
$u_{jr}$ give
$$
             |u_{jr}(c)-s_i/r|\le K_2\rho_i .                 \tag{5}
$$
In particular the ramp cannot simply be ignored. A coefficient
that turns on from zero has no uniform lower bound near the cut.

Choose $c$ outside all the intervals (5) for the two families
and the three roles $j\ne C$ on the appropriate arms. Also
exclude
$$
                         |c-s_i/r|\le4\rho_i                   \tag{6}
$$
on both arms. Use the slots in (1). The maps $u_{jr}$ have
derivative bounded below by one here. Thus the excluded length
in $[1,2]$ is at most
$(12K_2+8)\sum\rho_i$. Under (1) some $c$ remains at arbitrarily
small scales. Equivalently one can check that the actual union
leaves a point, regardless of that sum. Formula (5) now
excludes all the noncollapsed mixed squares.

## 5. The small squares at the joins

Simplicity and the remaining estimates need the small fixed
slope $p$ rather than just positional convergence. A mixed
collision or collapse must localize at a cut by the same
rescaling and simplicity argument as in A314 §4. In a horizontal
frame along the limiting tangent, the modified model from (3)
and the unmodified retained model together have slope at most
$.001$ and horizontal speed at least $.999$ near the cut for
late configurations. For the latter bound use an arbitrarily
small limiting parameter neighborhood, the unit-speed model
and the derivative bound of §3. By (6) any retained active
point projects outward beyond the cut by at least
$(4\cdot .999-1.01)\rho_i$. This proves separation there.
The rest of the restored model is embedded by the same graph
argument on compact bands, uniform convergence to the simple
arms and the unchanged inner portion.

If a mixed collapsing square involves active scale $m>0$,
move active points to their centers. Equal spans $w$ imply
$$
         w\le 2.02m+.001(w+2.02m)<2.03m
$$
where the last bound follows by solving the first inequality.
The active point of scale $m$ already projects farther beyond
the cut. Without active points the narrow graph excludes
perpendicular sides. Thus there are no mixed squares eventually.
Internal sums are $O(r^2)$ by the length bound. These tails
are even calm in the sense of [L327](calmtails.md).

For dense slots (5) and (6) might cover all choices. This is
a limitation of the projection estimate. Coverage by the
intervals does not construct a square, much less a passing
square on every route. The family at the critical quarter-turn
pair has a stationary corner at zero, so the first step of this
argument cannot be applied to it either.

## 6. One decorated arm can be arbitrarily dense

There is a simpler solution at the first opposite-arm rate
if all sufficiently late slots are on one arm. No condition
(1) and no phase drift estimate are needed. Even the two
normal signs of §2 are unnecessary.

Measure both arms by outward model arclength. On the decorated
one take a cut $a$ given by A311 §2. On the clean one take the
cut at $a/10$, restoring the model on both arms. Equivalently
leave the clean arm alone. These restorations are simple for
late cuts by the projection argument of A311 at a collapse
and simplicity of the limits away from a collapse. Deal with
collapsing mixed squares by A311 as well, including all the
corners at the cuts.

For a mixed square of positive limiting shape, a retained
point has parameter at least $a/10$, a new one at most $a$.
All four parameters are comparable to $a$ by A316 §3. Their
largest to smallest ratio is eventually less than four. If a
new point is on the clean arm, even the largest parameter is
less than $4a/10$, so there is no retained active point. If
a new point is on the decorated arm, there can be at most
**one** active retained vertex, since the family has precisely
two points on each arm. In both cases the part spanning the
four vertices on the parameter interval might pass through
zero. The latter detail matters for the real angle.

To handle it, note that the uncoiled limiting spirals wind
together. For two model points on opposite arms with comparable
small parameters the ordered secant across zero has uniformly
bounded argument variation after common rotation. Indeed allow
the two parameters to range over $[\alpha a,\beta a]$ for
fixed $0<\alpha<\beta$ containing the four parameters in its
interior after scaling back. On the whole rectangle of pairs
the normalized limiting differences are uniformly separated
from zero. To compare with *tangent* lifts, move one endpoint
at a time across zero while the other stays fixed on the clean
part of its own arm. More precisely use points strictly inward
of the two cuts, say at outward parameter $a/20$ on each.
The two triangles of ordered pairs near those points are on the
model. Connect a fixed pair on each triangle to the other by
a compact path of strictly ordered parameters on the signed
interval $[-a/10,a/10]$, after taking the decorated arm on
the negative side. After rescaling, the limiting secants along
that path stay nonzero by simplicity. Thus the change of argument
along it is uniformly bounded, and the small local graph cones
bound the differences to the two tangent lifts. This gives
a common comparison across the tip without assigning a tangent
there.

From these two anchors to the vertices the bare model turn is
bounded by the fixed ratio of scales. Complete coils have zero
net turn by A310 §2. The bare model and full-slot area costs
are $O(a^2)$ by length and disjointness. Thus with at most one
active depth the last estimate of A311 §4 gives $|B|=O(a^2)$
on all passing positive-shape squares. The nonregular tip cannot
be a vertex since no positive limiting square uses zero and
a collapse is at a cut. The all-new case is bounded by length.
This proves turn-calmness.

The same argument works if at some sequence of scales $r$
one bank has no slots with centers between $r/100$ and $10r$.
Choose $a/r\to1$ on the other bank by A314 §4. The positive
limiting square has all parameters strictly in that band with
room to spare, and both anchors are on restored pieces.
Outside that band the nominally clean arm can have arbitrary
slots. This gives a second way past a family even when (5)
covers the symmetric cuts.
