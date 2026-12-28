# A315 · Crossbars at a tangential cusp

Status: Proof draft

## 1. A test by the sum of squared coil radii

Use the model, slots and coils of [A311 §1](slidingcuts.md),
**replacing** its hypothesis on rescaled limits. Assume the two
outward unit tangents of the model converge to the same vector.
Both the model and the decorated patch are simple and square-free.
Keep $\mu_i=o(s_i)$ for the scale of a coil centered at model
arclength $s_i$. The half-length of its straight slot is between
$1.1\mu_i$ and $2\mu_i$, with all active points within
$R\mu_i$ of its center, $R=1.01$. Slots can touch end to end.
There is no restriction on the number of laps or the handedness.

Take the common tangent as horizontal. Near zero the model arms
are graphs of $f<b$ for $x>0$ with $f(0)=b(0)=0$ and
$f',b'\to0$. Put $g=b-f$ and let $p_i$ be the horizontal
coordinate of the $i$th center. Use only slots in the local graph
neighborhood. In particular $p_i/s_i\to1$.

**Claim.** Turn-calm tails exist if
$$
      \liminf_{t\downarrow0}
        \frac{\sum_{0<p_i\le2t}\mu_i^2}{g(t)^2}=0 .            \tag{1}
$$
They also exist if $\mu_i=o(g(p_i)^2/p_i)$, without (1).
In both tests a sufficiently small constant in place of zero
suffices, as explained below. Use the actual enclosed areas on
a loop, or any periods bounded away from zero on a patch.
By [L334](turncalm.md) this gives a square on a loop locally
rectifiable elsewhere with such a tip.

The normalized model arms here coalesce. The same point in the
limit can represent two different arms at positive parameter.
Dividing by the largest radius as in A311 cannot localize a new
square to a single arm. We use a straight bar across the cusp
and compare two smaller scales, its length and the error in
completing a model square.

## 2. Which side has room?

Use the variables and action identity of [A166](cuspaction.md).
For small $q>0$ put
$$
 h=b(q)-f(x),\quad d=x-q,\quad z=x-h,\quad s=q-h,
 \qquad F=f(x)-d-f(z).
$$
Solve $F=0$ for $x$ near $q$. This is unambiguous on the end.
Indeed for $\epsilon$ bounding both slopes there, on
$|x-q|\le g(q)/2$ we have $h=(1+O(\epsilon))g(q)$ and
$|f(x)-f(z)|\le\epsilon h$. Thus $F$ has opposite signs at
the two ends and $F_x=-1+O(\epsilon)$. Since $g(q)=o(q)$
the arguments stay positive. At the root,
$$
 d=o(h),\qquad h\sim g(q),\qquad
 x'(q),s'(q),z'(q)\longrightarrow1.
$$
The derivatives follow by implicit differentiation, using
$F_q=1+O(\epsilon)$. Define the vertical excess
$$
                 \delta(q)=b(q)-d-b(s)=o(h).
$$
The points $(z,f(z)),(x,f(x)),(q,b(q)),(s,b(s)+\delta)$
in this order form an exact square. Hence $\delta$ never
vanishes on a sufficiently small interval, by square exclusion
on the model.

In fact $\delta$ is **positive**. For
$$
    A(q)=\int_s^q b-\int_z^x f-\frac{h^2-d^2}{2}
$$
we have
$$
 A(q)\sim \frac12g(q)^2,\qquad A'(q)=\delta(q)s'(q).           \tag{2}
$$
The integrals, both over length $h$, differ by $h^2+o(h^2)$
by the slope bounds. For the derivative use $f(z)=f(x)-d$,
$x=q+d$ and $z=s+d$ as in A166 (3). Since $A$ tends to zero
at the tip, its positivity excludes the constant negative
sign for $\delta$. In particular
$\int_0^t\delta(q)\,dq\sim g(t)^2/2$. Neither $g$ nor the two
bank slopes were assumed monotone.

## 3. Leaving room at four model parameters

