# One component must survive all local approximations

Status: Proof draft

## 1. The local test

Let $\gamma$ be a square-free positive Jordan traversal with period one,
enclosing area $A$. Its trace is null. Put $h=\sigma A/128$ with
$\sigma$ from [L209](squarephase.md). For a short arc write $H$ for
its signed area after closure by the straight return, defined when
that winding is absolutely integrable.

Mark a closed set $B$ of clocks. A clock belongs to $B$ if every
neighborhood contains a subinterval of length less than half a lap
with $H$ defined and $|H|\ge h$. Marking is done using the original
trace. Even $B$ equal to the entire circle is allowed.

For a proper closed clock interval $I$ use simple polygonal arcs
converging uniformly to $\gamma|_I$ as traversals. Call such a
sequence admissible when, at each $t\in I\setminus B$, for every
sequence of subintervals shrinking to $t$ on the approximants,
$$
                     \limsup |H_j|\le h .                       \tag{1}
$$
Here and below include subsequences. For the full clock circle use
simple closed polygons and the same rule. No upper bound on length,
area variation or number of edges is imposed.

**Claim.** There is one connected component $K$ of $B$ with this
property. Take **any** $I$ containing $K$ in its interior, any
admissible sequence there, and any $0<\delta<1/2$. On each late
approximant use quadruples in one interval in $I$ of length at most
$\delta$, in any order. Retain a quadruple only if
$$
       |f(Q)-f(P)+f(S)-f(R)|\ \ge\ 16h ,                       \tag{2}
$$
where $f$ is a real primitive of $(x\,dy-y\,dx)/2$ in that short
interval in fixed coordinates. Then the errors
$$
                 E=(Q-m-iw,S-m+iw),\quad
                 m=(P+R)/2,\quad w=(P-R)/2
$$
of retained quadruples contain a **fixed open ball about zero**
throughout the tail. Its radius can depend on $I$, the sequence and
$\delta$. As in [L211](defect.md), coincidences are allowed.

In particular $E=0$ gives an actual square in this patch on every
late approximant. A collapsed tuple would violate (2). If $B$
has empty interior, $K$ is a single point. In that case every
neighborhood of the **same point** has to pass this test, even when
different approximations are used in different neighborhoods.

## 2. Existence of admissible sequences

Use the contours of [L51](depth.md). For intervals shrinking to a
clock outside $B$, the bridges give endpoints converging in clock
to the same point. The signed comparison L51 (2) shows that the
absolute areas on these intervals have upper limit at most $h$.
In fact the corresponding original chord windings are absolutely
integrable and the original intervals are eventually in a neighborhood
where their absolute signed areas are less than $h$.

Approximate each fixed piecewise circular contour by a sufficiently
fine inscribed polygon, retaining the corners. The approximations
are simple by the local projection and separation argument of
L209 §5. Their primitives converge uniformly in the piecewise
regular clock by convergence of secant velocities in $L^1$.
Retiming to the comparison clock preserves these estimates.
Choose both errors below $1/j$ at step $j$. The resulting polygons
satisfy (1). They supply a global sequence and, by restriction,
local ones. They also show that $B$ cannot be empty, by L209 §6.

## 3. Joining finitely many different choices

Suppose no component works. A failure on the entire circle is
impossible by L211 (2), since for errors tending to zero its phase
has distance approaching $\sigma A$ from the period lattice, and
all four clocks coalesce. Thus for each component there are a
proper closed interval containing it in its interior, a failing
sequence, a span bound $\delta$ and errors tending to zero **missed**
by all the retained tuples of that span. We have passed to a
subsequence in making this last statement. In particular $B$ is
proper.

Make finitely many cuts in the complement of $B$ so that each
closed piece meeting $B$ is contained in the interior of one of
these failing intervals. Indeed each component, being a point or
a closed arc, has a slightly larger open interval with endpoints
outside $B$ and closure inside its failing interval. Points of
the complement occur arbitrarily close on each outer side by
maximality of the component. Take a finite subcover of $B$ by
such open intervals and cut at all their endpoints. A piece
meeting $B$ is inside the closure of some covering interval.
For each such piece $J_i$ choose the local polygonal sequence on
its enlarged interval, indexing its missed errors by $e_{i,j}$
and its span by $\delta_i$. For remaining pieces use the global
sequence of §2 on slightly enlarged intervals.

