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
suffices, as explained below. **If only one bank has coils near
the tip, neither additional test is needed** (§7). Use the actual enclosed areas on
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
slots for large $K$ and is sufficient in §§3–4. For a slot or strip
meeting a cut interval, the center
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
site in (6) force a square on its bar. In particular this argument
leaves open dense coils on both banks large compared with the
missing-corner excess at every scale.

## 7. One decorated arm needs no extra size hypothesis

There is a second way through the cusp when all sufficiently
late slots are on **one** arm. We prove turn-calmness in this
case with no bound (1) or comparison to $g^2/x$. Orient the
coordinates so the decorated bank is upper. Here we use square
exclusion on the decorated patch essentially.

**A return map over the clean bank.** Extend $f$ from a short
closed interval to the line with small Lipschitz constant
$\epsilon<1/10$, using linear extensions at the endpoints.
For $u\in\mathbb R$ and $h>0$ set $v=u+h$,
$\Delta=f(v)-f(u)$. The square erected above the lower chord
has upper vertices
$$
        P=(u-\Delta,f(u)+h),\qquad
        Q=(v-\Delta,f(v)+h).
$$
The map $S:P\mapsto Q$ is a fixed-point-free orientation-preserving
homeomorphism of the open plane $H=\{y>f(x)\}$. Indeed given
$P=(x,y)$ solve
$$
           u=x+f(u+y-f(u))-f(u),\qquad h=y-f(u).
$$
For $Q=(x,y)$ instead solve
$$
           v=x+f(v)-f(v-y+f(v)),\qquad h=y-f(v).
$$
Both scalar maps are contractions with factor at most
$2\epsilon+\epsilon^2$. Solutions vary continuously and in both
cases $y-f(x)=h+O(\epsilon^2|h|)$ with implied constant one.
This also works for signed $h$ on the full plane. Scaling $f$
continuously to zero gives an isotopy of the plane maps to
$(x,y)\mapsto(x+y,y)$, and the positive horizontal increment $h$
rules out fixed points in $H$.

A sufficiently short punctured decorated upper end $\Gamma$
lies in $H$ by simplicity. It is disjoint from $S\Gamma$:
both lower points of any alleged match lie on the original
clean arm, since on this end $y=o(x)$ and $h=o(x)$ uniformly
by $\mu_i=o(p_i)$ and the graph slopes. Thus such a match
would give a square. In fact
$$
                         S^n\Gamma\cap\Gamma=\varnothing
                         \qquad(n=1,2,\ldots).                 \tag{7}
$$
Use the free disk lemma for Brouwer homeomorphisms, the one-disk
case of the periodic disk chain theorem of John Franks,
*Generalizations of the Poincaré–Birkhoff theorem* (1988).
An open topological disk in a plane disjoint from its first
image under a fixed-point-free orientation-preserving plane
homeomorphism misses every nonzero iterate. Here $H$ is a plane
by subtracting the graph and taking a logarithm of the height.
Any alleged two orbit points on $\Gamma$ lie on one compact
regular subarc. It has an open disk neighborhood disjoint from
its image by compact separation and a thin strip about the arc.
This proves (7), without a uniform thickness at the tip.

**The scales are small compared with the gap.** We show
$\mu_i=o(g(p_i))$. At once $\mu_i\le 2g(p_i)$ eventually:
an intact spiral point displaced almost vertically downward by
$\mu_i$ must stay above the clean bank. Here and below we use
the preserved whole return turn and small graph roundings of
A307 §2. Suppose instead $\mu_i\ge a g(p_i)$ along a sequence,
$a>0$. Put $p=p_i$, $G=g(p)$, and measure coordinates about
$(p,f(p))$ in units of $G$. On every fixed bounded window the
clean bank tends to height zero and the undecorated upper bank
to height one in $C^1$, since $G=o(p)$. On compact subsets of
positive height the maps $S$ in these coordinates converge in
$C^1$ to $(X,Y)\mapsto(X+Y,Y)$. This follows by the two
contraction equations, or implicit differentiation. For each
**fixed** $n$ the iterates converge there to $(X+nY,Y)$.

In these coordinates the coil contains a short arc on the left
of its center, a graph $X=X_i(Y)$ for $1-c\le Y\le1+c$ with
$0<c<\min(a/10,1/10)$ fixed, $|X_i|\le3$ and $|X_i'|\le2$.
Use the return spiral about angle $3\pi$ with angular
half-width $\pi/6$, wholly within the preserved turn. The frame
rotation tends to zero and the radial derivative in module units
has magnitude less than $.001$ there.

Choose a fixed integer $n$ with $nc>200$. The $S^n$ image of
the arc is a graph over the horizontal coordinate. Its horizontal
derivative with respect to $Y$ is at least $n-3$. Its domain
contains $[n-100,n+100]$, and on the left interval
$[n-90,n-20]$ its height is strictly below one by at least
$10/n$. On $[n+20,n+90]$ it is above one by at least $10/n$.
Indeed the image coordinates are
$(X_i(Y)+nY+o(1),Y+o(1))$ for this fixed $n$.

