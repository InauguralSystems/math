# A313 · A four-coil lock and the straight restoration test

Status: Proof draft

## 1. What fails

Both the simple finite-length model and the arc with **all four**
coils installed can be square-free. Restoring the model at just
the fourth coil can then create squares with three deep corners.
The turns cancel to order one while the areas grow linearly in
the common depth for almost all relative radii in the box of §2. With a smaller
adjustment of the lap counts we get **strict** [L247](graded.md)
candidates of unbounded real sum at any prescribed limiting
action in $(0,1)$. Under the required common integer the residual
turn in this second assertion grows too.

We realize this on a single square-free patch with a tip. It has
the hypotheses of [A311](slidingcuts.md) except for square
exclusion on the limiting models. One can choose either an isolated
degenerate limit square whose null direction moves every vertex or
a whole interval of limit squares. Even cuts passing the strip
selection of A311 §2 can give the bad straight replacements.

In this example detours on **either** side of the fourth disk
give square-free replacements. There are good straight cuts too.
Thus the failed rule is that one may simply put back the model
at such a cut. This is no counterexample to the existence of
turn-calm tails.

The motivating numerical test reported 14,442 straight-passage
squares and zero detour squares in 112 setups. Those counts
were supplied with the question and have not been independently
reproduced. The construction below is independent of them.
[The local checks](../test_coildetours.py) use a separate set of
27 radius triples and check the support bounds and lap formulas.

## 2. Put the three retained corners near a support plane

We use the three-sided path idea of [A308](lockedpair.md), now
going from bottom left around the right side to top left. In
neighborhoods of the four vertices of the unit square, write
$$
 X=\mu(x+ia),\quad Y=1+\mu(y+ib),\quad
 Z=1+i+\mu(z+id),\quad W=i+\mu(w+ie).
$$
The offsets here are in units of a common small size $\mu$.
In counterclockwise geometric order the square equations are
$$
 \begin{split}
  (x+ia)-(1-i)(y+ib)-i(z+id)&=0,\\
  w+ie&=(x+ia)+(z+id)-(y+ib).
 \end{split}                                                   \tag{1}
$$
Thus $x=y+b-d$, $z=y+a-b$, $w=y+a-d$ and $e=a+d-b$.

Choose any fixed relative radii
$$
        .95\le A,B,D\le1.05,\qquad E=.1 .
$$
Here $B$ is the radius at $Y$. We use $\Phi$ for the alternating
primitive. Set
$$
 \theta=.001,\qquad n=(1+i)/\sqrt2,\qquad
 y_0=B\sin\theta,\qquad h=B\cos\theta+(A+D)/\sqrt2 .
$$
Take the following centers in the offset planes, and the indicated
displacements on the first three ideal circles.

| Corner | Center | Target displacement |
|---|---|---|
| $X$ | $c_X=y_0-h$ | $A n$ |
| $Y$ | $c_Y=0$ | $-iB e^{i\theta}$ |
| $Z$ | $c_Z=y_0+h$ | $iD n$ |
| $W$ | $c_W=w_0+ih$, $w_0=y_0+(A-D)/\sqrt2$ | $0$ |

These four targets satisfy (1) exactly. The first three points
have heights $A/\sqrt2,-B\cos\theta,D/\sqrt2$ in their offset
planes. The fourth lies on the horizontal line through $c_W$.

For a coil use the unreflected rounded line of
[A301 §4](twincoils.md), with $N$ turns and the two straight exits.
Scale by the corresponding radius and center as in the table.
Keep the part between the two ends at horizontal distance $1.5$
times its radius. The active part, excluding the straight exits,
can be confined between radii $1-\epsilon$ and $1+\epsilon$ in
its own units, $\epsilon=10^{-6}$. Indeed both spiral radii differ
from one by at most $\exp(-100)$, the connector is radial there,
and the four smoothings at a fixed $N$ may be taken arbitrarily
small. The straight exits also miss the open disk of radius
$1-\epsilon$. As in A301 keep intact the spiral times from
$2\pi$ to $2\pi(N-1)$ and round in graph charts of bounded angular
range with total old and new length below one.

Suppose the local pieces have the following bounds, provided by
the path in §4.

* At $X,Z$ off the active parts, respectively $a\le0,d\le0$.
  At $Y$ off the active part $b\ge0$.