Call the following four sites the reference sites at $q$,
using horizontal coordinates on the indicated arms,
$$
                 z,\ x\text{ on }f,\qquad s,\ q\text{ on }b.
$$
We first prove a sufficient condition. Suppose along a sequence
$q\to0$ we can take $\eta\to0$, $K\to\infty$ such that, for
each reference site $u$ and each coil on its arm with
$q/2\le p_i\le 2q$,
$$
      |p_i-u|\le K(\delta+\mu_i)
                 \quad\Longrightarrow\quad \mu_i\le\eta\delta .
                                                                    \tag{3}
$$
Only $\delta=\delta(q)$ at the current parameter is used.
Set $\tau=\sqrt{\eta}$, taking $\eta>0$.

On the lower arm choose a cut at model arclength within
$2\tau\delta$ of the point $(z,f(z))$. Do the same independently
on the upper arm at $(s,b(s))$. Use the following choice as in
[A311 §2](slidingcuts.md). In an arclength interval of length
$\tau\delta$ centered at the indicated point, avoid the strips
$$
       [s_i-3.1\mu_i,\ s_i-b_i\mu_i],\qquad
       1.1\le b_i\le2
$$
just inward of the slots of half-length $b_i\mu_i$. Use only
sufficiently late slots so that their strips are strictly away
from zero. Every strip or slot meeting the interval has
$\mu_i\le\eta\delta$ by (3), since horizontal distance is at
most arclength distance. Their whole slots are contained in an
interval of length $\tau\delta+O(\eta\delta)$. By disjointness
the strips cover at most
$(2/2.2)(\tau\delta+O(\eta\delta))<\tau\delta$. Choose a surviving
parameter away from endpoints. If in a slot, move it to the
inner end of that slot, retaining it whole. This costs at most
$4\eta\delta$ and puts every other late retained center at
outward arclength distance greater than $3.1\mu_i$ from its cut.
There is at most one exception on each arm, the slot immediately
after the cut.

Join the cuts by a straight bar. Its length is $\sim h$ and its
direction from lower to upper tends to vertical. In coordinates
normal and parallel to this bar, with the normal pointing outward
along the cusp, the retained portions near zero project strictly
forward of the bar except at the cuts. Indeed the model projection
has speed $1-o(1)$ on shrinking neighborhoods, and the center
of a retained slot is at least $1.1\mu_i$ farther along the
model while its active points are within $1.01\mu_i$ of the
center. More distant fixed portions miss the shrinking bar by
compact separation. The capped patch is therefore simple, and
its joins have ordinary short turns.

## 4. Squares on the bar

Any new square has at least one open-bar point and at least two
old points, counting the ends as old. All its points tend to
zero by [A298 §1](calmtails.md). Work in the bar frame, taking
the actual lower end as origin and writing $D$ for the bar
length. The bar is $[0,D]$ on the vertical axis and every
retained point has nonnegative horizontal coordinate. The
horizontal and vertical widths of the square are equal, say $w$.
The horizontal range is $[0,w]$. Let $m$ be the largest scale of
an active old vertex, zero if none. After moving active points
back to their centers, all old vertices lie on graphs of slope
$o(1)$ through the respective ends, at horizontal coordinates
at most $w+Rm$. Thus
$$
                  w\le D+2Rm+o(1)(w+Rm).
$$
First $w=O(D+m)$. If $m$ were bounded below by a fixed positive
multiple of $D$ along a subsequence, a largest active center
would lie within $O(m)$ of the cut on its arm by projection.
This puts it within $O(m)$ of the corresponding left reference
site, contradicting (3) since $\delta=o(D)$. Hence $m=o(D)$.

**Squares of width comparable to the gap.** Suppose $w/D$ stays
bounded below. Dividing by $D$ gives in the limit a positive
square on the two horizontal rays at heights zero and one with
their connecting vertical segment. At least one point is on
the segment. The only possibility is the unit square at the
ends. Indeed two bar points give a vertical supporting side.
With one bar point two of the remaining three share a supporting
horizontal line, again forcing axis alignment. The two right
vertices must be on different rays. In particular on the original
sequence the right vertices are old and on different arms.

