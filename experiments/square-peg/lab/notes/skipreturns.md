# A303 · Skipping returns on both arms

Status: Proof draft

## 1. Which part must still be controlled?

Use the patch and the real primitive in [A298](calmtails.md). Assume
the patch contains no square. Put the tip at zero and orient each
arm outward for the construction. Both arms are smooth and regular
away from zero. Call a square mixed if it uses both an interior
point of the replacement and a retained point.

There are always shrinking replacements with **no mixed squares**.
Fix two cuts so close to the tip that the discarded portion lies
strictly inside the prescribed small disk. First preserve a short
collar just beyond each cut, on the discarded side. Approximate
the rest arbitrarily closely by leaving the arms intact down to
a much smaller first entrance from outside into a common disk,
then using its straight chord. That open chord misses everything
kept, since it lies in the open smaller disk. These are rectifiable
replacements. If mixed squares persisted as the smaller disk shrank
with the outer cuts fixed, a limit would be a square on the original
arc or collapse at a retained point. At the latter, inverse continuity
places all vertices in the unchanged portion, also impossible.
Now send the outer cuts to zero.

This is a statement about **fixed** outer cuts. The new tail itself
may carry large sums at the inner cut. In the other direction the
simple chord has no internal squares but can have large mixed sums
at every depth, as in [A301](twincoils.md). Neither argument controls
the other kind on its chosen replacement.

## 2. A simultaneous shortcut on all regular annuli

Here is a version that follows each arm and cuts across the detours
that come back out. For an outward arm $z:[0,1]\to\mathbb C$, put
$\rho(t)=|z(t)|$. Choose a common small $R_0>0$ so that all visits
to radii at most $R_0$ on either arm occur on initial subarcs lying
strictly within the radii of both outer endpoints. This is possible
by compactness and injectivity. For $0<r<R_0$ put
$$
   l(r)=\sup\{t:\rho(t)<r\},\qquad
   u(r)=\max\{t:\rho(t)=r\}.
$$
These are respectively the left and right limits of the last visit
as a function of radius, by continuity and compactness. The intervals
$[l(r),u(r)]$ are ordered and disjoint for different radii. Viewed
from outside inward, an interval of positive length starts when the
arm first hits $r$ and ends just before it penetrates below $r$.
It stays at or outside $r$, including any intervening tangencies.

On any closed positive band with endpoints regular values for both
arms, retain the last visits, filling each such interval by a single
circular arc at radius $r$ with **the same lifted angle change**.
Regular values are available by Sard on compact punctured pieces.
At a regular value $l=u$. Here are details ensuring this prescription
can actually be used on both arms at once.

* For $l<u$ the lifted change has magnitude less than $2\pi$. Close
  the original detour along either circular return on a slightly
  smaller circle, using two radial segments to reach it. Both closures
  are Jordan curves. Their windings about zero differ by one and
  each is $0$ or $\pm1$. The return giving zero winding selects
  the claimed shortcut. Endpoints are distinct by injectivity.
* The other arm's last contact at $r$ cannot lie inside this shortcut.
  Otherwise run radially from the slightly smaller circle at that
  angle to the last contact, then along that arm to its outer end.
  It starts on the closing arc, enters the bounded side of the
  zero-winding closure (the inner disk is outside), and ends outside
  by the choice of $R_0$. It cannot cross the original detour, the
  smaller circle or the two radial connectors. The same reasoning
  applies at $l(r)$ of the other arm, since its entire subsequent
  path stays at or outside $r$. Hence when both arms have a shortcut
  at $r$ the circular arcs are disjoint. Indeed two overlapping
  closed arcs with four distinct ends would contain an endpoint
  of one in the other.
* On each skipped interval interpolate the lifted angle linearly in
  time. All other times between the chosen last visits have radius
  equal to the running minimum on the remaining suffix. To see this,
  if the radius exceeds that minimum $v$, the time is between $l(v)$
  and $u(v)$. If the minimum is attained again at the same radius,
  the intervening times are included in the same interval.
  The new radius is this continuous nondecreasing minimum. Uniform
  continuity of the lift on the compact time band gives continuity
  also at accumulating shortcuts. The modified lift has no greater
  variation than the original on the band, by linear interpolation
  on disjoint intervals. Thus the paths are rectifiable. Distinct
  radii separate the levels and each filled level is simple.

Take common regular radii $0<b<R<R_0$, trim at the two last visits
to $R$ and use these paths down to $b$. Join by the chord at $b$.
All retained portions after the last visits stay outside $R$ and
the open chord is strictly inside $b$. This gives a simple finite
tail inside the closed $R$-disk. The shorter circular arc is not
always the one selected by the winding test.

## 3. What remains after erasing

Write $\theta$ in radians for the angle of a shortened arm.
On any subinterval in a band $s\le\rho\le2s$, integration by parts
after subtracting the initial angle gives
$$
       \left|\int\lambda\right|
       =\tfrac12\left|\int \rho^2\,d\theta\right|
       \le 4s^2\operatorname{osc}\theta .
