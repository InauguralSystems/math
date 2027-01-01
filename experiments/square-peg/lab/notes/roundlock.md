# A334 · Keeping a fourth round coil on one side

Status: Proof draft

## 1. What survives

In [A331 §1](roundtails.md) a connected square-free tip can contain
the matched groups of [A325 §1](balancedcaps.md). This happens even
with equal radii in each group, a common hand and exactly parallel
positive exits. The corresponding offset square is the constant
tuple $(1,1,1,1)$. The limiting squares have translation as their
only infinitesimal motion. In particular all four edge angles line
up. The step from alignment to an old square in
[A329](alignedexits.md) needs a restriction on the profiles.

The construction combines the displacement in
[A308](lockedpair.md) with the connected model of
[A313](straighttest.md). The direct construction allows a free
terminal angle on one coil, within $o(1)$ of $2\pi N$. Section 7
gives exact $2\pi N$ with the graph roundings of A331. We can
choose the perturbations after specifying **any** finite number
of turns. We need no uniform positive lower bound on their sizes.

## 2. A gap for a fixed number of turns

Take $N\ge 10$. Write $M$ for the smoothed [L72](interleaved.md)
line of [A301 §4](twincoils.md) with this $N$, including the
straight rays. Use the embedded regular smooth line obtained by
rounding the four corners in graph charts. Choose these so small
that the charts have diameter below $1/N$, that the intact turns
of A301 are preserved, and that the active part is in the disk
of radius $1.001$. We recall two properties. The line is closed
as a subset of the plane and has no positive square.

Use complex coordinates and the counterclockwise order $X,Y,Z,W$.
On the part of $M$ in the closed disk of radius 50 consider triples
$p,q,r$ satisfying
$$
                 r-q=i(q-p),\qquad p\ne q .
$$
The set of completions $p+r-q$ is compact. Indeed the only possible
loss of closedness of the triples is collapse to a common point.
In a neighborhood of any such point all secants of the line lie
in a narrow double cone about one tangent. Two perpendicular
nonzero secants there are impossible. This uses the actual rounded
line at **fixed** $N$.

The completion set misses $M$ by square exclusion. Choose $d_N>0$
less than their distance, taking $d_N=1$ for an empty set. Suppose
$M'$ is disjoint from $M$ and every point of $M'$ is within $d_N$
of $M$. Then no such triple completes on $M'$. A constant triple
cannot complete there either. These two cases exhaust the square
equations in offsets, since subtracting a reference square
preserves those linear equations.

## 3. The displaced line is another round coil

Orient $M$ from left to right, following $U$ forward, the terminal
segment $J$ inward and $V$ backward. We construct $M'$ by a smooth
ambient deformation whose velocity at zero has **strictly positive
left normal component** along $M$. Use a small positive parameter
$\epsilon$. The old slot is centered at zero and the new one at
$i\epsilon$. In particular the new line has straight rays at
height $\epsilon$.

Here are details ensuring polar profiles, even at the terminal
segment. Deform the unrounded and rounded lines by the same map.
Write $x,y$ for plane coordinates.

* At each outer bend translate by $\epsilon(1+i)$. Along the
  exterior rays taper the horizontal component to zero, keeping
  the vertical translation. These displacements are strictly
  leftward in the oriented normal sense. The oriented tangents
  at the two mouths turn between near downward and rightward.
* On a neighborhood of the whole terminal segment, put
  $$
     x'=x+\epsilon\sigma(x),\qquad
     y'=y+\epsilon-2\epsilon x' .
  $$
  Take $\sigma=-1$ near the outer end on $U$, $\sigma=1$ near
  the inner end on $V$, and interpolate smoothly in $[-1,1]$.
  Its derivative can depend on $N$. The initial vertical velocity
  $1-2x$ is negative along $J$, which runs to the left. At the
  outer bend the tangent runs from nearly upward to leftward,
  and at the inner bend from leftward to nearly downward. The
  respective horizontal velocities $-1,1$ therefore give strict
  positive left normal components through the bends too.