* At $W$, $e\ge h-(1+\epsilon)E$, even on the other choices of
  path below.

**All of $X,Y,Z$ must be active.** Indeed $h>2.29$, while the
largest sum of two of $A,B,D$ plus $E$ is at most $2.2$. Even
multiplication by $1+\epsilon$ leaves a strict gap in $e=a+d-b$.

Now let $p_X,p_Y,p_Z$ be the actual displacements from the
centers. In the first equation of (1) take the scalar product
with $n$, using the real Euclidean product on $\mathbb C$. This
gives
$$
 \langle p_X,n\rangle+
 \sqrt2\langle p_Y,-i\rangle+
 \langle p_Z,in\rangle=\sqrt2 h.
$$
The deficit from the upper bound for the three closed disks is
$$
 (1+\epsilon)(A+\sqrt2 B+D)-\sqrt2 h
 =\epsilon(A+\sqrt2 B+D)+\sqrt2 B(1-\cos\theta)<5\cdot10^{-6}.
$$
Each term has nonnegative deficit. For $|p|\le R$ and unit $u$,
$|p-Ru|^2\le2R(R-\langle p,u\rangle)$. Thus each displacement
is within $.004$ of its radial maximizer at the nominal radius,
including the error from $\epsilon$. Changing the middle maximizer
to the tilted target costs at most $1.05\theta$. The second
equation of (1) now forces
$$
                      |w+ie-c_W|<.02.                         \tag{2}
$$
A fourth coil of radius $.1$ misses this entire disk. Its straight
exits start outside it. So does either semicircle on the horizontal
diameter of the same radius. A straight line through the center is
another matter.

## 3. Why the straight line gives every choice of deep laps

At the targets of §2 vary the three angles on the circles,
measuring each counterclockwise. The derivative of the first
complex equation of (1) has columns
$$
                     i A n,\quad i\sqrt2 B n e^{i\theta},
                     \quad iD n .
$$
It has rank two since $\sin\theta\ne0$. The kernel is spanned by
$(1,0,-A/D)$. In this direction the height of the completed
corner changes by
$$
                \operatorname{Im}\big(iA n+A n\big)=\sqrt2 A.
$$
Imposing $e=h$ therefore gives three real equations of full rank.
The abscissa of $W$ is recovered from (1), close to $w_0$.
This proves transversality of the four-parameter square as well.
The small tilt allows both the support estimate and the full rank.

Use angular times near the three target arguments plus
$2\pi n_X,2\pi n_Y,2\pi n_Z$ on either of the two spiral legs
at each corner, where $n_v$ and $N-n_v$ all tend to infinity.
In the offset coordinates the three actual parametrized pieces
converge in $C^1$ to the ideal ones, independently of the three
lap choices. This follows from the radial errors
$\exp(-100e^t)$ and $\exp(-100e^{t+2})$ and their derivatives.
Thus the implicit function theorem, or stability of a regular
zero under a small $C^1$ perturbation, gives transverse squares
for **all** these choices on the straight restoration. The angular
errors are $o(1)$. In particular the point on the restored line
is inside the removed slot.

## 4. A single connected arc with no hidden squares

Use $0<\delta\ll1$ and $0<\mu\le\delta^3$. Start on the lower
vertical ray $x_{\rm plane}=-\delta$, rise to height zero and
travel horizontally to abscissa $1+\delta$. Go up to height one,
then back along the top to abscissa $-\delta$, then vertically
up along the other exit ray. On the top use the following height
at plane abscissa $v$,
$$
                  1+\eta(v)\big(\mu h+f_{\delta,\mu}(v)\big).
$$
Here $\eta$ is a fixed smooth step, one for $v\le1/3$, zero for
$v\ge2/3$, between zero and one throughout. There are two choices.

* For a **family** take $f_{\delta,\mu}=0$.
* For an **isolated square** take a smooth nonnegative $f_\delta$
  equal to $v^2$ on $|v|\le\delta/4$, equal to $\delta^2$ on
  $|v|\ge\delta/2$ and positive away from zero. Interpolate
  by a smooth convex combination with cutoff in $v/\delta$.
  Multiply by a smooth cutoff in $v/\mu$, zero on $|v|\le2\mu$
  and one on $|v|\ge3\mu$, to get $f_{\delta,\mu}$.
  At $\mu=0$ use $f_\delta$.

