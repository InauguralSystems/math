# A308 · Two locked coils and the cost of skipping one

Status: Proof draft

## 1. The control

This implements the suggested locked pair on a **connected** patch.
The old points $X,Z$ move on parallel horizontal lines. At $Y$ put a
coil. At $W$ put its reflected image, moved a short distance along
its normal to lie in the gap. Leaving the pair intact gives no
square. Flattening $W$ alone creates squares on every lap of the
returning spiral at $Y$.

We put infinitely many pairs on one arm of a square-free patch,
smooth and regular off the tip. A sequence of finite replacements
unlocks one pair at a time. Its supremum of absolute alternating
primitive sums tends to infinity, yet it is [turn-calm](turncalm.md).
We also give square-free local truncations on the same patch. Its
closing arc supplies a square away from the construction.

## 2. The completion is a reflection

Work first at unit scale near the vertices
$(0,0),(1,0),(1,1),(0,1)$, in counterclockwise order. Write
$$
       X=(x,a),\quad Y=(1+y,b),\quad
       Z=(1+z,1+d),\quad W=(w,1+e).
$$
The equations $Z-Y=i(Y-X)$ and $W=X+Z-Y$ give
$$
   z=y+a-b,\qquad d=b+y-x,\qquad w=y+a-d,\qquad e=d+a-b.       \tag{1}
$$
With $X,Z$ horizontal, meaning $a=d=0$, one gets
$$
             x=y+b,\qquad z=y-b,\qquad (w,e)=(y,-b).
$$
Thus the map from $Y$ to $W$ preserves ordinary area and reverses
orientation. Locally every intersection with the reflected image
gives a square provided $x,z$ stay on the straight pieces.

## 3. The two modules

For each $N\ge4$ take the rounded [L72](interleaved.md) line
$M_N$ of [A301 §4](twincoils.md). It is smooth, regular, embedded,
square-free, and straight outside the disk of radius $1.5$.
The nonstraight part is inside that disk. In smoothing, keep intact
the parameter intervals
$$
  2k\pi+[\pi/2,\pi],\qquad 0\le k<N,
$$
of the returning spiral
$$
      V(t)=(1+\exp(-100e^{t+2}))e^{it},\qquad 0\le t\le2\pi N.
$$
They are disjoint from the four joins for fixed $N$. We also take the
total length in the four rounding charts below one, shrinking the
charts if necessary. This is possible by the local graph bounds
in A301.

Reflect $M_N$ in the horizontal axis. Orient its image from left
to right at infinity and use the unit normal pointing downward at
both straight ends. Push the entire image by distance $\epsilon_N$
along this normal, with $0<\epsilon_N<1/100$. Denote this parallel
curve by $M_N^*$. For fixed $N$ take the distance small enough
that the two curves are disjoint and $M_N^*$ remains embedded and
square-free. Indeed on a compact core one can use a tubular
neighborhood of the smooth embedded curve, extending it with
parallel strips on the two straight ends. Square exclusion persists
by $C^1$ convergence as the distance tends to zero. A square must
use a point of the bounded core, and its horizontal span equals
its bounded vertical span. A positive limiting square is impossible.
At a collapse all local secants lie in a narrow double cone, by
the uniform tangent control near the limiting parameter and
injectivity of the original curve. No perpendicular sides fit.
A uniform distance independent of $N$ is unnecessary. In particular
a **translation** of the whole coil need not work, since it could
cross the reflected image.

## 4. Put the four patches on one arc

Take $0<\delta\ll1$, $\mu=\delta^2$ and $\alpha=\mu\epsilon_N$.
Make the following path from the bottom right to the top right.
Its straight exits are the two vertical rays on $x=1+\delta$ below
height zero and above height one.

* The bottom runs along $y=0$ from $1+\delta$ to $-\delta$ in
  abscissa. Around $(1,0)$ install $\mu M_N$, replacing the part
  in the horizontal window of half-width $2\mu$.
* The left segment at $x=-\delta$ runs from height $0$ to
  $1-\alpha$.
* The top runs to abscissa $1+\delta$. Its height is $1-\alpha$
  up to abscissa $1/3$, then rises smoothly to $1$ by abscissa
  $2/3$ using a fixed smooth step. Around $(0,1)$ install
  $\mu M_N^*$ in the window of half-width $2\mu$. Its ends
  match the height $1-\alpha$.

Call this the locked arc. In the unlocked arc simply leave the
top at height $1-\alpha$ throughout its left third. The paths
are embedded by the disjoint locations and straight exits of
the modules. Both will be rounded at the four right angles below.

## 5. Which squares can occur?

We show that for all sufficiently small $\delta$, uniformly in
$N$ and the allowed offsets, every square uses the neighborhoods
in §2 with $a=d=0$. First work before rounding the right angles.