* Take the four roundings small enough for these open inequalities.
  This is possible by the tangent control of the graph smoothings
  in A301 §4. In a shrinking chart the tangent directions are in
  the smaller sector between the two incident directions up to
  a vanishing error. The prescribed neighborhoods can be disjoint
  from all other turns at fixed $N$.

On the remaining smooth arcs take the left unit normal for the
initial velocity, blending in short overlap intervals by convex
combinations with the prescribed fields. Extend smoothly to thin
neighborhoods and cut off away from the line. Equivalently use
a smooth partition of unity on these neighborhoods, retaining
the displayed maps near all joins and along $J$, and vertical
translation outside a large disk. For fixed $N$ this gives a
smooth map differing from the identity by $O_N(\epsilon)$ in
$C^1$, a diffeomorphism for sufficiently small $\epsilon$ by the
Lipschitz bound on the difference from identity. On a compact
core of the rounded line use a tubular neighborhood, enlarged
past both ends of the core. The signed normal coordinate of the
image has strictly positive derivative at zero uniformly there.
On the far rays it is just $\epsilon$. Consequently $M'$ and
$M$ are disjoint. Shrink $\epsilon$ also to make the displacement
less than $d_N$.

The displaced rounded line is itself square-free for small
$\epsilon$. Otherwise as $\epsilon\downarrow0$ two or more
vertices of a square would stay on the bounded part, since the
rays are collinear. The other vertices are then bounded too.
A positive limit is excluded on $M$ and collapse is excluded
by the same secant cones as in §2, now using $C^1$ convergence.

Read the displaced **unrounded** line in the frame centered at
$i\epsilon$, with the same axes and unit radius. The mouths are
on the negative and positive real rays. In this frame the image
of $J$ is on $y=-2\epsilon x$ with $x>0$ and is traversed inward.
Hence the common terminal angle is exactly
$$
                  T'=2\pi N-\arctan(2\epsilon).