We need the next order of this comparison. The two right
reference points $(x,f(x)),(q,b(q))$ have bar-frame coordinates
$$
           (D+O(\delta),\,o(\delta)),\qquad
           (D+O(\delta),\,D+\delta+o(\delta)).                 \tag{4}
$$
Indeed the bar vector in the original coordinates is
$(-d,h-\delta)+o(\delta)$, by the two cut tolerances. Subtracting its
clockwise quarter turn from the lower reference side
$(h,d)$ gives $(\delta,0)+o(\delta)$, of vertical component
$o(\delta)$ in the bar frame. On the upper reference side add
the missing vertical amount $\delta$ to that lower side.

Let $E$ be the largest coordinate deviation of a square vertex
from its corresponding corner of $[0,D]^2$. Thus $E=o(D)$.
Compare the two old right vertices to (4) on the model, allowing
the active displacement $Rm$. Their heights are
$$
              0+O(m)+o(E+\delta),\qquad
              D+\delta+O(m)+o(E+\delta).
$$
On the left, an old vertex has height within $O(m)+o(E)$ of
its end height. A new vertex has height between zero and $D$.
Here any left old vertex is on the arm at its own limiting
height, by $m=o(D)$. Opposite sides have equal vertical
increments, hence
$$
                     \delta\le O(m)+o(E+\delta).              \tag{5}
$$
Also $E=O(m+\delta)$. To see this explicitly, the left
heights are at least $-O(m)-o(E)$ at the bottom and at most
$D+O(m)+o(E)$ at the top. Their difference equals the right
height difference, so their individual deviations are bounded
by $O(m+\delta)+o(E)$. The left abscissas differ by the
vertical change along the bottom edge up to sign, and one is
zero. The two right abscissas are obtained by adding the
vertical increment along the left side. This gives the stated
bound by absorption.

Now (5) forces $m\ge c\delta$ for some $c>0$. But every active
center is within $O(m+\delta)$ of its reference point by (4)
and the bound on $E$. This contradicts (3) at a largest one.
No such squares remain.

**Squares much smaller than the gap.** If $w=o(D)$ then all
old points are on one arm, since $m=o(D)$. The vertical range
of those old points already equals $w$. For one open-bar vertex
it is the unique leftmost vertex, or shares that supporting side
with a cut point. In the first case the two vertical extremes
are old. In the second the opposite side is vertical and old.
Two open-bar vertices likewise leave the opposite side old.
Consequently
$$
                     w\le 2Rm+o(1)(w+2Rm).
$$
Thus $m>0$ and $w\le(2R+o(1))m$. As in A311, a largest slot
cannot satisfy the $3.1\mu_i$ clearance in §3, since then its
active vertex projects at least $(3.1-R-o(1))m$ beyond the
bar and $3.1>3R$. It must be the exceptional first slot.
Every other active slot would project at least $(2.2-o(1))m$
beyond the bar, since one traverses that entire first slot and
then at least the next active slot's half-length to its center.
Subtracting at most $R\mu_i$ still leaves this lower bound.
It exceeds the width, so only one slot is active.

On this arm the model tangent lift stays in a bounded interval.
There is only the short turn into the bar. By [A310 §2](steercoils.md)
complete slots contribute no turns and the one active slot gives
$$
       T=J+O(1),\qquad 2B=m^2 J+o(1),
$$
where $J$ is its signed alternating depth. The errors are uniform
since the intervening model intervals shrink, their slot lengths
are summable and the bar has length tending to zero. By
[A305 (2)](turncalm.md), $|J|\le C+(\pi m^2/P_*)|J|$ for any
passing square, with area lower bound $P_*>0$. Hence $B\to0$.
The two width cases exhaust subsequences, proving turn-calmness
under (3).

## 5. Accounting for all the bad scales

