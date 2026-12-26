# Both sides near one component of the nongraph set

Status: Proof draft

## 1. Localization

Call an open clock interval a graph patch if its trace in some
orthogonal coordinates is a graph of a continuous function, traversed
monotonically in the horizontal coordinate. Let $S$ be the complement
of the union of all graph patches. Use $T$ from [L213](completiongate.md),
the set of missing fourth corners of positive squares with three
vertices on the original trace.

**Claim.** Suppose a square-free Jordan curve $\Gamma$ has at least
one graph patch. Then there is one component $K$ of $S$ such that
in **every open neighborhood** of $\gamma(K)$ in the plane, on
**each** side of $\Gamma$, there is a nonempty connected subset of
$T$ contained in that neighborhood and that open side, with distance
zero from $\Gamma$.

If $S$ has empty interior, this singles out one point. There need
not be a single connected set that works in every neighborhood.
If the curve is smooth and regular away from finitely many points,
the conclusion improves. At one of those points $p$, on each side
there is a connected set of missing vertices with $p$ in its closure.
Indeed in a small closed neighborhood of just one exceptional point,
the only possible boundary accumulation of $T$ is there by the
double-cone argument of L213 §6.

The three vertices for these missing corners are local too. When
missing corners converge to a boundary point, every choice of their
three old vertices converges to that same point. Otherwise compactness
would give a positive square on $\Gamma$.

The main point is the order of the quantifiers. We allow an attempt
to avoid the missing corners to use the **inside** near some
components and the **outside** near others. The two sides cannot
be assigned independently if every component would thereby be
avoided.

## 2. A model for finitely many alternating regions

Use the normalization to area $\pi$ of L213. Consider two smooth
regular Jordan curves $C,D$ enclosing this area which meet
transversely at $2m>0$ crossings. Assume the crossings occur in
the same cyclic order and the two curves bound a common central
region and $2m$ disjoint open regions between successive crossings,
alternately added to and removed from the interior of $C$ to get
the interior of $D$. In particular each of these regions is a
disk between two arcs, and there is a common exterior. Here $m$
is fixed. Write $\ell_i$ for their signed areas with additions
positive. Then $\sum_i\ell_i=0$. Suppose
$$
                           L=\sum_i|\ell_i|\to0.
$$
There is a compactly supported Hamiltonian sending $C$ to $D$
of oscillation $O(L)$, whose induced primitive differs from
that of $C$ by $O(L)$ modulo $\pi$ at **all** crossings. These
bounds may be taken uniformly as long as $m$ is fixed.

To see this, use coordinates $(\theta,u)$ with $u=(r^2-1)/2$ on
a model annulus about the unit circle. The area form is
$du\wedge d\theta$. Choose the $2m$ crossing angles equally spaced.
Use graphs $u=0$ and $u=b(\theta)$ where $b$ has successive
signed integrals $\ell_i$ and simple zeros at those angles, with
$\|b\|_\infty=O_m(L)$. Indeed begin with a suitably signed sine of
frequency $m$ of so small a positive amplitude that all its absolute
integrals are less than the prescribed ones. Fill out each integral
by an interior bump of the required sign.

The smooth area-preserving matching of L213 §2 works for these
graphs as well. The cyclic order, crossing signs and prescribed
faces give the matching of vertices, strips and complementary
disks, with the exterior treated by the outer annulus. The central
face has area $\pi-\sum_{\ell_i<0}|\ell_i|$ on both drawings.
The bounded face boundaries again generate all graph cycles, so
the same relative area correction applies.

Before applying that matching, move the circle radially by the flow
$u\mapsto u+t b(\theta)$ near $u=0$. It is generated, up to the
Hamiltonian sign convention, by a periodic antiderivative of $b$
times a cutoff equal to one on a fixed smaller annulus. The zero
mean guarantees periodicity, and the absolute Hamiltonian can be
taken at most $L$. For small $L$ the whole motion of the circle
is in the smaller annulus. Each crossing remains fixed throughout.
After conjugation by the area-preserving matching, the crossings
are still fixed. The lift increment there is just the signed
Hamiltonian integral, of magnitude at most $L$. This gives the
assertions, including after extension to the first product factor
using the cutoff of L213 §3.