Suppose $\delta\to0$ along a sequence of squares. Their horizontal
spans are bounded and so are their vertical spans. At least one
vertex is off the exit line, hence all vertices are bounded.
The limiting path is three sides of the unit square with the
two vertical exit rays.

Its only positive square is the unit square. A point strictly
beyond a right-hand exit would be a rightmost point and a strict
vertical extremum if it were the only such point on the right
line. Its adjacent edges cannot be perpendicular in that quadrant
with both horizontal and vertical components nonzero. Two points
on the right supporting line give a vertical side, so the opposite
side must have the same two heights, impossible for a height
outside $[0,1]$. With no vertex beyond the exits some two vertices
share one of the three supporting sides. They must be adjacent,
forcing axis alignment. The two vertices at the larger abscissa
then have heights zero and one, giving the unit square.

A collapse is impossible. Near a regular limiting point the
straight segments or the smooth step have uniformly narrow
secant cones. Near a limiting corner, absent a module, two
perpendicular rays cannot carry a square. Two points on each
would require parallel sides or diagonals intersecting in their
relative interiors. If a module is used and the perpendicular
segment is absent, the full module with straight exits excludes
the square. If both are used, their separation is at least
$\delta-2\mu$, so the square side is at least
$(\delta-2\mu)/\sqrt2$. After scaling to unit side about the
actual corner, all vertices are bounded since points on the two
perpendicular pieces are at most one square diameter from the
corner by the Pythagorean theorem, up to
$O(\mu)$ for the module. The module displacement tends to zero
in these units, again giving a square on two rays.

Thus (1) applies with vertices near their designated unit corners.
Here $a,d\ge0$, $b\le2\mu$ and $e\le2\mu$. Hence
$$
           a+d\le4\mu,\qquad b\ge-2\mu .
$$
Also $z,w,x$ each differ from $y$ by at most $6\mu$ by (1).
If $X$ uses the left connector then $x=-\delta$. If $Z$ uses
the upper exit ray then $z=\delta$. In either case $|y|,|w|>2\mu$
for small $\delta$, so $b\le0$ and $e=-\alpha$, contrary to (1).
This proves $a=d=0$.

For a locked pair the complete reflected image of the bottom near
$Y$ misses the top near $W$. Indeed the extension of the shifted
module along its straight ends is disjoint from the reflection
by §3. A lower exit point at $y=\delta$ would give $z=\delta-b$,
hence $b=0$ and $w=\delta$, where $e=-\alpha$ also excludes it.
There is no square. For the unlocked pair we need $b=\alpha$,
which puts $Y$ in the module. Every such point gives a square
since $|y|\le2\mu$, $|x|,|z|\le3\mu$ and $w=y$. On each interval
of §3 the ordinate of the normalized $V$ goes from at least one
to zero. It hits $\epsilon_N$ on every lap.

Finally round the four right angles on both paths, leaving the
identified square neighborhoods unchanged. Work at fixed
$\delta,\mu,N,\epsilon_N$. In a bisector frame locally convolve
the convex or concave broken line with a nonnegative even smooth
kernel of shrinking support. Outside the support about the join
the two rays are unchanged. A new square must use an altered part.
A limit of positive side would have a vertex at a right angle,
which the classification excludes. At collapse the graph near
the right angle has bounded slopes and is convex or concave. The
two extreme abscissas of a square on such a graph must be opposite
vertices, since all four abscissas are distinct. The remaining
vertices cannot lie on opposite sides of that diagonal. This
excludes the collapse. The same sufficiently small rounding
therefore works for both paths.

## 6. One turn cost and one area cost

Measure the real primitive $f$ of $(x\,dy-y\,dx)/2$ and a real
tangent lift $\theta$ on the unlocked arc. For a point of $M_N$
in its window, in normalized module coordinates, let $\tau$ be
the spiral angle parameter $t$ on either unaltered spiral, $2\pi N$
on the terminal join and the corresponding endpoint value on a
rounding or straight exit. From the left of the module to the
point, integrating with that orientation, the angle and primitive
increments are
$$
                     \tau+O(1),\qquad \tau/2+O(1)
$$
uniformly in $N$. In fact the angle of each forward spiral tangent
is $t$ plus an argument in $(0,\pi)$, with another constant half
turn on reversing a branch. Both branches meet the join at the
same value of $t$. The bounded number of graph roundings has
bounded net angle change, and their lengths were taken bounded.
The primitive on either branch has differential
$(1+f_0(t))^2dt/2$ where $f_0(t)=\exp(-100e^t)$ or its shift by
two. The difference from $dt/2$ is absolutely integrable on the
positive half-line with a uniform bound. The radial join costs
zero. Small deleted pieces at the roundings have bounded length
as well.