The top is horizontal near the ends. Its slope is $O(\delta)$
uniformly and it converges in $C^1$ to the stated profile at
$\mu=0$ for fixed $\delta$. Round the four right angles on scale
$\delta^2/10$ by convolution of the broken line in a bisector
frame with a nonnegative smooth even kernel of compact support.
Outside the rounding intervals the linear pieces are unchanged.
The rounded parts are convex or concave graphs in these frames.
In ordinary coordinates each rounded corner stays on the same
side of its horizontal support line as the incident vertical
segment, by averaging.

This is our **model**. At $\mu>0$ the four slots of §2 fit
in the straight parts, well clear of the roundings. At $W$ we
use $|w_0|+1.5 E<2$. Install all four modules, or install the
first three and leave $W$ straight, or install the first three
and go around the horizontal diameter at $W$ by either semicircle
with its exterior straight pieces. These paths are simple since
each module with its rays is simple and the small supports lie
in disjoint neighborhoods missing all other parts. For the top
left support the neighboring nonflat profile is outside
$|v|\le2\mu$.

We justify that for sufficiently small fixed $\delta$, uniformly
in $N,\mu$ and these choices, all positive squares use the four
designated neighborhoods, say of radius $1/10$ about the vertices
of the unit square. This also applies to the model at $\mu=0$.

Indeed along a contrary sequence $\delta\to0$, a square must
have some point off the vertical exit line. Its width is bounded,
so its height is bounded too, and hence its vertices stay bounded.
A positive limiting square on the three sides with vertical exits
must be the unit square, by the argument of [A308 §5](lockedpair.md)
reflected horizontally. Explicitly a single point beyond a left
exit would be both a strict left and a strict vertical extremum,
incompatible with perpendicular incident edges in that open
quadrant. Two points on the left supporting line give a vertical
side, and a height beyond the exits would have to be repeated
on the opposite side. On the three remaining sides some two
points share a supporting line, forcing axis alignment and then
the unit square.

For a collapsing square, away from the four limiting corners
the narrow secant cones exclude perpendicular edges. Near a
limiting corner let $l$ be the square side.

* If $l/\delta$ stays bounded below, an isolated horizontal
  graph with its one possible modification cannot carry the
  square. On moving any active points to the center of their
  slot the vertical span is at most $O(\delta)$ times the
  horizontal span. Undoing the moves costs $O(\mu)=o(l)$
  in each span. A vertical line alone is impossible too.
  Hence the square meets the rounding or uses both the vertical
  and horizontal groups. Its vertices are then within $O(l)$
  of the actual corner by the diameter bound, the horizontal
  group's height error $O(\delta^2+\mu)$ and the fixed vertical
  abscissa. Divide about that corner by $l$. The rounding and
  the modules disappear and two perpendicular rays would carry
  a square. Three collinear vertices cannot occur, while two
  on each ray give neither parallel sides nor diagonals crossing
  in their relative interiors.
* If $l=o(\delta)$, a square meeting a rounding or spanning the
  two groups stays in the bisector graph neighborhood, since
  the nearby horizontal base is flat within $\delta/4$ of the
  corner. A convex or concave graph cannot carry a square.
  All four abscissas are distinct, the extremes are opposite
  vertices and the other two cannot be on opposite sides of
  that diagonal. The vertical group alone is again impossible.
  On the horizontal group alone one needs the active part of
  a module or semicircle. At $X,Y,Z$ this reduces to the
  square-free module with straight exits. At $W$ a square of
  width $w'$ would satisfy
  $w'\le .21\mu+O(\delta)(w'+.21\mu)$ by moving active points
  to the center. Thus $w'<.25\mu$ and all its points are in
  the flat window $|v|\le2\mu$ since one is on that active
  part. The module with its straight exits excludes the square
  there too. A semicircle with its straight exterior rays also
  excludes squares. Two points strictly beyond the diameter
  would be a horizontal side on the supporting line, requiring
  the same abscissas on the arc. With at most one such point,
  three points on the semicircle force the whole square onto
  its circle, impossible in one closed semicircle.

This proves the localization. Now in the designated neighborhoods
the inequalities of §2 apply even at the rounded corners. At
lower left the incident ray is below the bottom, at lower right
the connector is above it, at upper right the connector is below
the top, and at upper left the exit is above the raised top.
Consequently the model for $\mu>0$ has no square by $e=a+d-b$.
With the three coils installed, (2) excludes every square in the
four-coil and the semicircle cases. In particular the lock needs
no assumption that a hidden square disappears at an exit.

