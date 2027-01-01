# A333 · Test both neighbors of the same old point

Status: Proof draft

## 1. The two conclusions

Use [A331 §1](roundtails.md). In particular heights may vary
independently, up to $.01$ in slot units. They tend uniformly to
zero at large angular depth. Assume we have the four matched slots
of [A332 case 1](roundtracks.md). We derive necessary inequalities
for such a group on a connected square-free patch.

* On the **first opposite spirals** of [A316](criticalspiral.md)
  these inequalities are incompatible for every size pattern.
  No four-slot match survives, with or without vanishing mouth
  heights. The fixed-point case is already excluded there by
  [A332 §5](roundtracks.md). Consequently if there are no
  turn-calm tails, A332 case 3 must occur. A bounded part of a
  limiting leg carries a moving analytic arc of an algebraic
  curve supplied by the other three circles.
* On **general limits**, when the two mouth heights in each of
  the four slots tend to zero, the angle test forces exact
  alignment in the limit. The relative radii are then determined
  by the tangent motion. This conclusion uses an extra hypothesis
  at bounded angular times.

Use cyclic indices in counterclockwise order. Subtract the square
approximating the centers, and scale so the limiting squared radii
$p_j=r_j^2$ have
$$
               p_0+p_2=p_1+p_3=1.
$$
The centers in these coordinates are $o(1)$, the four $p_j$ are
positive and $r_j=|Q_j|$ for a square tuple $Q_j=M+i^j v$, which
may be constant. We use [A328](connectedexits.md)'s angles
$$
 \theta_j=\arccos\cos(\arg(Q_{j+1}/Q_j)-\pi/4),\qquad
 \alpha_j=\arg(T_{j+1}/T_j)-\pi/4,\qquad
 \delta_j=\arccos|\cos\alpha_j|
$$
for unit tangent directions $T_j$ of the limiting model. The
choice of signs of the $T_j$ is immaterial for the lines.
In these units the side of the subtracted square tends to
infinity, by positivity on the model scale and the small slot
hypothesis. Hence any bounded solution of the square equations
on the old arcs in offset coordinates yields a positive old
square.

## 2. The angle test at a fixed level

Name an edge $W,X$, with $X$ next after $W$. One can exchange
the order by conjugating positions and reversing cyclic order.
Write $p=p_W$, $q=p_X$. Use $h_W=|w|^2-p$, $h_X=|x|^2-q$ and
the analogous quantities for $Y,Z$, always with limiting radii.
At the fixed level $h>0$ put
$$
      L(p,q,h)=\frac{2(p+q)-1+3h}{2\sqrt{2(p+h)(q+h)}}.
$$
At the two chosen outward crossings suppose the arguments of
$w,x$ converge to $\phi_W,\phi_X$ modulo $2\pi$. The necessary
test is
$$
              \cos(\phi_X-\phi_W-\pi/4)\le L(p,q,h).          \tag{1}
$$

Here are precise crossing conditions. For $0<h<100$ choose one
old path at each site leading outward along a strand to its exit
or starting on the straight exit, then continuing on the actual
decorated arm. The direction of continuation may be toward the
tip in model parameters. Use the first high level $100$ at $W$
and $101$ at $X$. For strict crossings take paths starting below
$h$ by fixed margins. Require that on each such path positions
with excess tending to $h$ have a single limiting direction.
At $W$ we can weaken this to use just its **last** hit of $h$
before $100$, passing to a subsequence to obtain its direction.
This allows other limiting directions at $W$.
For $h\ge100$, (1) is automatic since $3h-1>2\sqrt2(h+1)$.

These continuations have room in disjoint model neighborhoods
by [A328 §2](connectedexits.md). In any fixed window in our
units the model tends in $C^1$ to the tangent line. Slots met
in the window have bounded relative scales by band comparability,
so we can go to the end of a slot containing the proposed endpoint.
Long enough fixed windows reach the high levels. Beyond the end
of a central slot the projection along the chosen exit is at
least $(1.1-o(1))r_j$. A subsequent active slot point may lose
$1.01$ times its own scale in projection from its center, which
lies at least $1.1-o(1)$ times that scale past the preceding
slot end. In particular after the central exit the continuation
lies in a half-plane through zero.

Use the $W$ path from its last hit as above. Now $h_W\ge h$
throughout. Choose $0<d<h$ small enough that the $X$ path starts
below $h-d$. Trim it to start at its last hit of $h-d$ before
$101$. Then $h_X\ge h-d>0$ throughout. The argument of $x$ has
a continuous lift with uniformly bounded range. Indeed any initial
spiral portion used has bounded angular depth, since its excess
stays above a fixed positive amount, the centers are $o(1)$ and
the heights decay uniformly. End charts have shrinking angular
extent. The rest uses the straight exit and the half-plane just
proved. At $W$ no angle lift along the path is needed.