We need a single polygon at stage $j$. The following joining
details ensure that each selected piece is preserved near $B$.
Around each cut $c$ take a fixed small closed clock window disjoint
from $B$ and from all other windows. Use the incoming map $a_j$
up to $c$ and the outgoing map $b_j$ from $c$ onward, restricted
for now to their respective halves of the window.

* If these half-window arcs intersect, take the earliest contact
  along the first arc with the second. Keep the first up to that
  contact and the second from that contact onward. These parts
  have no further intersection by the choice and simplicity.
* Otherwise connect $a_j(c)$ to $b_j(c)$ by a segment. On the
  segment take the first point on the second half-window arc and
  the last point on the first before that. Keep the section of
  the segment between these points and the corresponding prefix
  and suffix. Its open part misses both retained arcs.

All clocks removed at this join tend uniformly to $c$. For a
contact of the two arcs this follows from uniform convergence and
the fact that the two original halves intersect only at the cut.
For contacts with the segment use the same argument since the
whole segment shrinks to $\gamma(c)$. Use a shrinking window
inside the fixed one containing the trimmed clocks in its interior.

All possible intersections of nonadjacent pieces, or of adjacent
pieces outside their common fixed windows, are excluded for late
$j$ by compactness and injectivity of $\gamma$. In the case of two
pieces there are two separate common windows, treated at their
respective ends. Thus the new polygon is simple. Retime only inside
the shrinking windows, running the new paths continuously and
injectively through them. This preserves uniform convergence. In
particular the polygon is positively oriented for late $j$.

At clocks outside $B$, every shrinking subinterval on the joined
polygons has
$$
                       \limsup |H_j|\le 2h .                    \tag{3}
$$
Indeed near a cut it uses at most two shrinking subintervals from
the source maps and possibly a straight connector. The chord
corrections tend to zero since all positions converge to one point.
Away from the cuts (1) applies directly.

## 4. Moving the two targets separately in each piece

For each piece meeting $B$, the compact set
$$
       D_i=\{(\gamma(t),\gamma(t)):t\in J_i\cap B\}
$$
in $\mathbb C^2$ is disjoint from all the others. Use a smooth
compactly supported cutoff equal to one near $D_i$, with the
supports pairwise disjoint. In raw coordinates sum the linear
Hamiltonians generating the respective translations $e_{i,j}$,
each multiplied by its cutoff. Their time-one maps converge in
$C^1$ to the identity, and in a smaller fixed neighborhood of
each $D_i$ they act by precisely $e_{i,j}$ for large $j$. Use
the same factor order as for the outputs in L211. For the area
normalization simply conjugate these maps by the dilations used
there. A dilation by $s$ changes the Hamiltonian to $s^2 H(z/s)$.
All factors $s$ remain bounded above and below away from zero.

Apply L211 §2 to the joined polygonal sequence with these maps
after rotation. Explicitly, the kernel estimate and the contact
coordinate error used there still tend to zero since we have a
fixed compact support and the Hamiltonians tend to zero in $C^1$.
For each fixed polygon smooth it first, using the **same raw map**
under the normalization. Compactness passes its spatial intersection
equation and closed phase windows back to the polygon as in L211.
Consequently there are four clocks on each late polygon for which

* the pair $(Q,S)$ is the image of $(m+iw,m-iw)$ under the raw
  time-one map, and
* the alternating primitive sum has distance tending to $\sigma A$
  from multiples of the joined polygon's area.

The errors tend to zero, so the four clocks coalesce along a
subsequence at some clock $t$. Otherwise the limit has a square.
If $t$ lies outside $B$, (3) puts each of two real primitive
differences along the short interval within $2h+o(1)$ of zero in
absolute value. Their sum cannot have period distance tending to
$128h$.

Thus $t$ lies in $B$, in the interior of one piece $J_i$. The
rotated input converges to a point of $D_i$. The error is therefore
**exactly** $e_{i,j}$ eventually on this subsequence. All four
clocks and their short interval belong to the unchanged portion
of this piece, with span less than $\delta_i$. The real alternating
sum there has magnitude at least $16h$, since even its distance
to the period lattice of the joined polygon tends to $128h$.
This contradicts the missing error for that local sequence.

