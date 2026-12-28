# A320 · A full turn of hits versus a connected barrier

Status: Proof draft

## 1. What follows from testing every radius?

Use [A319 §2](strandcaps.md) in a module frame. In one gap let
$h_-(t)<h_+(t)$ denote its two radial excesses. Write
$$
      \Psi(t,u)=e^{it}\big(1+(1-u)h_-(t)+u h_+(t)\big),
             \qquad 0\le u\le1 .
$$
For a reflected frame conjugate the formula. On any prescribed
finite interval of intact turns this is an embedded closed
rectangle. Indeed equal directions on distinct visits have
disjoint radial intervals by strict decrease of $f$. On the
interior its two derivatives are independent. The long edges
$u=0,1$ lie on original strands. A radial cap is a segment
$t=\text{constant}$ in this rectangle.

If a single connected set of fourth positions in the rectangle
hits every radial cap, its lifted polar angles cover the interval.
But if just the **union** hits them all, the conclusion for one
connected set does not follow. For example on $[0,1]^2$ take
$$
              [0,.6]\times\{1/3\},\qquad
              [.4,1]\times\{2/3\}.
$$
These two compact sets together hit every vertical segment,
and neither spans. One can pass below the first, go up at the
right, pass back between them and go up at the left. Families of
arbitrarily short horizontal intervals at different heights give
the same problem.

This example can even be read as a test with exact local square
equations. Rescale its first coordinate to one turn, map both
segments by $\Psi$ and put the two arcs at $W$ in place of a
prospective locus of completions. Use horizontal lines for $X,Z$
in the local coordinates of [A308 (1)](lockedpair.md). For $Y$
use the two reflected preimages of the arcs, after the translation
in that formula. Then exactly those points of the two arcs
in this chart occur as fourth positions for the designated
triples. Use sufficiently small offsets in the unit square chart
and take the horizontal pieces long enough to include both
required abscissas. This is a **disconnected local control**.
It imposes neither the turn test nor global square exclusion.
It refutes the inference from projection alone.

## 2. A necessary connected set if there are no turn-calm tails

Allow a short bent cap inside a gap. Here is a version that
keeps actual passing squares, even with more than one cap
point. It does not assume the cap orientations or the partners
can be selected continuously.

Fix any positive integer $M$. Use
$$
        I=[4\pi,4\pi+2\pi M],\qquad Q=I\times[0,1].
$$
Leave slots with $N<M+6$ unchanged. In either gap allow the
$\Psi$ image of a simple polygonal arc in $Q$ joining its two
long edges, transverse at its endpoints in the relative interiors
of those edges, with interior in the open rectangle. Omit
redundant vertices and allow no reversing corner. Follow the
original strands from their exits to those endpoints. They
need not have the same angle. This is simple because the
open rectangle contains no old strand. For each **fixed finite
list** of such choices the length in module units and the
oscillation of all tangent lifts on a shortened module are bounded.
There are finitely many pieces, and each coordinate map is smooth
with nonsingular derivative on its compact parameter rectangle.
The short joins are legitimate by transversality. The constants
can depend on the list and on $M$. These caps therefore give
finite tails exactly as in A319. The estimates of that note
continue to hold, with those constants.

**Claim.** If no turn-calm sequence exists, there is $\eta>0$
such that for every $M$ one can find a sequence of slots of
radii tending to zero with the following property. For **both
gaps of the same slot**, in the coordinates $Q$, there are
finite sets of hits whose Hausdorff limits each contain a compact
connected subset joining the two short edges of $Q$. Every hit
is an interior point of a cap in an actual finite replacement.
Its square passes L247 with $|B|\ge\eta$. Different hits can
come from different replacements. In the absence of the tip
alternative of A319 §5 the witnesses can also be taken with
two deep partners larger than the shortened slot.

## 3. Choosing the slot before choosing the gap