$$
On each old leg in increasing angular time, the new lifted angle
is a $C^1$ perturbation of the identity. Its derivative stays
positive. Thus the images are polar graphs on $[\pi,T']$ and
$[0,T']$. Their heights $u,v$ are $C^1$ close to $f(t)$ and
$f(t+2)$ there, where $f(t)=\exp(-100e^t)$. At fixed $N$ the
old heights, their negative derivatives and the two interleaving
differences on their compact domains have strictly positive
minima. All these inequalities persist. We may require, for
instance,
$$
      |u(t)-f(t)|\le f(t)^3,\qquad
      |v(t)-f(t+2)|\le f(t+2)^3
$$
on the respective domains, and $\epsilon<1/N$. This gives the
uniform decay required in A331. The graph charts are preserved
by sufficiently small $C^1$ perturbations, with diameters below
$2/N$. The active parts stay inside radius $1.01$ in their own
frames. We have produced a choice $\epsilon_N>0$ and a line $M'$
for each $N$.

The change of terminal angle matters in this construction. At
the mouths the displaced line travels above the original straight
exits. On the terminal connector it travels below the original
connector. The two segments could not have these displacements
under a single vertical translation. Section 7 changes the terminal
roundings to handle the exact angle.

## 4. Connecting the four copies

Use a unit piece as in [A313 §4](straighttest.md). Take $\delta$
small and $0<\mu\le\delta^3$. Start vertically upward on
$x=-\delta$, turn right at height zero, turn upward at
$x=1+\delta$, and turn left at height one. Travel along the
top with height at abscissa $v$ given by
$$
              1+\eta(v)\mu\epsilon_N ,
$$
where $\eta$ is a smooth step from one on $v\le1/3$ to zero on
$v\ge2/3$. At $x=-\delta$ continue vertically upward. Use the
A313 roundings of the four right angles on scale $\delta^2/10$.
These convex or concave graphs stay on the side of each horizontal
support containing its incident vertical segment.

This is the bare model. For the decoration use the reference
square $0,1,1+i,i$. Install the following lines locally at
these four points, in order, by adding the indicated offsets
to the reference points,
$$
                 \mu M,\quad\mu M,\quad\mu M,\quad\mu M'.
$$
Keep each slot out to horizontal distance $1.5\mu$. Its center
is the respective reference point except for the last, where
the center is $i+i\mu\epsilon_N$. Each module matches the model
on the straight ends. All slots are well clear of the bends.
The arcs are simple by disjoint local supports and simplicity
of the lines with their straight rays.

For sufficiently small fixed $\delta$ every square must use the
four neighborhoods of radius $1/10$ about the reference points,
one vertex in each. The same localization holds on the bare model
including the limiting piece $\mu=0$. Here is the application of
A313 §4. As $\delta\to0$ a square has bounded width and hence
bounded height, and some vertex off the common vertical exit line.
A positive limit on the three sides with the two vertical exits
can only be the unit square. A single vertex strictly beyond an
exit would have both incident edges pointing into the same open
quadrant unless another vertex lay on that supporting vertical
line. Two on that line give axis alignment, with no matching
vertex across from the one beyond the exit. On the three sides
some two share a supporting line, again giving axis alignment.

A collapsing square away from a limiting corner is excluded by
secant cones. Near a corner, at side comparable to $\delta$ or
larger, moving active points to their slot centers costs
$O(\mu)$, negligible compared with the side. The horizontal
graph alone has slope $O(\delta)$ and the vertical alone is
impossible. Thus one must see the bend or both groups. Scaling
about the actual bend by the side gives two perpendicular rays,
which cannot support a square. Two points on each would give
neither parallel sides nor diagonals intersecting internally.
At side $o(\delta)$ a square near a bend involving the rounding
or both groups lies in its convex or concave graph chart, excluded
as in A313 §4. Otherwise it is confined to one branch. Near a
module the branch here is exactly its line with straight rays,
already square-free. These arguments are uniform in $N$.

In the four neighborhoods write the offsets from the reference
points, divided by $\mu$, as $x+ia,y+ib,z+id,w+ie$. The square
equations give
$$
         x=y+b-d,\quad z=y+a-b,\quad w=y+a-d,\quad e=a+d-b .
$$
Off each active part the respective inequalities are
$$
               a\le0,\qquad b\ge0,\qquad d\le0,\qquad
               e\ge\epsilon_N .
$$
This immediately excludes squares on the bare model. In the
decoration at least one vertex must be active. In all cases
$a,d,-b,-e\le 2$, since active heights have absolute value
below two. Their sum is zero, so all four heights have absolute
value at most six. One active abscissa has absolute value at
most two, and all pairwise differences of abscissas have
absolute value at most twelve by the equations. Thus all four
offsets lie in the disk of radius 50, even though the connecting
pieces can be arbitrarily long in slot units. They are far from
the rounded corners and the varying part of the top. The first
three offsets therefore lie on $M$, the fourth on $M'$. Section 2
excludes this last possibility.

## 5. A single tip and its limits

Use vertical arms from zero up and down to heights $1,-1$. On
**both** arms take
$$
 r_j=2^{-j},\quad \lambda_j=r_j/100,\quad
 \mu_j=\delta^3/(1+j),\quad \tau_j=\lambda_j\mu_j,\quad
 N_j=10+\lceil j/\tau_j^2\rceil,\qquad j\ge1 .
$$
Use the unit piece of §4 from height $-1$ to height $2$, with
$\mu=\mu_j$, $N=N_j$. Scale it by $\lambda_j$ and send
$(-\delta,1/2)$ to $(0,\pm r_j)$, replacing the corresponding
vertical interval. Joins are straight. This gives a finite-length
model by the summable length bound $O(\lambda_j)$ on each bare
piece. Both the model and the decorated arc are simple, continuous
at the tip and regular smooth off it.

A square using two or more pieces has horizontal span at most
$2\lambda_j$ for the largest scale used, but vertical span
at least $r_j/2-4\lambda_j$. This is impossible. A square using
just one piece and points elsewhere on the vertical line was
already tested with its infinite exits. In particular none can
occur through zero. Every piece can independently be bare or
decorated. Cutting the arms at heights $\pm 3r_j/4$ and using
the bare model between them gives shrinking finite-length tails
without a single new square.

The slot radii are $\tau_j$ at outward model arclengths comparable
to $r_j$. Hence the radii are little-oh of the parameters and
comparable on comparable bands, since only bounded index differences
occur there. The four slots in either piece at stage $j$ have
common radius, common hand, positive exits to the right and centers
within $\epsilon_{N_j}\tau_j=o(\tau_j)$ of a square of side
$\lambda_j$. The lap counts diverge and the chart diameters in
slot units tend to zero.

As in A313 §5, for rescalings by $1/r$ choose $j$ with
$1\le r_j/r<2$ and pass to a limit of this ratio. Each piece
$j+k$ at fixed integer $k$ limits to a rescaled $\mu=0$ piece.
There is $C^1$ convergence in arclength on compact positive
bands. Indeed the unit pieces converge in $C^1$ with straight
joins and fixed corner roundings up to translation. The scaled
arclength positions of the joins converge by summing finitely
many pieces from the tip side with a uniformly geometrically
small remainder. Only boundedly many pieces meet each such band.
The two limit arms are simple and disjoint except at zero, with
the same separation of pieces. The span bound and localization
apply again, so no positive limiting square contains zero.

At any positive limiting square work in unit piece coordinates.
The four height inequalities of §4 now have zero right sides,
using unscaled offsets and $\mu=0$. Equality is necessary in
all four. Thus all tangents are horizontal, including at any
endpoint of a flat part, and $x=y=z=w$. This gives an interval
of translations. The linearized equations in local abscissas
have kernel precisely the common translation, so fixing any
one corner kills the motion. The local degree of each isolated
**group** of these squares is zero by lifting the top near $W$
as in §4, or directly by [A312](limitdegree.md).

## 6. Isolated version

One can instead have just one limiting square per piece. Use
the isolated top of A313 §4, widening its flat window. Add
$\eta(v) f_\delta(v)\chi(v/\mu)$ to the top height in §4.
Here $f_\delta$ is smooth, equals $v^2$ on $|v|\le\delta/4$,
equals $\delta^2$ on $|v|\ge\delta/2$, is positive away from
zero and has derivative $O(\delta)$. The smooth cutoff $\chi$
is zero on $[-40,40]$, one outside $[-60,60]$, and takes
values in $[0,1]$. Use the uncut function at $\mu=0$. The
heights converge in $C^1$ since the cutoff derivative costs
$O(\mu)$ after multiplication by $v^2$.

The signs in §4 persist, and all four bounded offsets there
are in the flat windows whenever a module is involved. For
localization, a collapsing square confined to the top branch
with an active point has span $l$ satisfying
$l\le4\mu+O(\delta)(l+4\mu)$ by moving active points to their
centers. Thus $l<6\mu$ and the whole square is in the flat
window of that slot. The bend neighborhoods are unchanged up
to translation. This proves the same exclusion. In the limit,
equality in all four height inequalities forces $w=0$ and then
$x=y=z=0$. The kernel is unchanged and raising the top removes
the isolated root, so its local degree is zero.

Neither version supplies a failure of turn-calm tails. The
counterexample is to excluding aligned matched groups under
independent profiles. In these limits the coils need only one
corner role apiece.

## 7. Exact terminal angle with small graph roundings

Here the terminal angle on **both** unrounded lines is $T=2\pi N$.
Use the freedom in A331 to choose small graph roundings at the
two ends of $J$. A chart may extend along part of $J$ provided
the charts remain disjoint on each line and their diameters in
slot units go to zero. We use no prescribed convolution rule or
fixed fraction of $J$ that must remain intact.

Fix $N$ as in §§2–3 and choose the first roundings sufficiently
small to leave a nontrivial interior interval of $J$ straight.
Choose two disjoint closed subintervals $I_1,I_2$ of positive
length strictly inside that interval. Let $\chi$ be a smooth
cutoff supported in a thin neighborhood of $I_2$, equal to
one near $I_2$, missing $I_1$ and all other parts of the line
except the straight interval. For the actual rounded lines
of §3 apply the **same** map to both,
$$
       G_\epsilon(x,y)=(x,y+2\epsilon x\chi(x,y)).
$$
It is a diffeomorphism for sufficiently small $\epsilon$ at
fixed $N$. Thus $\widetilde M=G_\epsilon M$ and
$\widetilde M'=G_\epsilon M'$ remain disjoint. The first line
still has $I_1$ at height zero. The second line near $I_2$
was at height $\epsilon-2\epsilon x$ by §3, using its new
abscissa $x$. It now has a straight interval at height
$\epsilon$. This holds on a fixed interior subinterval for
all small $\epsilon$ since the horizontal displacement is
$O_N(\epsilon)$.

For the first underlying unrounded line use the original L72
line. For the second take the unrounded deformation of §3
followed by the map
$$
             (x,y)\longmapsto (x,y+2\epsilon x\chi_*(x,y)),
$$
where $\chi_*$ equals one on a neighborhood of the **entire**
connector and is supported in a small neighborhood meeting
the two legs only near their terminal ends. Thus its displaced
connector lies on $y=\epsilon$, $x>0$, radial about $i\epsilon$.
Its lifted terminal angle is exactly $2\pi N$ by continuity.
The same $C^1$ argument at fixed $N$ as in §3 preserves strict
decrease, positive heights, interleaving and the stated profile
error bounds on the full domains.

To see that the actual lines are graph roundings of these
unrounded ones, retain a smaller open straight interval inside
$I_1$ for the first line and inside $I_2$ for the second. On
each line the two charts now extend from short end portions
of the legs along the connector up to the retained interval.
All differences just introduced occur inside those charts.
Take the supports thin enough that they miss the intervening
turns. Each extended chart is still a graph. On the old chart
and straight extension the oriented tangent has strictly
positive projection on the bisector of the two incident
directions by the tangent control in §3. The new perturbations
tend to zero in $C^1$ at fixed $N$, preserving this margin.
Choose the leg portions short enough for the same estimate.
The two charts on each line are separate, and their diameters
are $O(1/N+|J|)=o(1)$, since $|J|=f(T)-f(T+2)$. Allowing the
charts to extend along the connector is important here. The
two retained straight intervals occupy different abscissas.

Finally, the common map preserves disjointness but need not
preserve squares. Both new rounded lines tend in $C^1$ to the
original $M$ at fixed $N$. They remain individually square-free
by the compactness and secant argument of §3. The same argument
excludes a right triple of distinct points of $\widetilde M$
in the disk of radius 50 completing on $\widetilde M'$ for all
sufficiently small $\epsilon$. Otherwise take a sequence
$\epsilon\downarrow0$. The right angle prevents collapse by
the uniform local secant cones, and a noncollapsed limit
gives a square on $M$. Constant triples are excluded by
disjointness. This restores exactly the exclusion used in §4.
Choosing $\epsilon_N$ sufficiently small for each $N$ gives
both constructions of §§5–6 with the exact terminal angle.

## 8. The same construction with vanishing mouth heights

There is also a version with both mouth heights going to zero
in slot units and every lap count tending to infinity, the
extra hypotheses of [A333 §6](roundexits.md). In the line for
stage $N$ take $f_N(t)=\exp(-(100+N)e^t)$ throughout §§2–3,
including the upper bounds on the profile errors. The proof
of [A49 §§1–5](interleaved.md) works for this choice. The
identity $f_N(b)=f_N(a)^{\exp(b-a)}$ and derivative formula
$-f'_N=f_N\log(1/f_N)$ are unchanged. The initial upper bound
decreases and the terminal lower bound on $-\log f_N(T)$
increases. The two-radian shift and every angular comparison
are unchanged. Choose smoothings and the displacement separately
at each finite $N$ as before. All angular and radial margins
needed there are strictly positive at that $N$. This proves
that even the additional hypothesis giving alignment leaves
a connected aligned example.
