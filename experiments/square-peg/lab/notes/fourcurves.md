# Four nearby Jordan curves with equal opposite area sums

Status: Proof draft

## 1. The four-curve test

Suppose that a Jordan curve $\Gamma$ contains no square. There
is a neighborhood of its traversal in the uniform topology with
the following property. For **any four Jordan curves** $C_X,C_Z,
C_W,C_Y$ in that neighborhood, with enclosed open areas satisfying
$$
              A_X+A_Z=A_W+A_Y,                               \tag{1}
$$
there are points of the prescribed names on the prescribed curves
such that
$$
     (W,Y)=R_{\pi/2}(X,Z)=(m+iv,m-iv),\qquad
            m=(X+Z)/2,\quad v=(X-Z)/2 .                       \tag{2}
$$
If there is no point common to all four curves, the square has
positive side. As elsewhere, one may retime the traversals before
testing closeness. No graph, regularity or variation assumption
is imposed on the limit or the four curves. There is no bound on
the number of reversals in an annular chart.

For instance, one may prescribe two opposite vertices on
$\Gamma$, one on an inner Jordan curve and the other on an outer
Jordan curve with equal areas between them and $\Gamma$. The
test includes loops that cannot be described by [L221](balancedlevels.md)
as profiles of the chosen angular coordinate. In the special case
where all four curves are just $\Gamma$, (2) allows a common point.

## 2. Preparing a single curve in an annular chart

Normalize $\Gamma$ to area $\pi$ and use the area-preserving chart
$\phi$ of L221. After applying $\phi^{-1}$, a traversal close to
the given one is uniformly close after retiming to $t\mapsto e^{it}$.
Use $z(t,u)=\sqrt{1+2u}\,e^{it}$ and the area form $du\wedge dt$.
We first give a construction in this model for a smooth regular
simple closed curve $\Lambda$ close to the circle as a traversal.
The clock witnessing closeness need not be smooth. Suppose that
in this clock $s$ an angular lift $t$ and the height $u$ satisfy
$$
                  |t(s)-s|\le e,\qquad |u(s)|\le e,
$$
with $e$ small. We will obtain a graph $u=f(t)$ of the same
enclosed area, with $\|f\|_\infty\le C e$, and take it to $\Lambda$
by two rounds of Hamiltonian changes in rectangles. Each round
uses disjoint angular intervals. All heights and angular
displacements of interest tend to zero with $e$.

Take equally spaced cuts with spacing $l=2\pi/N$ comparable
to $\sqrt e$. Near each cut choose two regular angular values
at distances between $l/5$ and $l/4$ to the left and right. Use
the angular interval between them as a strip. The lines at its
ends meet $\Lambda$ transversely in finitely many points by
regularity of the values in a smooth parametrization.

There is one through arc of $\Lambda$ in the strip. Indeed, in a
local lift every visit to an angle $t$ occurs within $e$ of clock
$t$. All visits to the left line precede all visits to the right
line in that portion of the traversal. From the last visit on the
left to the first on the right the arc stays in the strip. Every
other component of the trace in the strip returns to the same
line, hence stays within $2e$ of that line in angle. Lifts here
and below are chosen on the portion tracking this strip, including
when it crosses clock zero.

On the through arc take its **first** contact with a regular
angular line between $l/9$ and $l/8$ left of the cut, and its
**last** contact with one at such a distance to the right.
Replace the arc between these contacts by a graph staying in
$|u|\le 2e$ and equal to $u=0$ for distances at most $l/12$
from the cut. It can agree with the old arc in tiny windows
at its two ends since the crossings go forward there. Join to
zero by smooth cutoffs. Earlier points of the retained through
arc are strictly to the left of the first line and later ones
strictly to the right of the second line. The return components
miss the entire replacement. This proves simplicity even with
many returns elsewhere.

Restore the signed area in the strip by a graph bump between
angular distances $l/24$ and $l/12$ on one side of the cut.
The two through arcs before this correction each cut the strip
into two parts. The area change has magnitude at most $4el$
since their sides can differ only in $|u|\le 2e$. A fixed scaled
bump therefore needs amplitude only $O(e)$. We still have a
horizontal segment around the cut. Make the replacements in
every strip to obtain a curve $\Lambda'$.

These edits of the through arcs can be realized by Hamiltonian
isotopies in the strips. Take a rectangle of height range
$(-K e,K e)$ with $K$ sufficiently large to contain all edited
arcs. Cut off the pockets bounded by the return components and
the vertical sides, retaining the disk with the through arc.
For nested pockets use just the outermost ones. Its interior
contains both through arcs except for their common endpoints.
The two arcs agree near the boundary and partition the disk
into parts of equal corresponding areas. The relative area
matching of [L223 §4](localenergy.md) gives an area-preserving
map supported in this open disk, carrying one arc to the other.
One may round the boundary away from the endpoints. To obtain
a Hamiltonian isotopy supported there, identify the rounded
disk with a round disk of the same area by smooth disk extension
and Moser's argument. In the latter argument a primitive of the
area difference can be made tangentially zero on the boundary
by subtracting an exact form, since its boundary integral is
zero. In round coordinates use the shrinking conjugation of
L223 §4 toward a point away from the arc. This also realizes
the reverse change by a Hamiltonian isotopy. No other part of
the curve is changed.