$$
Indeed $\rho^2$ is monotone and the two contributions are bounded
by the supremum and variation of $\rho^2$ times the oscillation.
The chord contributes at most $b^2$ on any subinterval. Thus a bound
on every tail increment is
$$
 B(b,R)=b^2+4\sum_{\text{both arms}}\ \sum_s
                s^2\operatorname{osc}_{[s,2s]}\theta,            \tag{1}
$$
using bands with $2s=R,R/2,\ldots$ stopped at $b$ and restricted
to the available radii. Include the full fiber on band boundaries.
One may also use separate outer cuts when the resulting arcs and
the retained pieces are disjoint except for the joins.

For a kept point $x$ write $J(x)$ for the integral **from its cut**
to $x$ along the retained portion of its own arm. Set $J=0$ on
the replacement. In the original traversal direction a primitive
anchored at the incoming cut differs from $J$ by at most $B$ at
every point. Consequently for every square in geometric order,
$$
 \left|\Phi-\big(J(Q)-J(P)+J(S)-J(R')\big)\right|\le4B,         \tag{2}
$$
where $R'$ denotes the third vertex. In particular when $B\to0$
the internal squares are harmless, and the signed test on the kept
vertices of mixed squares is necessary and sufficient for **this**
choice of tails. For a noncalm subsequence with $|\Phi|\ge c>0$
and $4B<c/2$, some retained vertex has $|J|\ge c/6$.

There are two different losses here.

1. On a shortened arm large winding can still occur about zero.
   Bounded oscillation on dyadic bands would suffice for (1) to
   tend to zero, and even a summable weighted bound suffices.
   A square on a new circular piece need not have existed before
   the change. Thus [L33](radial.md) cannot simply be applied to
   the shortened arm assuming square exclusion on the original.
   [L37](fibres.md) controls actual returns under extra hypotheses.
   [L71](homothety.md) concerns two thin bands of homothetic convex
   levels and explicitly exempts disks centered at the origin.
2. Even with small $B$, replacing an entire detour can change the
   primitive *inside* the detour by an arbitrarily large amount.
   On the part kept outside the cuts those values have not changed.
   No estimate on the shortened arms alone bounds the $J$ terms.
   For a sharp example take $b$ close to a common regular $R$ and
   join along the circle at $b$ instead of using its chord. The
   shortened arms meet this circle only at the ends. The join costs
   at most $\pi b^2$, and by regularity the band oscillations at
   fixed $R$ tend to zero as $b$ increases to $R$. Yet
   [A302](coilchain.md) defeats **every** such replacement with
   $b>R/5$ for its example. A straight chord at $b$ can pass
   through zero, so that comparison would fail for the chord.

## 4. A case where the cuts can be chosen independently

Here is one sufficient condition for a square-free patch to have
calm tails. It keeps no global bound on visits, length or primitive
variation in the deleted parts.

Assume that on the two punctured arms, as $t\to0$ from outside the
tip in the outward parametrizations,
$$
 z_i(t)=e^{i\beta_i}P(\rho_i(t))\,e^{io(1)},\qquad
 P(s)=s e^{i\omega\log s},\qquad \beta_1\ne\beta_2\pmod{2\pi}.     \tag{3}
$$
Require that the two full model arms together with zero contain no
positive square. This includes two distinct rays, and the opposite
logarithmic spirals at the rates of [A301 §3](twincoils.md). For
rays, a square cannot use three collinear points. With two on each
ray the two chords could neither be parallel sides on distinct
lines nor diagonals meeting in both relative interiors.

For each arm **separately** suppose there are regular cut radii
$R_{i,j}\to0$ such that
$$
 \lim_{\delta\downarrow0}\limsup_{j\to\infty}
 \sup_{\substack{t\ge u_i(R_{i,j})\\
           \rho_i(t)\le(1+\delta)R_{i,j}}}
        \left|\int_{u_i(R_{i,j})}^{t}\lambda\right|=0 .           \tag{4}
$$
Only returns on the kept side of a cut enter (4). The integral is
taken on the whole intervening old subarc, even if it leaves the
thin band. A sufficient check is a uniform $O(R_{i,j})$ length
bound from the cut up to the last return below $1.01R_{i,j}$ on
that arm. Indeed the entire subarc then stays at distance $O(R_{i,j})$
from zero. The two sequences of radii need have no comparable
subsequences.

Choose common regular inner radii $b_j=o(\min_i R_{i,j})$. On each
arm use §2 between its own cut and $b_j$. The phase error in (3)
has a continuous real lift tending to zero on the end, since it
eventually lies on a short arc about $1$ after exponentiation.
On a skipped interval its two endpoint radii agree, so the filled
phase error lies between those endpoint errors. In particular (3)
still holds uniformly on the new parts. This keeps each replacement
arm disjoint from the other arm, whether shortened or retained, by
the fixed phase separation. The old parts away from the ends miss
the small disks. The common inner chord completes a simple tail.
On any dyadic band the lift oscillates by at most
$|\omega|\log 2+o(1)$ on the shortened parts. Formula (1) therefore
gives $B=O(\max_i R_{i,j}^2)$.

Suppose some mixed squares have $|\Phi|\ge c>0$ along a subsequence.
Choose a retained vertex $x_j$ given by (2), passing to a fixed
arm $i$. All vertices approach zero by A298. Let $m_j$ be their
largest radius, so $m_j\ge R_{i,j}\gg b_j$. Divide by $P(m_j)$.
Every limiting vertex belongs to the model by (3), including zero
for any vertex on the inner chord. The limit square must collapse,
and the common limiting radius is one. In particular no vertex
can be on the inner chord. The two model points at radius one are
distinct, so all vertices must be on the same arm $i$. One is new,
of radius at most $R_{i,j}$, and one is retained, of radius at
least $R_{i,j}$. It follows that $|x_j|/R_{i,j}\to1$. Condition
(4) contradicts $|J(x_j)|\ge c/6$. This proves calmness.

By [L327](calmtails.md), a loop locally rectifiable elsewhere and
with this model and these cuts has a square. Equivalently, under
(3) with a square-free model, failure of calmness forces **one
fixed arm** to fail (4) on every choice of cuts. In fact there is
a fixed $c>0$ on that arm such that for every $\delta>0$, all
sufficiently small regular cuts have supremum in (4) at least $c$.
To prove this last assertion, failure of calmness supplies a
uniform $\eta>0$ such that every sufficiently small simple tail
produces a square with $|\Phi|\ge\eta$. Otherwise take a diagonal
sequence. Fix $c=\eta/7$. If neither arm had the asserted lower
bound, on each arm there would be a **fixed** positive width and
arbitrarily small regular cuts with supremum below $c$ on that
width. Choose the cuts independently. The same normalization as
above gives $|J(x_j)|\ge\eta/6$ at relative distance $o(1)$ from
one cut, a contradiction. The choice of fixed widths after fixing
the threshold avoids interchanging two limits.

## 5. Limits of this approach

The assertion with a fixed arm uses (3). More generally a mixed
square could span a much larger scale than the cut with just one
new vertex, or converge after normalization to a positive square
of the shortened model. Even under (3) a small angular error
around the tip gives no estimate on the number of turns about
other centers. A point deep in an old coil can lie just beyond a
cut in radius. Its $J$ may be large even if the two ends of the
coil have nearly equal primitives.

The remaining question is whether a square-free patch always
allows a simple rectifiable replacement controlling internal and
mixed sums at once. Neither the universal last-visit construction
nor the two-sided obstruction in A302 settles it.

## 6. A control for the one-sided estimate

Even the fixed-arm obstruction after (4) can occur on **both**
arms of a patch with calm tails. Take the two opposite real rays.
In the coordinates of [A301 §4](twincoils.md) install its rounded
modules centered at $s_n=1/n$ on the positive ray, at scale
$\mu_n=10^{-5}n^{-3}$, and install their negatives on the other ray.
Take $N_n=\lceil n/\mu_n^2\rceil+4$. The $10\mu_n$ disks are
disjoint by $s_n-s_{n+1}=1/(n(n+1))$, and the modified parts lie
within $2\mu_n$ of their centers. Use a regular parameter on each
inserted piece, matching the straight ends. Only zero is exceptional.
This is a two-sided variant of the spacing in
[L219](crowdedwedge.md).

The arc is square-free even after arbitrary omissions. A putative
square has a vertex in a module of largest used scale $\mu$. The
vertical width is at most $4\mu$, and the horizontal width is the
same. Thus all four vertices lie in the $10\mu$ disk of that module
where the module with its two straight rays excludes a square.
Truncate between the $n$th and $(n+1)$st modules on both arms and
restore the straight interval. These are calm tails.

Condition (3) holds since $\mu_n/s_n\to0$. Fix $\delta>0$ small.
For every sufficiently small regular $R$, the radial band from
$(1+\delta/3)R$ to $(1+2\delta/3)R$ contains a whole module on
each arm, since both the relative spacing and relative widths tend
to zero. It lies **after** the last visit to $R$ in outward order.
Indeed the line pieces and all later modules are at larger radii
than $R$. On the preserved turns the primitive difference between
the first and last is at least $\pi\mu_n^2(N_n-4)-O(s_n^2)$ in
magnitude by A301 §8. Measured from any cut, at least one of those
two values has magnitude at least half that much. This diverges
even though the alternating sums on the straight truncations are
vacuously zero. An estimate on all old points can therefore fail
far more severely than the necessary test on actual square vertices.