If (3) is unavailable, some fixed $\eta>0,K<\infty$ work in the
opposite direction at every sufficiently small $q$. Otherwise
one could use $\eta=1/n,K=n$ and diagonalize. Thus some site
$u(q)$ and coil satisfy
$$
 \delta(q)<\mu_i/\eta,\qquad
 |p_i-u(q)|\le C\mu_i,\qquad C=K(1+1/\eta).                    \tag{6}
$$
The restriction $q/2\le p_i\le 2q$ in (3) avoids fixed remote
slots for large $K$ and is sufficient in §§3–4. For a slot or strip meeting a cut interval, the center
is within $O(\mu_i+\tau\delta)$ of a site $\sim q$, and the slot
is late. For any participating slot in §4 its center tends to
zero by localization, and is within $O(D+m)$ of a cut. For the
largest such slot this gives $p_i\sim q$ since $\mu_i=o(p_i)$
and $D=o(q)$. It follows that $m=o(q)$, giving $p_i\sim q$ for
the other participating slots too.

The four site functions have derivatives tending to one, so
each coil in (6) accounts for a set of $q$ of length at most
$16C\mu_i$ across the four sites. Integrating and using (2)
gives, for all small $t$,
$$
             g(t)^2/3\le\int_0^t\delta(q)\,dq
               \le \frac{16C}{\eta}\sum_{0<p_i\le2t}\mu_i^2 .
$$
This contradicts (1).

Alternatively assume $\mu_i=o(g(p_i)^2/p_i)$. For every coil
in (6) we have $p_i\sim q$ and
$|p_i-q|\le O(g(q))+C\mu_i$. Since $\mu_i=o(g(p_i))$ and
the slopes tend to zero, $g(p_i)\sim g(q)$. Hence
$\delta(q)=o(g(q)^2/q)$ and (2) gives $q A'(q)=o(A(q))$.
Then $A(q)/q$ is decreasing near zero, impossible since it
is positive and tends to zero there.

For clarity, (3) can also be used with some fixed small
$\eta>0$ and fixed large $K$ along a sequence, uniformly in
the class. Indeed the geometric conclusions needed are that
the cut choices of §3 exist and are simple, and that all
new squares have old vertices on only one arm with at most
one active slot. If no pair of constants sufficed eventually,
take patches indexed by $n$ with arbitrarily late violations
for $\eta=1/n,K=n$. In each patch work sufficiently far down
that the local slopes and relative scales are at most $1/n$,
and all participating retained points and their slots are
in this neighborhood for every allowed cut. This uses
fixed-patch compactness as in §4. Ignore earlier strips as
in §3. Take one such violation per patch. The geometric
arguments of §§3–4 now apply along that sequence with errors
tending to zero and contradict the violations. Within each
fixed patch the final one-slot turn estimate is unchanged.
Consequently failure of turn-calm tails implies (6) with
fixed constants for every sufficiently small $q$. The same
two contradictions apply if the liminf in (1) or the limsup
of $\mu_i p_i/g(p_i)^2$ is smaller than a sufficiently small
positive constant.

## 6. The limitation

The test in (1) can accommodate individual coils much larger
than $g^2/x$ where the coil locations are sparse. For example
the numerical scales $p_i=2^{-i}$ and $\mu_i=p_i^{5/2}$ for
$g(x)\sim x^2$ have that property. This comparison of scales
does not assert square exclusion for a placement.

An attempt to obtain (1) from disjointness alone fails already
at the level of sizes. On the band $[t,2t]$ for dyadic $t$,
disjoint slots of scale $t^2/100$ and half-length twice that
scale can occupy a fixed fraction of the band. Their squared
scales then sum to order $t^3$, larger than $g(t)^2$ for a
quadratic cusp. No square-free placement with this obstruction
is claimed. The estimates do not use the full square exclusion
of the decorated arms to rule out such crowding. Nor does a bad
site in (6) force a square on its bar. In particular the argument
leaves open dense coils large compared with the missing-corner
excess at every scale.