Between consecutive cuts $\Lambda'$ has one arc with horizontal
ends. Make a graph with these same ends whose signed integral
$\int u\,dt$ equals that on the arc. The latter is $O(el)$
by closing along the sides and the lower edge of the rectangle,
using that the simple through arc stays within $O(e)$ of zero.
A single interior bump of amplitude $O(e)$ realizes the integral.
These graphs together give $f$, and their common enclosed area
with $\Lambda'$ is the original area. By the same relative area
matching in the rectangles between cuts, the graph can be taken
to $\Lambda'$. Enlarge the fixed vertical constant $K$ if needed.
This and the reverse strip changes give the promised two rounds.
All isotopies used within one round have supports compactly inside
their respective rectangles.

## 3. Cost on the product

Take four smooth model curves as in §2, with the same error bound
$e$, satisfying (1). Their four graphs have the same area balance.
Use the starting level $b$ of [L221 §2](balancedlevels.md), half
the common mean of the two sums of profiles. For each ordered
pair $X,Z$ and $W,Y$ that lemma gives a Hamiltonian of integrated
oscillation $O(e)$ carrying the product of level circles to a torus
of heights $O(e)$, preserving the two angles. For initial angular
separation less than $\pi/4$ the resulting points lie on the
prescribed pair of graphs.

For each factor in turn perform the two rounds of §2. Extend each
planar Hamiltonian by multiplying by a compact cutoff in the
other factor equal to one on a neighborhood of $|u|\le 1/8$.
Thus the intended maps on the torus act on just one factor.
Throughout the procedure the two heights of the torus are bounded
by $M e$ for a fixed $M$ larger than the initial height constant
and the rectangle constant $K$. Indeed a point in a rectangle
stays in it and other points of that factor are fixed. The total
angular change on each factor is $O(l)$ because the rectangles
have disjoint angular intervals within each round.

We need a cost bound even for arbitrarily complicated area
matching. Consider one extended rectangle map $\psi$ and the
**current** torus $P$ immediately before using it. The support
of $\psi$ lies in the product of that rectangle with a fixed
compact set in the other factor. Move this product off $P$ by
a Hamiltonian map $\chi$ translating the first indicated height
by $4Me$. In a local angular lift use
$$
                      -4Me(t-t_0)
$$
with $t_0$ the center of the interval. Multiply by cutoffs equal
to one on a neighborhood of the swept product and supported
in an angular interval of width $O(l)$, a compact height interval
in the chart and a compact set of the other factor. This costs
$O(el)$. The translated rectangle has height strictly above $Me$.
By the commutator argument of [L223 §1](localenergy.md),
$$
                  \psi\chi\psi^{-1}\chi^{-1}
$$
agrees with $\psi$ on $P$ and has Hofer norm at most
$2\|\chi\|_{\rm Hofer}$. Perform this substitution at each step.
The estimates on $P$ concern the intermediate images after
each full commutator, where there is exact agreement. Since there
are $O(1/l)$ rectangles, the entire cost is $O(e)$ for each
product, with no constant depending on the number of turns.

## 4. Intersections and passage to rough tests

Use smooth Hamiltonian approximations $\phi_n$ of $\phi$ as in
L221. Conjugate the product maps of §3 by $\phi_n\times\phi_n$,
starting on the product of two copies of $\phi_n(\{u=b\})$.
The comparison in L221 §3 gives an intersection of the second
torus with the quarter turn of the first for all sufficiently
small $e$ and large $n$. Indeed along any sequence $e\to0$ and
$n\to\infty$ the base curves converge as traversals to $\Gamma$
and the two norms tend to zero. For a clockwise convention of
the quarter turn, exchange the two input factors, including
their prescribed curves.

All these intersections must use initial angular separations
less than $\pi/4$ in **both** pairs, after reducing the error
threshold and increasing the index threshold if needed.
Otherwise along such a sequence take limits of the four initial
angles. All final heights go to zero, and all angular changes go
to zero, even outside the band, by §3. The four limiting points
on $\Gamma$ satisfy (2), hence agree. Injectivity forces agreement
of the four limiting angles, a contradiction. In particular the
two uniform thresholds can be chosen independently of the
geometry of the smooth model tests.

Now fix the four smooth model curves within this error threshold.
On the indicated band the final points before applying $\phi_n$
belong to the desired model curves by construction. Taking
$n\to\infty$ and using compactness gives (2) on their images
under $\phi$.

Finally take the four actual test curves in §1 and pull back
by $\phi^{-1}$. By uniform continuity these model curves can be
assumed to satisfy the clock and height bounds with strict slack.
Their enclosed open areas are unchanged. For each model curve
take a Riemann map of the disk onto its bounded component. Its
continuous extension is a homeomorphism of the closed disk onto
the closure by Carathéodory's theorem. The images of concentric
circles of radii tending up to one are smooth regular Jordan
curves converging uniformly as traversals after retiming. The
enclosed areas tend to the open area by increasing exhaustion,
even if the boundary has positive area. Dilate each approximant
about zero by the square root of the ratio of target to current
area. These factors tend to one, give (1) exactly and preserve
the required closeness for all late approximants. Apply the
smooth model result and pass to the limit once more. This proves
§1. The argument gives no uniform lower bound on the side as
the four test curves converge to $\Gamma$.