On the rectangle of the two trimmed parameters the required
positions are $y=(1+i)x-iw$, $z=ix+(1-i)w$. As in A328 (2),
$$
 \begin{aligned}
 h_Y-h_Z &= h_X-h_W,\\
 h_Y &= 2(p+q)-1+3b
       -2\sqrt{2(p+b)(q+b)}\cos(\arg(x/w)-\pi/4)
                  \qquad (h_X=h_W=b).
 \end{aligned}                                                \tag{2}
$$
A strict reverse of (1) gives $h_Y<0$ with fixed slack at the
initial $W$ end whenever $h_X=h_W$. At the other $W$ end the
same equalities give $h_Y>0$ with slack for all angles. These
signs hold also for limits of boundary positions with
$h_X-h_W\to0$, by the direction hypothesis at $X$. On the two
$X$ ends $h_X-h_W$ has strict opposite signs with fixed margins.
This gives nonzero degree of $(h_Y,h_Z)$ with uniform boundary
slack. Indeed in coordinates $(h_X-h_W,h_Y)$ first homotope
the second component to a linear function of the $W$ parameter
with the two end signs. Then homotope the first component to
one of the $X$ parameter with its own end signs.

To transfer this degree, at any zero
$$
       x=(1-i)y+iz,\qquad |x|>r_X\ge|\sqrt2 r_Y-r_Z|
$$
with a fixed margin in the strict inequality. The weak one uses
the offset square $Q$. Neither summand divided by $x$ can be on
the nonpositive real ray, by the reverse triangle inequality
and positivity of both helper radii. The principal arguments of
these ratios and the lift of $x$ therefore lift $y,z$ on a fixed
neighborhood in residual space, by compactness. Their ranges are
bounded. [A331 §6](roundtails.md) now transfers the crossing to
intact middle turns of both old helper coils. This gives an old
square and proves (1). The transfer uses no slope bound
on the helper profiles.

## 3. Alignment when mouth heights vanish

For a slot of squared radius $p$, any level strictly between
$.0201p$ and $.21p$ has a strict crossing on **either** straight
exit, with that single limiting direction on its continuation.
Indeed $1.01^2-1=.0201$, $1.1^2-1=.21$, and §2 excludes later
returns in the limit. If both mouth heights tend to zero, the
lower endpoint may be replaced by zero.

Suppose all eight mouth heights vanish in this sense. For any
edge, take arbitrarily small fixed $h>0$ and choose the better
signs of the two straight rays. By (1) and then $h\downarrow0$,
$$
 \cos\delta_j\le L(p_j,p_{j+1},0)=\cos\theta_j .
$$
The last equality follows from (2) for the offset square.
This order of limits first fixes the level, then takes the
group limit, then decreases the level.

For completeness, let $P$ be a nonzero square of velocities
along the four limiting model tangents. It exists because the
square residual cannot have rank four at this positive square
by [A312 §1](limitdegree.md) and square exclusion on the model.
Independence of any three columns gives rank three, so this
motion is unique up to real scale and all four entries are
nonzero. Write $\eta_j$ for the angles defined as $\theta_j$
with $P$ in place of $Q$. By [A328 §6](connectedexits.md),
$$
         \sum_j\theta_j=\sum_j\eta_j=\pi,\qquad
         \theta_j\le\delta_j=\min(\eta_j,\pi-\eta_j)\le\eta_j .
$$
Thus $\theta_j=\delta_j=\eta_j$ on every edge.

As in [A330 §6](nomatchedgroups.md), the principal signed
differences for each square tuple have a common sign, since
$$
       \Im(e^{-i\pi/4}\overline{Q_j}Q_{j+1})
                        = (|v|^2-|M|^2)/\sqrt2 .
$$
Equality of the two coefficient magnitudes would force each
angle to be zero or $\pi$, impossible given the sum and the
upper bound $\pi/2$. This holds for $P$ too. If needed replace
$Q_j$ by $i^j\overline{Q_j}$ to reverse the common sign without
changing radii. The directions then agree with those of $P$
after one common rotation. This rotated tuple is a square of
velocities on the four tangent lines. Uniqueness in the
one-dimensional real kernel gives
$$
                        r_j=c|P_j|\quad(c>0).
$$
In a family obtained by logarithmic spiral similarity about zero,
the motion multiplies the four vertices by a common nonzero
complex factor. The radii must therefore be proportional within
the group to the distances from zero. The argument makes no
identification of scale factors in different groups.

## 4. Test a small slot from both sides

Return to the full $.01$ height allowance. Set $k=.02011$.

**One edge.** For any neighboring squared radii $p,q$ take
$h=k\max(p,q)$. The larger site can play $X$ on either straight
exit. The smaller one plays $W$ from a last hit of $h$. It can
start on a straight exit strictly below $h$, since $h$ exceeds
$.0201$ times its squared radius. The hit may lie beyond its own
slot. Choose the sign of $X$ for a nonnegative cosine. Hence
$$
       L(p,q,h)\ge0,\qquad
       L(p,q,h)\ge|\cos\alpha_j|
         \quad\text{if }\min(p,q)\ge .096\max(p,q).             \tag{3}
$$
In the second case $h<.21\min(p,q)$ so both sites have straight
crossings and we have used the better sign. Exchanging the order
of the edge preserves the absolute cosine.