The decorated upper arm must cross this graph. At model abscissas
$n-50$ and $n+50$ choose actual unchanged points, moving to a slot
endpoint if necessary. All slots meeting this window have scales
at most $3$ in these units for late stages: their centers have
$p_j\sim p$ by $\mu_j=o(p_j)$, and
$\mu_j\le2g(p_j)\le2G+o(1)(G+\mu_j)$ by the slope bound.
Thus moving to an endpoint costs at most $12$ in abscissa.
Both endpoint heights tend to one. The entire upper subarc
between them stays in $[n-100,n+100]$ in abscissa by the same
bounds on slot lengths and active displacements. Its endpoints
are on opposite sides of the image graph, contradicting (7).
This proves the asserted scale bound.

**A tilted bar.** Use the cuts of A311 §2 on the upper arm.
Write an upper cut as $(a,b(a))$. Choose $L$ with
$g(a)\ll L\ll a$ in the sense of successive ratios tending
to zero and $\epsilon_a L=o(g(a))$, where $\epsilon_a$ bounds
the model slopes on $[0,2a]$. For instance take the smaller
of $\sqrt{ag(a)}$ and $g(a)/\sqrt{\epsilon_a}$, ignoring the
second choice if the slope bound vanishes.
Cut the clean lower bank at $a-L$ and join straight. The slope
of this bar tends to zero but exceeds $\epsilon_a$. Thus it
misses the retained lower bank except at its end. The retained
upper arm projects strictly beyond $a$ locally by the slot
bound in §3. This gives a simple cap with ordinary joins.

We need only test squares using two or more active slots. In
that case there are at least two old upper vertices. If there
is also an old lower vertex, there is exactly one new point.
Write $w$ for the common width. Since an upper point is at
abscissa at least $a$ and the new point at most $a$, every
old abscissa is within $w$ of $a$. An active center is within
$w+R\mu_i$ of $a$, hence $\mu_i=o(g(a)+w)$ by the scale bound
and the vanishing slopes. Measured from $f(a)$ all upper
heights are $g(a)+o(g(a)+w)$ and the lower height is
$o(g(a)+w)$. The bar point is within $w$ horizontally of its
upper end, so its height too is $g(a)+o(g(a)+w)$. Consequently
$w\sim g(a)$, and after division by $w$ three square vertices
would be collinear. This is impossible.

If all old vertices are upper, the bar and the upper model
together form a graph of slope $o(1)$ on the involved interval.
As in A311 §4 project each active point to its center to obtain
$w\le(2R+o(1))m$. A largest active slot with the $3.1\mu_i$
clearance cannot reach a bar square, and if it is the exceptional
first slot no second active one can reach it. This proves that
every new square has at most one active slot. The last estimate
in §4 applies on the whole cap since the two model tangent lifts
have bounded oscillation and the two joins use short turns.
This finishes the one-bank case.

The same shear argument does not apply with coils on both
banks. A match of two upper points under $S$ may then require
a **deleted** lower model point. Disjointness from the first
image, needed for (7), would no longer follow.

## 8. A clean interval at selected scales suffices

The preceding argument also works when **both** banks have
infinitely many coils. It suffices that for some fixed
$0<\alpha<1<\beta$ and arbitrarily small $t$ one bank has
no slot centers in $[\alpha t,\beta t]$ in horizontal coordinates.
Pass to a sequence with that bank lower. Since $\mu_i=o(p_i)$,
on each strictly smaller relative interval the whole lower
graph is unchanged eventually.

We justify the localization of the free disk step. Use three
nested closed relative intervals about $t$ with fixed endpoint
ratios, each strictly inside the next and the largest strictly
inside the clean interval. On the largest of the three, take
the decorated upper arc in model order, extending the ends
through any slot they meet. All those extra horizontal
displacements are $o(t)$. The arc stays above the lower graph,
by disjointness and its unchanged endpoints. Its heights above
that graph are $o(t)$. In the test for $S\Gamma\cap\Gamma$
both lower vertices therefore have abscissas inside the clean
interval. The same application of the free disk lemma proves
(7) for this arc. It is **not** necessary that all intermediate
orbits remain over the clean graph. The homeomorphism uses the
extended model on the entire half-plane.

It follows that $\mu_i/g(p_i)\to0$ uniformly for centers in
the middle interval. Otherwise scale around offending centers
as in §7. The bound $\mu_i\le2g(p_i)$ uses only the clear
lower graph near the given slot. Every fixed window of the
rescaled crossing proof is in the largest interval eventually
because $g(p_i)=o(t)$ and the offending centers have a fixed
relative margin there. Thus the same iterate contradiction
applies.

Choose the upper cut $a\sim t$ by the localized strip selection
of [A314 §4](weakdetour.md), using $s/x\to1$. The lower cut
$a-L$ of §7 belongs to the innermost interval. Any new square
lies entirely over that interval eventually. Indeed its vertices
tend to the tip, and one has abscissa $\sim t$ on the bar.
If the greatest vertex abscissa is $x_*$, all heights are
$o(x_*)$ since the arms are tangential and the insertions
have $\mu_i=o(p_i)$. Equality of the two widths forces every
abscissa to be $\sim t$. The participating centers are also
$\sim t$. Hence the tilted bar proof of §7 applies with exactly
the clean and small-scale information just established.

In particular, failure of turn-calm tails at a tangential cusp
would require slot centers on **both** banks in every fixed
relative interval about every sufficiently small scale. Even
that density condition is only necessary.