## 5. A single tip and its scaling limits

Fix one such $\delta$. In the vertical segment from $(0,-1)$ to
$(0,1)$ with marked tip zero, put
$$
 r_j=2^{-j},\quad \lambda_j=r_j/100,\quad
 \mu_j=\delta^3/(1+j),\quad \tau_j=\lambda_j\mu_j,\quad
 N_j=10+\lceil j/\tau_j^2\rceil,\qquad j\ge1 .
$$
Use the part of the path of §4 between heights $-1$ and $2$.
Scale it by $\lambda_j$ with $(-\delta,1/2)$ sent to $(0,-r_j)$.
Replace the corresponding vertical interval by this part,
which is straight near its ends. The pieces are disjoint.
A square cannot involve two different pieces. For the largest
piece used the horizontal span is at most $2\lambda_j$, but
the vertical separation to any smaller piece exceeds
$r_j/2-4\lambda_j$. A square using just one piece and any points
on the vertical line outside the pieces is accounted for by the
two infinite exits of §4. A square entirely on the vertical
line is impossible.

The model is the arc with no insertions in the four small slots
of each piece. Its length is finite by summing $O(\lambda_j)$.
The original patch has all four coils installed at every stage.
Both are simple and square-free by §4, regular and smooth off
zero. Each slot has half-length $1.5$ times the inserted scale.
The arclength from the tip on the model is comparable to $r_j$
throughout piece $j$, so the ratios of inserted scales to
model parameters tend to zero.

The rescaled models have simple limits in the precise sense of
A311 §1 apart from square exclusion. To see this, divide lengths
and arclength parameters by $r\downarrow0$ and choose $j$ with
$1\le r_j/r<2$. Pass to a limit of this ratio. For each fixed
integer $k$ the relative position and size of piece $j+k$ now
converge. Its unscaled path in §4 converges in $C^1$ to the
$\mu=0$ path after parametrizing by arclength from its start
and linearly identifying the varying length intervals. This
follows from the graph convergence, the fixed corner roundings
up to translations and the regular straight joins. The arclength
position of the start of each such piece converges as well.
First sum the lengths of finitely many intervening pieces and
vertical intervals from the tip side, then use the uniform
geometric bound for the omitted inner tail. On each compact
positive parameter band only a bounded range of $k$ is needed.
Thus the scaled model converges in $C^1$ there, also across the
moving joins where the pieces are straight. Its limit is a
simple unit-speed arm with the same separation of pieces and
meets the other, straight arm only at zero.

In each limiting piece, near the four target points, the lower
line has height zero and the upper line at $Z$ height one.
The equation $e=a+d-b$ now requires zero height offset at $W$,
using (1) with unit offset scale. The other equations force
$x=y=z=w$. With $f_\delta=0$ this gives a family. In the
isolated version $e=w^2$ locally, so the only root nearby is
zero. The linearized equations have kernel
$(1,1,1,1)$ in the four local abscissas. The local degree is
zero, since raising the top near $W$ slightly removes that root
without introducing one on the boundary of a small isolating
box.

At stage $j$ cut immediately **before** the $W$ slot along
the top, for instance at abscissa $(w_0+2E)\mu_j$ in the unit
piece. Cut the straight arm at $(0,r_j)$. Put back the model
between the cuts, so $X,Y,Z$ in piece $j$ are retained and $W$
is new. The replacement has finite length, is simple with the
retained parts and lies inside the disk of radius $2r_j$.
These cuts can even be used as gap choices in A311 §2.
The center of the omitted slot is inward of the cut. On the
retained side the three centers in this piece are separated
from the cut in arclength by at least $\lambda_j/2$.
In earlier pieces $k<j$ the separation is at least $r_k/3$
by vertical distance. Thus none of the inward strips of length
at most $3.1$ times the inserted scale reaches the cut, taking
$\delta$ small. The other cut is on an unmodified straight arm.

Replacing the straight passage through $W$ by either semicircle
of §4 now gives **no new squares**. So does moving the first
cut just before piece $j$ and restoring the entire piece and
all the smaller ones. To use an actual capped area in the next
section one can close the patch by the rounded triangle
construction of [A308 §7](lockedpair.md). It retains an old
square elsewhere and the areas stay bounded away from zero.

