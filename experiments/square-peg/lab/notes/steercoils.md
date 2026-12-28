# A310 · Which two coils can force a detour?

Status: Proof draft

## 1. The cuts and the model

Here is a sufficient test for steering a tail on a square-free
two-armed patch. The test uses only pairs of coil locations, sizes
and numbers of turns. It is possible to discard many pairs before
trying to route anything. [A311](slidingcuts.md) gives a second
method that works even with densely packed slots on certain models.

Take a simple rectifiable two-arm model, regular $C^1$ off zero, with disjoint
straight slots off zero accumulating only at zero. In each slot put a
rounded [L72](interleaved.md) module as in [A307 §2](bridgeturns.md),
with either handedness, center $c_i$, scale $\mu_i$ and $N_i$
turns. Use slots with half-length between $1.1\mu_i$ and $2\mu_i$
and keep all active parts (off the straight exits) within
$1.01\mu_i$ of the center. The straight exits can be trimmed.
Assume the model and the resulting Jordan patch are square-free.
Only exclusion on the resulting patch is needed here. There
are finitely many slots away from each neighborhood of zero and
$\sum_i\mu_i<\infty$ by disjointness in arclength. No bound on
$N_i$ is required.

Consider a sequence of first hits $a,b$ from outside the closed
disk $D=\overline B(0,r)$ on the two arms, $r\downarrow0$, taken
off the slots. Thus every retained slot is complete. We will
join the ends by a broken line with one interior waypoint. Give the
joint test any whole-loop areas bounded below by $P_*>0$.

To bound the model turning, consider *all* squares with one to
three retained vertices and the others free in $D$. On each arm
take the interval from the cut to the farthest such retained
parameter in traversal order, taking a supremum if necessary.
Include whole slots met and use the corresponding model intervals.
All these intervals shrink to the tip. Indeed by compactness a
positive limiting square would be on the original patch with a
tip vertex. In the collapsed case all retained parameters tend to
the tip by inverse continuity. Enlarging to whole slots preserves
this conclusion. Empty intervals can be ignored.

Let $m$ be the largest scale in those intervals, zero if absent.
Let $H$ be the maximum oscillation of the real tangent lift of
the **model** on either interval, with zero for an empty interval.
Our turning assumption is
$$
                        m^2(1+H)\longrightarrow0 .             \tag{1}
$$
It holds for bounded lifted angles. It also holds if, for example,
all retained vertices are within $Cr$ of zero, the scales there
are $O(r)$ and the model has bounded turn oscillation across the
relevant bands. The condition concerns the background only.
Rectifiability alone gives no such tangent bound.

## 2. A pair with opposite contributions

Use the real lift and signs of [L334](turncalm.md). For each old
vertex on the active part of a coil let $t$ be its depth in
radians as in A307 §2, between zero and $2\pi N_i$. Write
$\sigma_i=\pm1$ for the sign of increasing angular parameter in
the plane, **unchanged** on returning through the coil. Form
$$
 D_i=\sigma_i\sum_{\text{active corners in }i}\epsilon_v t_v,
 \qquad \epsilon_W=\epsilon_Y=1,\quad\epsilon_X=\epsilon_Z=-1.
$$
Thus cancellations inside one coil are taken out first. Suppose
the tail is finite piecewise regular $C^1$ and has length $O(r)$ and bounded lifted tangent oscillation,
with ordinary short turns including at both cuts. This covers the
broken lines used below. Uniformly on new squares,
$$
 T=\sum D_i+O(1+H),\qquad
 2B=\sum\mu_i^2D_i+o(1).                                       \tag{2}
$$
Indeed the depth increments in A307 (2) give the two formulas
on a partial coil. Its translation term is $O(|c_i|\mu_i)$.
A complete module has **zero** net tangent change between its
straight ends. Close the slot by a semicircle on the slot diameter
meeting only the ends. The active disk is strictly inside that
diameter disk. Both the straight and replaced Jordan circuits have
the same orientation, seen at the circular boundary, and the same
end turns. Subtract the two turning theorems. A whole module
changes the model primitive by $O(\mu_i^2)$ since translation
terms agree. These errors sum to $o(1)$ on the shrinking intervals.
The model integrals tend to zero by finite length, and each tail
increment is $O(r^2)$. This proves (2) on a common lift. A square
entirely on such a tail has $B=O(r^2)$ directly.

By [A305 (2)](turncalm.md) any passing square satisfies
$$
 m^2\left|\sum D_i\right|\le o(1)+O(m^2)|B| .                   \tag{3}
