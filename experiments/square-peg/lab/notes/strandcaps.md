# A319 · Shorten by radius and keep the actual strands

Status: Proof draft

## 1. What the reduction gives

Use [A311 §1](slidingcuts.md) with the following change. Keep simple
two-arm limits and $C^1$ convergence on positive compact bands after
subsequence extraction, but **allow squares on those limits**. Keep
square exclusion on the two actual patches, the model and the decorated
arc. Only the latter exclusion is needed for the construction below.
Use arclength on the model, outward from zero on each arm. The center
parameter of slot $i$ is $s_i$, its radius scale is $\mu_i=o(s_i)$,
and its half-length on the model is $b_i\mu_i$, $1.1\le b_i\le2$.
The slots have disjoint interiors, so $\sum\mu_i<\infty$. They accumulate
only at the tip. No density restriction is imposed.

We construct finite tails in shrinking disks. Every new square must use
an **open radial cap**. At scales where the four parameters are comparable,
every [L334](turncalm.md) candidate with absolute real sum bounded away
from zero needs two deep old corners on distinct coils of different radii.
Both coils are larger than **every** shortened coil. In particular one
can count caps in the presence of arbitrary densities of much smaller
coils without treating those smaller coils as additional deep partners.

Section 5 gives a quantitative alternative when the four scales are not
comparable. A square through zero in a limit needs separate attention.
The two-corner conclusion is unconditional if no limit has a square
through zero, even if the limits contain other squares.

## 2. Two kinds of radial cap

Use the unit frame of the rounded [L72 module](interleaved.md),
reflecting the picture if necessary. On the undisturbed portions put
$$
 f(t)=\exp(-100e^t),\qquad
 U(t)=(1+f(t))e^{it},\qquad V(t)=(1+f(t+2))e^{it}.
$$
The arc enters on $U$ from angle $\pi$, joins at $2\pi N$ and returns
along $V$ to angle zero. Use the preserved turns and local graph
roundings of [A307 §2](bridgeturns.md). There are two choices.

* Join $U(t)$ straight to $V(t)$. The open cap has radial excess
  $f(t+2)<h<f(t)$.
* Join $U(t+2\pi)$ straight to $V(t)$. Here the open cap has
  $f(t+2\pi)<h<f(t+2)$.

Keep the old portions up to the indicated two points from their
respective exits. In either case these are adjacent visits on that
ray. Indeed successive radial clocks on the ray are
$t,t+2,t+2\pi,t+2\pi+2,\ldots$ in decreasing order of height.
The retained arc is simple and the cap interior misses the entire
old module. For definiteness take $4\pi\le t\le6\pi$ and $N\ge7$.
This puts the ends on intact turns with complete turns to spare.
The roundings are interior to the local charts at the four joins,
away from this strip. Equivalently the intervening preserved
turns separate this strip from the end charts. The radial direction
is transverse to both spiral strands. Thus the two joins have
ordinary short turns. The length in unit coordinates is bounded
independently of $N$. This uses only a bounded number of turns on
each leg, with bounded radial variation and bounded lengths at the
rounded ends.

The same construction works on any fixed finite angular interval
sufficiently far past the entrance, leaving modules with too few
whole turns unchanged. One need not put a cap in a rounding to
obtain the shortest possible prefix. The extra whole turns here
avoid that dependence on the rounding.

## 3. Order the replacements by size

At threshold $\lambda\downarrow0$ shorten **all** slots with
$\mu_i\le\lambda$ and enough turns. Leave all larger slots intact,
even when they occur closer to zero than a slot being shortened.
There are only finitely many larger slots. A full slot left for
lack of turns has length $O(\mu_i)$, as does each shortened slot.
Thus the resulting patch has finite length. We make no uniform
bound on the total length of the finitely many retained long coils.
Call their vertices old even when they are between the nominal cuts.

The changed slots are all in a parameter neighborhood tending to
zero. Indeed only finitely many slots lie outside any such neighborhood,
and each has fixed positive scale. Choose cuts outside the changes,
off the slot interiors (endpoints are allowed), tending to zero on
both arms. Include the intervening arc as the tail. The position
bound $|g(s)|\le s$ for the model and the slot bounds put the
whole tail in a shrinking disk. The parametrized patches converge
uniformly by the same estimates.

Here are the details of separation. A putative new intersection
must localize to zero by simplicity and uniform convergence.
Divide by the largest participating parameter $r$ and use the
compactness of A311. The changes in scaled positions are $o(1)$
by [A312 §1](limitdegree.md). The limiting double point must
have both parameters on the same arm with ratios to $r$ tending
to one, by simplicity alone. In that band projection along the
limiting outward tangent has model speed $1-o(1)$. Every active
point of a slot, including a cap point, lies within $1.01\mu_i$
of its center. Its projection is strictly between the projected
ends of the slot by the $1.1\mu_i$ margin. Straight exits and
unchanged model portions have disjoint projection interiors
from other slots. Within one slot use §2. This also excludes
intersections of a new cap with other old pieces.

In particular if a square does not use a cap interior, all its
vertices are points of the original square-free patch, an
impossibility. A square using zero is subject to the same rule.
A nonlocal old square elsewhere on a closing arc is outside this
local test.

## 4. The cost of a turn

All parameters of new squares tend uniformly to zero by
[A298](calmtails.md). Let $r$ be the largest of the four
unsigned model parameters and $d$ the smallest. Use the actual
whole-loop area $P\ge P_*>0$, or that range for an open control.
As in A305, write $B=[F]$, $T=[\alpha]$ on a common local lift.
Group depths only for active points on **unchanged large** modules.
For such a module set
$$
 D_i=\sigma_i\sum_{v\ {\rm active\ in}\ i}\epsilon_v t_v ,