## 6. Counting the turns with the same integer as the area

We test the straight restoration. Let $P_j$ be the whole capped
area, or any numbers in a compact subinterval of $(0,\infty)$
for the local test. Write $\Phi=f(W)+f(Y)-f(X)-f(Z)$ with
$df=(x\,dy-y\,dx)/2$, and $T$ for the same combination of lifted
directions. Use the real lifts of [A305](turncalm.md) on the
patch. For the squares of §3,
$$
 \begin{split}
 T&=T_0+2\pi(n_Y-n_X-n_Z)+o(1),\\
 \Phi&=\pi\tau_j^2(B^2 n_Y-A^2 n_X-D^2 n_Z)+O(\lambda_j^2).
 \end{split}                                                   \tag{3}
$$
Here $T_0$ is bounded and may depend on the stage and the choice
of spiral legs. It uses the limiting directions at the prescribed
angles on those legs with the lap multiples removed. Indeed on
each module the lifted angle grows by the angular parameter up
to bounded error, even on the return, and the radial derivative
errors vanish on deep laps. Reading the top module from right
to left changes the tangent by a constant half-turn and leaves
the primitive difference between named points unchanged. The
area error for a partial module in its own coordinates is bounded
by integrability of the radial excess and the bounded total
length of the rounding intervals. See [A309 §6](twopivots.md)
for the same lift calculation. The connecting pieces in unit
coordinates have bounded length and tangent oscillation, and
whole modules have bounded net turn and bounded net integral.
Translation of the whole piece cancels from $\Phi$ by the
parallelogram identity. These estimates prove (3) uniformly in
the lap choices.

For $n_X=n_Z=m$ and $n_Y=2m$, the integer lap contributions
to $T$ cancel. The coefficient of $\pi\tau_j^2 m$ in $\Phi$
is $2B^2-A^2-D^2$, nonzero off a measure-zero surface in the
three radii. This already gives divergent absolute sums with
bounded $T$ by taking $m=\lfloor N_j/4\rfloor$. Such divergent
sums with **bounded** turn fail L247. We next make the smaller
adjustment needed to pass.

Choose positive integers $u,v$ with
$$
            C=(u+v)B^2-uA^2-vD^2\ne0.
$$
The choices $(1,1)$ and $(1,2)$ suffice unless $A=B=D$.
Thus we can handle the exceptional surface too, apart from
equal radii. At the circular solution form the matrices of
[A305 (1)](turncalm.md), with $H=V^*RU$ for the clockwise
rotation of inputs $X,Z$ to outputs $W,Y$. Transversality in
§3 says that the determinant of the entrywise imaginary part
of $H$ is nonzero, since the two output normal projections
give this matrix. Switching the leg at $X$ reverses its tangent
and flips the sign. Use the leg with negative sign. As in
[A309 §7](twopivots.md), $\det H=e^{-i(T_0+\pi/2)}$ cannot
equal $-1$, since a unitary two-by-two matrix with determinant
$-1$ has nonnegative determinant of its imaginary part.
The circular tangent choices are finite. The strict sign and
the distance from odd multiples of $\pi$ thus have uniform
positive margins.

Given $0<q_*<1$, put $k=\operatorname{sgn}(C)\lfloor\sqrt j\rfloor$.
Choose the unique integer $\ell$ with
$$
                    |T_0+\pi/2+2\pi\ell-2\pi k|<\pi.
$$
It satisfies $\ell=k+O(1)$. Take $m$ nearest to
$P_j(k-q_*)/(\pi\tau_j^2 C)$ and set
$$
             n_X=u m,\quad n_Z=v m,\quad n_Y=(u+v)m+\ell .
$$
All three tend to infinity and are $o(N_j)$. The actual squares
retain both strict inequalities by §3 and (3). Furthermore
$$
 \Phi=P_j(k-q_*)+
       O\big(\tau_j^2(1+|k|)+\lambda_j^2\big),\qquad
             q=k-\Phi/P_j\longrightarrow q_* .
$$
Hence $0<q<1$ eventually with this **same** $k$, and
$|\Phi|\to\infty$. This proves failure of turn-calmness for the
specified straight restorations. The joint test gives candidates
only. The lock supplies no reason for a global selector to
choose one of them.