$$
Match positive masses $D_i$ against negative masses $-D_j$
until one sign is exhausted. At most three old vertices are
available, so there are at most two nonzero matches $p_{ij}$.
The unmatched contribution to the weighted sum in (2) is
bounded by the left side of (3). Each matched contribution is
$(\mu_i^2-\mu_j^2)p_{ij}$.

In particular, on passing squares with $|B|\ge\eta>0$, once $r$
is small, some **distinct** pair has $D_iD_j<0$ and
$$
 |\mu_i^2-\mu_j^2|\min(|D_i|,|D_j|)\ge\eta/2 .                 \tag{4}
$$
Indeed the sum of the absolute matched contributions is at least
$(2-o(1))|B|-o(1)$. Both net depths in this pair diverge at least
as fast as $\eta/(2m^2)$, and each contains a vertex of depth at
least a third of its net magnitude. Neither unequal sizes alone nor
large unsigned depths suffice.

## 3. Draw only the necessary disks

Choose any threshold $\delta(r)\downarrow0$. Consider pairs of
retained active modules with
$$
        |\mu_i^2-\mu_j^2|\min(N_i,N_j)>\delta(r).              \tag{5}
$$
This is a finite list on each cap. It includes every pair needed
in (4) eventually, since $|D_i|\le6\pi N_i$. For the selected
pair choose a vertex in each with the sign of that coil's net
contribution and depth at least $|D_i|/3$ or $|D_j|/3$ as
appropriate. This is possible by summing the terms of like sign.
For equal handedness these two vertices must be adjacent, and for
opposite handedness they must be opposite. This restriction follows
from the alternating signs, regardless of traversal order.

For old positions $p,q$ use the following list of possible other
corners, keeping just the appropriate row.

| Position of the old pair | Completions |
|---|---|
| Adjacent | $p\pm i(q-p),\ q\pm i(q-p)$ with matching signs |
| Opposite | $(p+q)/2\pm i(q-p)/2$ |

For each listed expression $L(p,q)=u p+v q$, draw the closed disk
$$
   \overline B\big(L(c_i,c_j),\,1.01(|u|\mu_i+|v|\mu_j)\big).
                                                                    \tag{6}
$$
Discard disks missing $D$. One may discard an entire placement
if one of its two disks misses **both** $D$ and the retained
trace. Every new square in (4) has at least one new vertex in a
remaining disk, by linearity and the depth choice. The other
corner need not be old. In particular, discarding all placements
with two possible new corners would lose cases for adjacent pairs.

For an opposite pair the second completion must be old on our
strictly interior routes. The sum of squared moduli of the old
diagonal is at least $2r^2$, and the diagonals have equal sums
of squared moduli. Thus two interior vertices on the other
diagonal are impossible. One can omit a possible new corner's
disk if its opposite disk misses the retained trace.

## 4. Steering

Write the remaining disks as $\overline B(z_l,\rho_l)$. The
following condition suffices along a sequence of cuts,
$$
 \sum_l \rho_l\left(\frac1{|a-z_l|}+
                     \frac1{|b-z_l|}\right)<\frac1{10}.         \tag{7}
$$
A zero denominator fails this test. Use the pool of waypoints
$w\in B(0,r/2)$. For a disk seen from $a$ the forbidden angular
width is at most $2\arcsin(\rho_l/|a-z_l|)\le\pi\rho_l/|a-z_l|$.
All waypoints are within $3r/2$ of $a$, so the area lost is
at most $9\pi r^2\rho_l/(8|a-z_l|)$. Apply the same estimate
from $b$. By (7) the total loss is less than $\pi r^2/4$.
Avoid also the line through $a,b$ and the two endpoint tangent
lines. Then $[a,w]\cup[w,b]$ is simple, strictly inside $D$
except at its ends and misses all the disks. Its length is at
most $3r$ and the short turns are bounded. By (4) no fixed
positive threshold on $|B|$ can survive. These tails are turn-calm.

For example, (7) holds if all the remaining centers stay at
least $cr$ from **both** cuts and the sum of remaining radii is
$o(r)$. This allows the direct segment to run through a forbidden
center. One can also use the actual union of angular intervals
instead of their summed widths.

A second option works regardless of total radius. If one closed
circular arc of $\partial D$ from $a$ to $b$ misses all the
remaining disks, take a slightly smaller concentric copy of that
arc with two short radial links to the cuts. The copied path
avoids all the disks by compactness at this fixed stage. The
radial links have ordinary turns at the cuts since the outgoing
retained directions have nonnegative outward components. Its
length is at most $(2+2\pi)r$ and its lifted tangent oscillation
is bounded. The same proof applies. In particular overlapping
obstacles strictly inside the disk are harmless by this method.