If every positive bound could be attained from below by
arbitrarily small replacements, taking a diagonal sequence
would give turn-calm tails. Thus choose $\eta$ so that every
sufficiently small replacement has a passing square of magnitude
at least $\eta$, using slack in the choice of $\eta$ to allow
a supremum. On an open patch use a fixed period, or a specified
rule for the periods bounded below. On a loop always use the
actual capped period.

Enumerate simple polygonal crossings with rational coordinates
after affinely identifying $Q$ with the unit square, in each gap.
At stage $n$ allow the first $n$ in both lists at every eligible
slot. Choose a size threshold tending to zero, sufficiently small
for this **finite menu**. The cuts can be taken uniformly small
over the menu by A319 §3. The bound in §4 of that note and the
alternative in §5 can be used for every assignment at this stage.
For example, the bounded-depth and cap-turn errors for a fixed
menu go to zero after multiplication by $m^2$ as the threshold
goes to zero. The coefficients of the model logarithm and of
$|B|$ in A319 (2) can be fixed independently of the menu.
All these uniform assertions follow also by applying compactness
to any alleged sequence of offending assignments on the fixed
menu. Choose the thresholds successively before increasing the menu.

For this stage, call a choice at a slot safe if **no** assignment
of the other caps produces a bad square using the interior of
that choice. Bad here means passing with $|B|\ge\eta$. If every
eligible slot had a safe choice, make the first safe choice in
each one. Every square needs a cap point, a contradiction.
So one slot has no safe choice at all. For each of its $2n$
choices take an actual witnessing assignment and one bad square.
Record one of its open cap points on the specified choice. This
argument does not infer that a single assignment of the other
caps works against all $2n$ choices.

In each gap take the finite set of these points in $Q$. Pass
to a subsequence with Hausdorff limits in both compact rectangles.
Each limit meets every enumerated crossing, since each fixed
crossing is compact and is represented at all late stages.

## 4. Crossing the rectangle the other way

A closed subset of the rectangle meeting all the listed
bottom-to-top polygonal arcs contains a continuum from left
to right. Here are details to avoid a path-connectedness
assumption. Subdivide the unit square into an $l$ by $l$ grid.
Mark a cell if its closed square meets the set. Either a chain
of marked cells touching along sides or at corners joins left to
right, or unmarked cells sharing sides join bottom to top.

For the grid alternative, adjoin a fictitious bottom row and
flood all unmarked cells reachable from it across sides. If
the top is not reached, the internal edges separating flooded
from unflooded cells contain an edge walk from the left boundary
to the right boundary. Indeed at interior grid vertices the
number of incident separating edges is even by circular reading
of the two labels. On each vertical side the number of separating
edge ends is odd since the bottom is flooded and the top is not.
There are no ends on the top or bottom. Thus some component
reaches both sides. Across its successive edges the unflooded
cells are marked and touch successively, as required.

A chain of unmarked cells gives an enumerated crossing by
joining centers through side midpoints and using normal end
segments. Take a shortest chain so the arc is simple. This is
impossible. Hence take connected unions of marked cells from
left to right, for $l\to\infty$. A Hausdorff limit of these
compact connected sets stays connected, touches both short
edges and is in the closed set because cell diameters vanish.
This proves the claim. Under $\Psi$ the lifted angular range is
at least $2\pi M$.

## 5. What has to be classified

This gives **connected sets of limiting positions**, not paths
of a fixed triple at a finite stage. They can lie on the limiting
banks. There is no common lap, module index or labeling attached
to the whole set by this argument. If just one cap point is
used, the other three points are old and $W=X+Z-Y$ after
labeling the open point $W$. With a second open point we are
projecting a joint constraint instead. Even the lower bound
on $|B|$ is on the witnesses and need not define a primitive
on a limiting continuum.

Thus to use a classification of single paths here one still
needs to exclude switching between different triples and
interactions of several changed points. Testing many radial
positions alone provides less information than the two continua.