Consequently the positive-phase contradiction in L213 §5 applies
to this many-crossing model too. More explicitly, if $C_j$ are
smooth approximations converging as traversals to $\Gamma$ of
area $\pi$, and $D_j$ are partners as above with $L_j\to0$,
there must be intersections
$$
             (Q,S')\in D_j\times C_j,\qquad
             (Q,S')=R_{\pi/2}(P,R),\quad P,R\in C_j
$$
whose alternating primitive sums, using the transported primitive
on $D_j$, stay away from zero modulo $\pi$. Here $S'$ denotes a
corner, distinct in notation from the closed set of clocks.

## 3. Failure near one component gives passages on one side

The case $S=\varnothing$ already has a square by local monotonicity,
for example [Asano and Ike, Corollary 1.5](https://arxiv.org/pdf/2412.21057v5).
Suppose the claim fails. For every component of $S$ choose a
neighborhood and one side where no connected set as in §1 exists.
Make finitely many cuts outside $S$ so every piece meeting $S$
is inside one of the chosen neighborhoods, as in L212 §3. Around
each cut reserve a disjoint small interval contained in a graph
patch. Subdivide the remaining compact pieces missing $S$ further
if necessary so that they can be treated by finitely many graph
patches. More explicitly, the components of $S$ can be covered
by finitely many open intervals with closure in the chosen
neighborhoods and ends off $S$. Cut at all ends. In the gaps
between pieces meeting $S$, a finite subdivision subordinate to
graph charts is possible by compactness. Center the transitions
between successive charts inside their overlaps.

Shorten each piece meeting $S$ at both ends within the adjacent
reserved graph strips. This leaves disjoint closed intervals
covering $S$ in their interiors and gaps covered by graph charts.
For each interval take a narrow collar rectangle on its selected
side, contained in the chosen neighborhood. All these rectangles can be made disjoint
since their base arcs are disjoint compact sets. The two ends
of each rectangle use straight transverse segments from the
respective graph charts as in L213 §8. A common narrow annular
collar respecting finitely many disjoint graph strips can be
made by the same disk extension construction as in L213 §6,
drawing disjoint crosscuts close to the intervening boundary
arcs. Use collars on both sides.

In each such rectangle there are paths clear of $T$ joining
the two end segments in arbitrarily thin strips of positive
depth. Otherwise the grid argument of L213 §6 gives a fixed
positive upper depth and compact connected crossings in $T$
from that depth to every sufficiently small positive lower
depth. This would give a connected subset **off** the trace
approaching it. For detail, take levels $r_n$ decreasing to zero
with $r_1$ below the fixed upper level. Within each crossing down
to $r_n$ choose nested subcontinua crossing down to $r_k$ for
$k=n-1,\ldots,1$. Indeed if no component of the continuum within the higher band
met both levels, the two closed level sets would admit a clopen
separation there. This follows from equality of components and
quasi-components for compact Hausdorff spaces and finite subcovers.
Attaching the lower portion to the part containing the lower level
would then disconnect the original continuum.
Pass to diagonal Hausdorff limits at every fixed $k$. The limits
are nested, remain in $T$ by positive distance from $\Gamma$,
and cross the corresponding bands. Their increasing union is
connected and has distance zero from $\Gamma$, a contradiction.

Take simple smooth crosscuts missing $T$ in these strips as in
L213 §8. Their depths tend to zero. The two end segments of a
single crosscut need not use parallel coordinates.

## 4. Connecting and balancing the passages

The gaps along the original curve between the chosen rectangles
are compact arcs covered by graph charts. Subdivide each into
finitely many pieces, each extending slightly at both ends within
one chart, using at the very ends the charts of the end segments
of the rectangles. We construct one smooth test curve $D_j$ by
connecting all the crosscuts.

Start and end each gap on the sides dictated by the two crosscuts.
Prescribe a side at each internal subdivision point. On each
graph piece switch sides once if its two prescribed signs differ
and twice otherwise. Put the switches at fixed interior abscissas.
Use the construction of L213 §8 in each piece, with small offsets,
vertical segments through the switches and smooth roundings clear
of the trace. At a crosscut end match its level and horizontal
tangent in its own chart. All the graph errors tend uniformly to
zero and the new arcs are monotone in their own abscissas, with
vertical segments allowed. Each piece has a crossing and contains
subintervals on both sides for balancing. The number of switches
is fixed and even since the construction is cyclic.

Here are details at an internal subdivision point where the two
charts may differ. The two pieces approach the same boundary
point and are on the same prescribed side there. If the incoming
and outgoing pieces meet near the join, trim at the earliest
intersection on the first as in L212 §3. Otherwise join the
endpoints in a shrinking neighborhood **on that side**. In one
local chart where the original arc is a graph, this takes at most
three segments. Move both endpoints vertically to a common height
strictly beyond the graph over their short horizontal interval,
then connect horizontally. The height can tend to the height of
the subdivision point by continuity. Trim this path to its last
contact with the first piece before its first contact with the
second. All trimming takes place in shrinking windows by the
injectivity argument of L212 §3. Smooth the joins away from the
trace. The preliminary arcs and connectors may be made transverse
to each other here by small generic perturbations before trimming,
staying on the open side and changing their primitive increments
by arbitrarily little. For instance use translations on smaller
join windows with a smooth cutoff inside the shrinking clear
portion of each approximating arc. Take amplitudes small enough
at each stage to preserve simplicity, with total variation of the
added displacement tending to zero. This is possible by using
cutoffs with bounded variation and making the translations
arbitrarily small before trimming. There are finitely many joins, and they
remain separated from the switch points. Graph strips at the
rectangle ends keep these modifications clear of the crosscuts.

The result is simple for late stages by the same separation and
trimming argument. It goes once around the annulus. Relative to
the original curve the regions between successive crossings are
disks on alternating sides. To check this, each intervening arc
lies in the collar strip over its own boundary interval, allowing
small extra margins at the ends. The strip omits an open interval
of clocks because the switches are fixed and distinct. The arc
and that boundary interval form a simple loop bounding a disk in
the strip. Adjacent disks lie on opposite sides and nonadjacent
ones on the same side are disjoint, by the disjoint boundary
intervals and the disjoint crosscuts. All disks lie in shrinking
collars and have total area tending to zero by nullity. If there
is an area imbalance, enlarge one graph offset of the deficient
sign by a bump on a fixed interior subinterval away from all joins
and switches. Its integral corrects the imbalance exactly and its
amplitude tends to zero. This gives $D_j$ of area $\pi$.

Two features of each connecting piece will be used. Every point
on it can be reached from one of the fixed crossings along a
single graph piece, possibly followed by a portion of a short
join. On these paths the primitive increments converge, whenever
the terminal point converges on that piece, to the corresponding
graph increments by L213 §8. A short join contributes $o(1)$,
since it uses at most three short segments and roundings with
vanishing length. Trimmed arcs approaching the join give the same
graph endpoint as the join itself.

## 5. Preserving several graph charts at once

For fixed $D_j$ approximate the original traversal by smooth
Jordan curves $C_{j,n}$ with the same areas. In the compact
graph pieces use slightly enlarged graph intervals for control
of the primitives, including at subdivision points. To preserve
all those projections at once, convolve the traversal in its
common clock with a smooth nonnegative compactly supported
mollifier positive in the interior of its support. Orient each
horizontal coordinate to increase. On a slightly smaller chart
its derivative after mollification is strictly positive, since
the distributional derivative of the original projection is a
positive measure charging every open interval there. Uniform
convergence and local monotonicity give embedding on these
compact pieces together. In detail, any putative repeated
positions would have clocks converging to the same point by
injectivity, hence eventually in one monotone chart.

Complete this choice by polygonal approximations on the remaining
intervals, joining and smoothing a little beyond the needed
charts as in L213 §4. Adjust the area by a graph bump on a spare
interval away from switches, joins and chart transitions, using
only the one required graph chart there. Choose the chart margins
small enough beforehand to leave this interval outside every
other prescribed chart. The
change in primitive on any portion of the bump tends uniformly
to zero by the graph formula. At each fixed switch there is just
one transverse crossing with the straight vertical part of $D_j$
for large $n$. Its position tends to the original switch. No other
crossings occur for fixed $j$ by compact separation away from
these neighborhoods. The face pattern in §2 is preserved since
both curves cross in the same cyclic order as before, with the
same side choices and with all intervening disks avoiding a fixed
point in the central region. Their areas tend to the corresponding
areas before approximation by convergence of winding numbers off
the null traces.

As in L213 §8, for fixed $j$ there are no intersections of the
rotated product with $D_j\times C_{j,n}$ having first output $Q$
on any of the long crosscuts once $n$ is large. Choose $n(j)$
large enough for this exclusion, and for the traversal, crossing
position and face area errors to be below $1/j$. Require also
that the approximating graph increments on the finitely many
compact charts have uniform error below $1/j$, which is possible
by the formula in L213 §8 and continuity of the original graphs.

The products for $C_j=C_{j,n(j)}$ and $D_j$ satisfy §2 with
$L_j\to0$. The selected intersections have $Q$ on a connecting
piece. Pass to a subsequence fixing that piece and its reference
crossing from §4. Since all four points tend to the original
trace in distance, every subsequential limit is diagonal by
square exclusion. We may suppose the common limit is on the
fixed compact graph piece. Measure the four increments from the
corresponding crossing of $C_j$ with $D_j$. For the three points
on $C_j$ use the slightly enlarged graph chart there. For the
point on $D_j$ use §4. All four increments converge to the same
graph increment modulo $\pi$. The lifted constants at the
crossing agree up to $O(L_j)$ by §2. Thus the alternating sum
tends to zero modulo $\pi$, contradicting §2.

This proves the simultaneous claim. The argument can still leave
a whole connected interval of nongraph points as $K$. When
$K$ is a point it does not exclude both connected sets of missing
vertices near that point. No square is inferred from proximity
of two such sets.