$$
where $\sigma_i$ is handedness, $\epsilon=(-1,1,-1,1)$ in
counterclockwise order for one labeling, and $t_v$ is the
angular depth of A307 §2. Use the same sign on the two legs.
There are at most three such vertices since at least one is
on a cap. Put $m=\max\mu_i$ over these active slots, zero
when there are none. Uniformly,
$$
 \begin{split}
  2B&=\sum_i \mu_i^2 D_i+O(r^2),\\
  T&=\sum_i D_i+O(1+\log(r/d))\qquad(d>0).                   \tag{1}
 \end{split}
$$

For the primitive, a complete slot costs $O(\mu_i^2)$ relative
to the model. For a partial large one the leading term is
$\sigma_i\mu_i^2 t_v/2$ and the error is
$O(\mu_i^2+|c_i|\mu_i)$ at center $c_i$, by A307 (2).
Shortened and bounded-turn slots cost the same error without
a leading term. All model lengths and the sum of slot scales
on the intervening interval are $O(r)$, and its points are
$O(r)$ from zero. This proves the first line even across zero.

For the turn, each full slot contributes exactly zero change
between its straight ends. Close by a semicircle on the slot
diameter and compare the two turning theorems as in
[A310 §2](steercoils.md). The capped arc fits inside this diameter
disk as well. Partial shortened slots cost bounded turn including
the cap corner intervals. For a partial large module use A307.
On the model, tangent oscillation on each dyadic band is uniformly
bounded by $C^1$ precompactness and regularity of every subsequential
limit. Indeed uniform closeness of directions to one limiting
field gives a small continuous difference of their real arguments.
Across opposite arms at comparable parameters use ordered secants
as in [A317 §6](spiraldetour.md). For clarity, the secant lift of
the decorated arc agrees at unchanged model points up to a
common additive constant with the model lift. On a single arm
use zero net turn on full slots. Across zero choose one unchanged
reference point on each arm, and compare the lift between them by
deforming the insertions to straight segments, keeping the
ends and the straight germs fixed. Using the full slot half-length
as disk radius could lose separation on a curved model. We use
the spare room at the exits instead.

Take the active core inside the disk of radius $1.01\mu_i$
and keep the two straight exits. Use the disk of radius
$1.05\mu_i$ about the center for the deformation. Its projection
lies strictly inside the slot by the same compactness and
projection argument as in §3, and all such disks on a short end
are disjoint. The model meets it just along the straight diameter.
An embedded crosscut of the disk is ambient isotopic to the
diameter relative to the boundary by the Jordan–Schoenflies
theorem on the two halves and the Alexander trick. Apply these
isotopies simultaneously. They extend continuously over zero
because the disk diameters shrink. Ordered secants between distinct
parameters never vanish throughout the isotopy. At fixed pairs
outside the disks their directions are constant, so their relative
lifts are unchanged. This proves the claimed comparison at the
unchanged reference points. On the model, connect the two
tangent germs on opposite arms at scale $r$ by a fixed path of
ordered secants after rescaling. Simplicity on the compact signed
interval and the local regular cones keep this change bounded
on every converging subsequence. Moving from $r$ down to $d$
costs at most $O(1+\log(r/d))$ on each arm. This proves (1).

## 5. A precise alternative at the tip

Consider passing squares with $|B|\ge\eta>0$. If $d>0$, then
(1) and the necessary L247 inequality of [A305 (2)](turncalm.md)
give
$$
 m^2\left|\sum D_i\right|
 \le C m^2\big(1+\log(r/d)+|B|\big).                         \tag{2}
$$
Since $m=o(r)$, the last term is $o(|B|)$. Match positive
depths against negative ones as in A310 §2. There are at most
two matches. The unmatched weighted contribution is at most
the left side of (2). Thus on all sufficiently late such squares
at least one of the following occurs.

1. There are different retained coils with $D_iD_j<0$ and
   $|\mu_i^2-\mu_j^2|\min(|D_i|,|D_j|)\ge\eta/2$. In each,
   a vertex has the sign of its net contribution and depth
   at least a third of its magnitude. In particular both depths
   tend to infinity. The two corners are adjacent for the same
   handedness and opposite for different handedness.
2. $d=0$, or $d/r\le\exp(-c\eta/m^2)$ for a
   constant $c>0$ depending only on the patch and the period lower bound.

Indeed $m=0$ is impossible by the first line of (1). Outside
case 2 choose $c$ small enough that the unmatched contribution
is at most $\eta/2+o(|B|)$. The absolute matched contributions
sum to at least $2|B|-\eta/2-o(|B|)$, which proves case 1.

In case 2 a subsequential limiting square after division by $r$
has a vertex at zero and one at parameter magnitude one. It
is positive by simplicity. Hence excluding just **tip** squares
on limits suffices to remove case 2. More generally the same
two-coil conclusion holds if the model's actual lift oscillation
on the punctured bands in question times $m^2$ tends to zero
and the tested squares avoid zero. Uniformly bounded oscillation
on each dyadic band alone gives only the logarithm in (2).
For example logarithmic arms can accumulate arbitrarily many
turns across arbitrarily many bands. At zero itself A305 allows
an uncontrolled direction if there is no regular germ or ordinary
join there.

Thus the second line of (1) cannot be replaced by a uniform
$O(1)$ error just by citing L339. This is a gap in the proposed
unrestricted reduction, not an example of a passing square in
case 2 without case 1. Nothing here assumes that the coil
centers leave gaps in any annulus.

Even in case 1 the other two vertices need not consist of an
old third point and a single open cap. There may be **two**
cap points, possibly on the same segment. The test of a single
moving cap against three old points does not include all those
possibilities.