Now scale the entire path by $\lambda>0$. For each square of §5
take the differences from $X$ to $Y$ and from $Z$ to $W$ along
the path. These may be read backwards when needed. The tangent
of reverse travel adds a common half turn on an interval, leaving
its endpoint difference unchanged. Only $Y$ uses a coil. Hence
$$
 \begin{aligned}
 T&=\theta(W)+\theta(Y)-\theta(X)-\theta(Z)=\tau+O(1),\\
 B&=f(W)+f(Y)-f(X)-f(Z)
           =\lambda^2\big(\mu^2\tau/2+O(1)\big).
 \end{aligned}                                                   \tag{2}
$$
Translation of the module adds only the endpoint term of a
linear primitive in unit coordinates. Translation of the whole
path cancels exactly in $B$. The other diagonal reverses both signs.

On a loop with area $P\ge P_*>0$ the full
[L247 test](graded.md#6-an-additional-sign-and-a-polygon-test)
requires, for the chosen diagonal,
$$
   0<k-B/P<1,\qquad |T+\pi/2-2\pi k|\le\pi
$$
and the determinant sign with the same directions. The two
displayed necessary conditions already give
$$
       \tau\le(\pi\lambda^2\mu^2/P_*)\tau+O(1).
$$
Thus as $\lambda\to0$ every passing square has $\tau=O(1)$ and
$|B|=O(\lambda^2)$. In particular large sums from deep laps fail
before testing the determinant. A shallow lap need not be rejected.

## 7. A single tip and actual shrinking tails

Use the vertical segment from $(0,-1)$ to $(0,1)$, with tip at
zero. Fix one sufficiently small $\delta$ as above. For $j\ge1$
write
$$
     r_j=2^{-j},\qquad \lambda_j=r_j/100,\qquad
     N_j=4+\left\lceil j/(\lambda_j^2\mu^2)\right\rceil .
$$
Scale the locked arc by $\lambda_j$ with $(1+\delta,1/2)$ sent
to $(0,-r_j)$. Install it between the heights corresponding to
$-1$ and $2$ in its own frame, removing the intervening part of
the vertical line. These joins are straight. The altered parts
lie within $3\lambda_j$ of the center and the horizontal
displacements are below $2\lambda_j$. This gives a simple arc,
smooth and regular off zero, by disjointness and shrinking of
the slots. Use smooth regular parameters matching the line
near the ends of each slot.

Even allowing any slots to be omitted or unlocked, a square on the
patch cannot use two different slots. For the largest scale used,
say $\lambda_j$, their vertical separation exceeds
$r_j/2-6\lambda_j$, whereas the horizontal span is at most
$4\lambda_j$. Thus every square is accounted for by §5 on a
single slot with its straight exits. In particular there is no
square on the original patch.

If a closed example is desired, use a straight subsegment of
the base of the triangle in [L73 §5](nowhere.md), disjoint from
its unique square. Round the three triangle corners away from
the square, retaining exactly that square by the same compactness
and convex graph argument as in §5. Choose a point of the open
subsegment. The compact set of completions of triples on this
loop with at least one point off the open subsegment misses the
chosen point. A positive square there is excluded, and a collapsed
triple there could not use the required outside point. Put the
entire construction in a sufficiently small ball about the chosen
point by one fixed direct similarity, taking the vertical line
to the base in the direction of travel. A square with just one
changed vertex and involving the rest of the loop is excluded
by the compact set. One with two changed vertices has diameter
at most $2\sqrt2$ times the ball radius and cannot reach the
rest of the loop. These statements hold for all the truncations
as well. The area of the resulting loops is uniformly bounded
below, by the unchanged winding on a fixed interior disk.

At stage $j$ cut the incoming arm immediately before the $W$
window of slot $j$, where the shifted module is still straight.
Cut the other arm at height $r_j$ on the unchanged vertical
line. Replace the middle by the remainder of slot $j$ with $W$
straightened, then by the undisturbed line, omitting every
slot closer to zero. The whole replacement lies within $2r_j$
of zero in the segment frame. It is simple, smooth and finite in
length. Its new squares are exactly those of the unlocked slot,
with $X,Y$ retained and $W,Z$ on the tail. Those on the last
lap have
$$
                     |B|\ge\pi j-O(\lambda_j^2)
$$
in that frame by (2), up to the fixed squared scale factor on
placing the patch in a loop. Thus this sequence fails the
[unfiltered test](calmtails.md). By §6 the same sequence is
turn-calm. Independently, trimming in gaps between slots and
restoring the straight line gives no new squares.

The lock shows how deleting only one detour can fail. It does
not produce an obstruction to choosing the two detours together,
or a pair of deep turns surviving the joint test.