This argument explains the absolute value in (2). Neither a
period nor a common primitive starting point needs to be assigned
to a local arc before joining. The global period is used only to
get a lower bound on the absolute value.

## 5. An exclusion using finite-length arcs

The proof still works with **any closed superset** of $B$ in its
place. Indeed this only weakens (1) and we cut outside the enlarged
set. Here is a consequence that does not use $h$ in its hypotheses.

Let $S$ be a proper closed subset of the clock circle.
Suppose a Jordan curve is locally rectifiable off $S$. Assume that
each component of $S$ has a proper closed interval neighborhood
$I$ on which the arc is a uniform limit of **rectifiable simple arcs containing no
square**, agreeing with the original traversal eventually on each
compact subinterval of $I\setminus S$. Then the closed curve has
a square. In the agreement requirement it suffices that the
approximating lengths be locally uniformly bounded there. If $S$
has empty interior, only point neighborhoods need to be checked.

Indeed, under square exclusion $B\subset S$ because on a rectifiable
piece the absolute chord area is at most half the product of diameter
and length, by centering at an endpoint. Use $S$ in the claim to
obtain a single component of $S$ and take its proposed sequence on
$I$. Approximate each fixed rectifiable arc by simple polygonal arcs
converging uniformly, with primitives converging uniformly as well.

Here are details for this last approximation. Take fine secant
interpolations, perturbed by arbitrarily little into general
position with length increase tending to zero. Split edges at their
finitely many intersections. Erase loops from this finite walk
until it is a simple path between the original endpoints, keeping
the remaining edge order. Each deleted time interval between
successive surviving portions has identical image endpoints on the
interpolating path. These time lengths tend uniformly to zero by
uniform convergence to an embedding and continuity of its inverse.
Run the simple path with pauses over the deleted intervals. It
still converges uniformly. Replacing the nondecreasing traversal
clock by a strictly increasing one arbitrarily close gives the
same convergence without pauses. The lengths stay bounded.
Uniform convergence with bounded lengths implies uniform convergence
of the primitives. Subtract the two integrals, bound the term with
the position difference by uniform error times length, and integrate
the other term by parts, using the length of the limiting arc and
the bounded positions for the endpoint terms.

For each fixed square-free arc, every square on the finer polygons
must collapse uniformly, and its clocks coalesce. Its real alternating
primitive sum tends uniformly to zero by the convergence just proved.
Choose a polygon at stage $j$ with position and primitive errors below
$1/j$ and every square's sum smaller than $1/j$ in magnitude.
At points of $I\setminus S$, local uniform length bounds for the
rectifiable arcs force their shrinking chord areas to vanish. Thus
the polygon sequence satisfies (1) with the enlarged set. But the
zero error is missing from (2) eventually. This proves the exclusion.

## 6. Why the spiral example fails this stronger test

At the tip in [L208](spiralgraft.md), keep only the first $n$
insertions on the flattened arms, reverting every other window to
the flattened path there. Each resulting arc has finite length.
The flattened arms have bounded speeds away from the tip with a
uniform bound up to it, and only finitely many finite-length
insertions remain. The arcs converge uniformly and agree eventually
on every compact subarc off the tip.

They are square-free. The proof in L208 §4 is uniform also for
subsets of the windows. A square would use a retained module
because the unmodified flattened arms contain none. In its protected
ball L72 excludes the square. Outside that ball L208 (2) gives the
same positive relative side bound, and the comparison with the
flattened arms is unchanged since omitting a module only reduces
the error. Choose the insertion scale sufficiently small for this
uniform version in constructing the example.

Consequently a closed curve locally rectifiable away from a closed
set with empty interior cannot be square-free if at every exceptional
clock it has such a local model, up to similarities and retiming.
The general condition in §5 also allows different local models at
accumulation points. L208 itself has a square on
its closure. Its odd local count and unbounded signed areas do not
supply the obstruction of §1.

For an arbitrary square-free arc, existence of the approximations
used in §5 is open here. Nor have we ruled out a whole interval of
marked clocks. These are limitations of the test.