## 5. An overlapping family of disks

Here is a third option. Write $K$ for the number of remaining
disks. Suppose $a,b$ can be joined in $D$ avoiding all these
closed disks and
$$
                      K(r^2+m^2)\longrightarrow0.              \tag{8}
$$
Then turn-calm tails exist even if (7) and the boundary test
both fail. We give the details because mere existence of a path
does not bound its lifted turn.

At a fixed stage slightly enlarge the obstacles, keeping a path
by its compact clearance and choosing radii with transverse
intersections and no triple intersections, including the outer
circle. First remove concentric duplicates, retaining the largest.
Minimize length in $D$ outside the **open** enlarged disks.
There is a polygonal competitor by joining sufficiently close
successive samples of the original path inside the convex disk.
Compactness of bounded-length constant-speed curves and lower
semicontinuity give a shortest path, simple after removing pauses.
It still avoids all original obstacles.

The exposed circular boundary inside $D$ has $O(1+K)$ pieces.
For clarity, each point of a circle outside the other open disks
belongs to its cell of minimum power
$|x-z_l|^2-\widetilde\rho_l^2$, where tildes denote enlarged
radii. After subtracting $|x|^2$ these are affine functions.
The cells are convex polygons, possibly unbounded. Two cells
share at most one edge, and the graph of edge adjacencies of
full-dimensional cells is planar, by connecting cell interiors
through points of the shared edges. This gives $O(1+K)$ edges.
At an exposed meeting of two circles the other powers are positive,
so both cells have interior and the meeting is on a shared edge.
Each such edge gives at most two meetings. Intersections with
$\partial D$ add at most $2K$ more. Split the resulting exposed arcs
further into arcs of angular width at most $\pi/2$.

The shortest path meets each such closed arc in a single interval
or not at all. Between two hits on the arc the subarc itself is
available and minimizes length even outside that one disk alone.
Indeed radial projection onto the circle decreases length, strictly
for a path making a positive excursion away from it (use polar
coordinates on an arclength parametrization). Thus the minimizer
follows the shorter arc between the hits. Between contacts the path
is straight by local chord shortening in the convex outer disk.
It cannot touch $\partial D$ in its interior away from obstacles
for that reason. Nor can it run through an intersection of an
obstacle and $\partial D$. The two transverse constraints leave
an inward wedge of angle less than $\pi$. The same observation
holds at any two-obstacle intersection.

Here is the local shortening at such a wedge. The preceding count
already gives one-sided regular germs (lines or circles). Their
directions pointing away from the join lie in the closed tangent
wedge. If distinct, points at distance $d$ on the two germs can
be joined by a shorter chord for small $d$. For each active
constraint at least one direction points strictly into its
allowed half-plane, so the corresponding endpoint has clearance
of order $d$. Along the chord linear interpolation of the
signed defining function loses at most $O(d^2)t(1-t)$ at fraction
$t$, which that clearance covers. If the two directions coincide,
simplicity leaves only a tangent line and a circular piece along
the same ray. Join points with the same small positive projection
onto that ray. The short normal segment between them stays outside
the circle and the other constraint has strict first-order
clearance by transversality. This last argument excludes reversing
joins at a single smooth obstacle as well.

Consequently the path has $O(1+K)$ line and circular pieces with
ordinary short turns. At its two ends it runs strictly into the disk
viewed from the respective cuts, so the end joins are ordinary too.
Each circular piece of width at most $\pi/2$ has length $O(r)$ by
its chord. Hence the total length is $O((1+K)r)$ and the lifted
turn oscillation is $O(1+K)$. In (2) the tail now costs
$O((1+K)r^2)=o(1)$ in the primitive and $O(1+K)$ in the turn.
Multiplication by $m^2$ in (3) absorbs the latter by (8). The
same necessary pair and disk test proves the assertion.

## 6. What is left

For any sequence satisfying (1), failure of turn-calm tails forces
the retained pairs above **both** to exhaust the waypoint choices
and to hit both boundary arcs with their completion disks at every
late stage. For the waypoint assertion one can ignore the excluded
lines by openness of avoiding a finite union of closed disks.
These are necessary geometric obstructions only. The tests discard
information about the third retained vertex and do not require the
same turn integer throughout a disk.

If (1) fails, a single large depth could be offset in (2) by the
model's own turn. If (7) fails, projections of disjoint modules
can overlap. Disjointness in the arms does not prove that a route
between the cuts exists in this disk complement. [A309](twopivots.md)
shows why a fixed straight choice can genuinely fail even with the
turn test. It still admits tails restoring its model.