**Both neighbors.** Take $p=p_j$ less than both $q=p_{j+1}$
and $w=p_{j-1}$. Use the common level
$$
         h=k\max(q,w),\qquad h<.21\min(q,w) .
$$
Apply this test whenever the strict inequality holds. Now both
neighbors have straight crossings. Fix the same old continuation
at $j$ and its same last hit of $h$ for both tests. Suppose this
hit has limiting direction $e^{i\beta}T_j$ on a subsequence.
At each neighbor we can again choose the better sign of its
straight rays. Reversing order and conjugating for the second
edge gives
$$
 \begin{aligned}
   |\cos x|&\le L(p,q,h), & x&=\alpha_j-\beta,\\
   |\cos y|&\le L(p,w,h), & y&=\alpha_{j-1}+\beta .
 \end{aligned}                                                 \tag{4}
$$
Only the starting point at $j$ must be shared. The neighbors
take turns serving as the second runner, and the choices on
the helper coils are independent.

The deflection $\beta$ drops out of $x+y$. If $X,Y$ are upper
bounds on the **squares** of the two right sides and
$D\ge|\cos(\alpha_j+\alpha_{j-1})|$, then
$$
 \begin{aligned}
  1-D^2
   &\le \cos^2 x+\cos^2 y-2\cos(x+y)\cos x\cos y\\
   &\le X+Y+2D\sqrt{XY}.                                      \tag{5}
 \end{aligned}
$$
The middle expression equals $\sin^2(x+y)$. This eliminates
any need to bound $\beta$ on the intervening decoration.

## 5. A finite certificate for the first opposite spirals

Take the model asymptotics of [A317 §1](spiraldetour.md) at the
first opposite-spiral rate. By A316 every positive limiting square
can be labeled $1,B,C,D'$ up to a common similarity, where $D'$
is the fourth vertex called $D$ there. These positions give
the tangent directions after common rotation and normalization.
The [rational certificate](../test_roundexits.py) gives
$$
       |\cos\alpha_j|>(.954,.076,.586,.969)_j,\qquad
       |\cos(\alpha_j+\alpha_{j-1})|<.853 .
$$
Indeed use the A316 interval arithmetic at
$4.90775668<\omega<4.90775669$ with
$1.03114178<-\arg D'<1.031142$ on the upper branch.
For consecutive vertices $a,b$ the first absolute cosine is
$|a\cdot b+\det(a,b)|/(\sqrt2|a||b|)$. For the two neighbors
$a,b$ of one vertex the summed angle has absolute cosine
$|\det(a,b)|/(|a||b|)$. The checker squares the numerators
and uses outward rational bounds throughout.

Here is how to reproduce the exclusion. Cover all possibilities
by the closed unit square in $(p_0,p_1)$, with
$p_2=1-p_0$, $p_3=1-p_1$. On a closed box use upper endpoints
in the numerator of $L$ and lower endpoints in the squared
denominator, bounding $h$ on the same box. Reject a negative
upper numerator in (3). If the straight condition holds
throughout the box, compare the squared bound with the first
cosine bound above. For (4) require that the smaller-site and
level conditions hold throughout. Again reject a negative
upper numerator. Otherwise the squared upper numerators divided
by the lower squared denominators give $X,Y$ in (5). These
denominators are positive in the paired test. With $D=.853$
reject if
$$
      E=1-D^2-X-Y>0,\qquad E^2>4D^2XY .
$$
An undecided box splits into four closed boxes by bisecting
both coordinates. After 708 splits all 2,125 leaves are excluded.
There are 156 negative numerator tests, 647 straight exclusions
and 1,322 paired exclusions. The smallest side is $1/2048$.
There is no sampling of intermediate sizes.

This excludes A332 case 1 for every matched group on these
limits. Together with A332 §5 it gives turn-calm tails at any
slot density on these arms **if** the bounded parts of the
limiting legs exclude the moving algebraic arc of A332 case 3.
The test has no bearing on whether such an arc can obstruct
all cap choices.

## 6. When every slot becomes thin and long

Here is a sufficient condition that allows arbitrary rates of
tightening. Assume that **every** sequence of slots approaching
the tip has both mouth heights tending to zero in slot units
and lap counts tending to infinity. Then failure of turn-calm
tails forces a four-slot match with radii proportional to the
null speeds, on general limits as in §1. On the first opposite
spirals there are turn-calm tails.

Indeed by monotonicity every active point lies within $o(1)$
of its circle in slot units, including the shrinking charts.
In A332 even a moving point on a bounded part of a leg can now
be constrained to its nominal circle. Apply the circle and
line classification of A332 §2 to these tracks, with any
fixed point treated as there. This works also if the limiting
trace covers only part of the circle. A fixed fourth point is
excluded by A332 §5. In the moving case all four slots have
diverging counts by hypothesis, so each can serve as a deep
helper regardless of which turn supplied the original hit.
Section 3 gives proportionality and §5 excludes the match on
the first opposite spirals. Without the count hypothesis a
bounded turn might supply a circular arc without being
available as a deep helper.
