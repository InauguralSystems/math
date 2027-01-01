# A332 · What three deep circles force on an independent fourth profile

Status: Proof draft

## 1. The alternatives

Keep [A331 §1](roundtails.md), including the two square-free
assumptions. Take the obstructed meshes of that note if there
are no turn-calm tails. Use square order $X,Y,Z,W$, with $W$
the chosen cap. Call a site **deep** here when the angular times
of the points in its slot tend to infinity. This includes caps
and terminal joins at such times.

After passing to limits at the cap scale, some open interval of
$W$ directions has one of these descriptions.

1. **Four moving deep circles.** We get the matched groups of
   [A325 §1](balancedcaps.md), including four diverging lap counts,
   center errors $o(m)$ in physical units for minimum radius $m$,
   and the rotating offset tuple of that statement.
2. **Three moving deep circles and a fixed point.** The three
   radii in order from the point have limiting ratios
   $1:\sqrt2:1$. Their three centers and the point satisfy the
   square equations in the limit. In physical units there are
   corresponding squares with $o(m)$ center errors at the three
   slots and an old point within $o(m)$ of the fourth vertex.
   Here $m$ is the least of the three slot radii.
3. **A moving point in a bounded part of a leg.** A limiting
   trace of that leg contains a nonconstant real analytic arc
   lying in the zero set of a nonzero real polynomial in two
   coordinates. It is the locus of the remaining corner from
   the three deep circles on a subinterval. This includes a
   circular subarc if it occurs at bounded times.

In the first two cases the square on the model scale is positive
and the moving slots are distinct. The third case by itself
gives no such conclusion. These are necessary alternatives,
and the interval is an interval of **limiting** hits. A different
choice of witnesses can give a different description.

## 2. How much of the fourth track is forced?

Use the finite windows and common subsequence of
[A331 §§5–6](roundtails.md). There are three designated circles,
the marked one and two different retained slots. Take the closed
sets of limiting hit tuples with specified windows, slot labels
and track types. For bounded times use the cluster sets with each
fixed integer time bound. For deep times intersect the nested
cluster sets with every integer lower bound, using a diagonal
selection to realize any point in the intersection. All are
compact in the bounded windows. Their countably many projections
cover the direction circle by the vanishing mesh size. By Baire
one covers an open interval.

Fix this choice and write $W=c_W+r_W z$ with $|z|=1$. For
the side vector of the square, the two other designated circles
give two circle equations as in [A324 §2](circlepackets.md).
Their centers are distinct except possibly at one $z$. Off that
point the two solutions have the form in A324 §4, with one
rational function under a square root in a rational parameter
of the unit circle. Shrink the interval to omit the exceptional
direction, poles and isolated roots of this function. If it
vanishes identically there is just one branch. Otherwise take
the two real analytic branches. The sets where these branches
give tuples in the chosen closed set are relatively closed,
so one branch gives actual limiting tuples on a subinterval.

If the last position is constant, constrain it to a line through
that point. For a deep circle or a line track use
[A324 §§1–3](circlepackets.md) directly. These calculations
are independent of profiles. After further restriction, the
branch has the form
$$
                  p_j=c_j+q_j z
$$
with the two tuples $c,q$ satisfying the square equations.
There is at most one fixed site, included by $q_j=0$ and $c_j$
the fixed point. A line site must be fixed. Indeed the finitely
many exceptional directions of A324 can be removed and one
of its at most two formulas must agree on an interval.

For a nonconstant remaining position on a bounded leg, each
coordinate is rational plus a rational multiple of the same
square root. The monomial count in A324 §4 gives one nonzero
polynomial relation. Restrict to where one coordinate has
nonzero derivative to obtain the arc in case 3. In particular
a moving straight segment here is impossible by the line case.

Write $s,\mu$ for the marked parameter and scale. In cases 1
and 2, a collapse on scale $s$ would put all the reference
vertices within $O(\mu)$ of the marked model center by the
lower Lipschitz estimate of A331 §5 applied to the constant
tuple. Adding back the bounded reference square in cap units
would then put three moving centers on one line. At least two
of them are distinct by separation of the three designated
slots along the limiting tangent and at most one fixed site.
This contradicts the square equations. Thus the neighborhoods
are separated on scale $s$. Add $\mu c$ to the reference
squares to get the claimed accuracy. In case 2 even a point
approached on a second cap is within $o(\mu)$ of an old
endpoint by uniform decay. The radius conclusions follow
from $q$ as in A324.

## 3. A failure on a strictly decreasing strand

The last step of A324 §4 uses analytic continuation along an
entire spiral. Fit the translated arc of A331 §6 to exact
squares to see the failure of this inference.

Work in offsets from a large reference square. At $W,X,Z$
use circles centered at zero of radius $r=1.005$. At $Y$ take
a unit slot centered at $-d=-.001$ on the real axis. Its leg
$V$ follows
$$
 Y=-d+R(t)e^{it},\qquad
 R(t)=d\cos t+\sqrt{r^2-d^2\sin^2t},\qquad
 \pi/3<t<2\pi/3 .
$$
Indeed $|Y|=r$, and $1<R<1.01$ with
$R'=-d\sin t\, R/(R-d\cos t)<0$. Extend $v=R-1$ as a
positive decreasing height tending to zero as in A331.
One can keep the extension $C^1$ by continuing $-v'$ at
each end as a positive exponential with decay rate chosen
to give the required integral on that side. Use $u(t)=v(t-1)$
for $t\ge\pi$.

Set $W=X=Z=Y$. Adding back the reference square gives
squares on an interval of directions. The three equal
radii rule out a fixed $Y$ for infinitely many $W$ by the
ratio in case 2. The prescribed slot centers $(0,-d,0,0)$
fail the center equations. The arc is algebraic even though
its height decreases strictly in its own frame. This example
tests only the track inference. It supplies neither a
square-free connected decoration nor a family of passing
cap squares.

## 4. Why keeping just the circle classification does not suffice

Even after excluding case 3 by an extra hypothesis on limiting
traces, [A322 §2](fixedcornercaps.md) needs a winding argument
in case 2. There the auxiliary radius about the fixed point is
$\sqrt{R^2-1}$ for a runner of radius $R=1+f(t)$ and two ideal
circle helpers. A fixed finite time interval supplies an annulus
separated from zero before taking the limit. Uniform upper decay
alone does not ensure this. For example
$u_k(t)=k^{-1}e^{-t}$ and $v_k(t)=u_k(t+2)$ for $k>100$ give
$\sqrt{R^2-1}=O(k^{-1/2})$ even at the mouths. An allowed
$o(1)$ center error can be much larger. Also, monotone decay
does not imply the small derivative errors used for the
implicit function step on the helpers. This is a failure of
that proof, without a conclusion on the fixed-point alternative.

## 5. A connected exclusion for the fixed site

Relabel case 2 so $W$ is fixed and $X,Z$ are its neighbors.
Take unit directions $T_X,T_Z$ of the limiting model tangents.
Either of the following conditions rules this case out.

* $|T_X\cdot T_Z|>.32$.
* The two mouth heights at each of $X,Z$ tend to zero.

In particular all roles of the fixed point are excluded on
the first opposite spirals. This test uses the connected arms
and needs no winding estimate from A322.

Subtract the approximating square in §1. Use the scale of
$X$ as unit. The limiting circular radii in order $X,Y,Z$
are $1,\sqrt2,1$ and their centers are $o(1)$. The old path
near $W$ has a point at distance $o(1)$ from zero. We can
continue it to radius 10 while keeping all four neighborhoods
separate. Indeed the $W$ parameter is comparable to $s$, its
scale of decoration is bounded in these units, and a long
enough fixed window along the model has endpoint beyond
radius 10 by the limiting tangent, extending past a slot if
necessary. This is the window argument of
[A328 §2](connectedexits.md).

For a small constant $a>0$, take the part of this path from
its **last** encounter with radius $a$ before its first hit
of 10. Denote the initial unit direction by $d$ and pass to
a subsequence on which it converges. At $X$ we can choose
either exit. With reflection and reversal of cyclic order we
can instead use $Z$. The best limiting cosine for the initial
crossing in [A328 (2)](connectedexits.md) is
$$
 \max\left\{
   |d\cdot(e^{-i\pi/4}T_X)|,\,
   |d\cdot(e^{i\pi/4}T_Z)|
 \right\}
 \ \ge\ \sin\left(\tfrac12\arcsin |T_X\cdot T_Z|\right).
$$
Indeed the acute angle between the two displayed lines is
$\arcsin |T_X\cdot T_Z|$, and at least one line is at half
that angle or farther from the perpendicular to $d$. The
absolute values come from the two exit signs.

In the first test take $a=.15$. The lower bound exceeds $.16$
by the double-angle formula. The radius $\sqrt{1+a^2}$ lies
strictly between $1.01$ and $1.05$, so the selected runner,
now called $X$, can start on its straight exit at a fixed
intermediate radius between $1.01$ and $\sqrt{1+a^2}$. Follow
the old path outward to the first $|x|^2-1=101$ as in A328 §2.
It stays in a half-plane through zero, and the level
$|x|^2-1=a^2$ occurs only on the straight exit. The slack
past $1.01$ absorbs center and scale errors and the shrinking
roundings.

Use $h_X=|x|^2-1$, $h_W=|w|^2$, $h_Y=|y|^2-2$ and
$h_Z=|z|^2-1$ for the required positions
$y=(1+i)x-iw$, $z=ix+(1-i)w$. Then $h_Y-h_Z=h_X-h_W$.
At equal excess $h_X=h_W=h$,
$$
 h_Y=3h-2\sqrt{2(1+h)h}\cos(\arg(w/x)+\pi/4).
$$
At the initial $W$ end this is strictly negative with uniform
slack since $3a/(2\sqrt{2(1+a^2)})<.16$. At $h=100$ it is
strictly positive in every direction. The two $X$ ends give
opposite strict signs of $h_X-h_W$ throughout. Thus the
rectangle has degree $\pm1$ by A328 §3. The lift argument of
A328 §4 uses only the half-plane for $x$ and the strict
inequality $|x|>|\sqrt2\sqrt2-1|=1$ with uniform margin.
It makes no angular restriction at $W$. Transfer to the deep
helpers $Y,Z$ by A331 §6 gives an old square, a contradiction.

For the second test, $|T_X\cdot T_Z|$ cannot vanish. Indeed
the limiting model square has a residual kernel moving all
four sites. Independence when one is fixed gives rank at least
three, and rank four would force nearby model squares by
[A312](limitdegree.md). If $T_X\perp T_Z$, rotate so the
velocities at those corners are $u,iv$ with $u,v$ real.
The other velocities must be $(1+i)(u+v)/2$ at $Y$ and
$(1-i)(u-v)/2$ at $W$. Both are nonzero, hence their lines
are fixed by these formulas. Every $u,v$ would now give a
tangent motion, contradicting rank three. Choose $a>0$ small
so $3a/(2\sqrt{2(1+a^2)})$ is strictly below the cosine lower
bound and $\sqrt{1+a^2}<1.05$. Start the selected runner
strictly between 1 and $\sqrt{1+a^2}$, possible by the mouth
hypothesis. The same proof applies.

For the first opposite spirals the tangent lines are given by
$1,B,C,D$ up to common rotation as in [A316](criticalspiral.md).
The [angle enclosure of A328](../test_connectedexits.py) gives
$1.03114178<\theta<1.031142$ at
$4.90775668<\omega<4.90775669$. Substitution in
$D=e^{-\theta/\omega-i\theta}$ and $C=i+(1-i)D$ gives
$-.280<\Re C<-.278$ and $-.113<\Im C<-.111$.
Thus $|C|<.31$. Both opposite dot products before normalization
are $\Re C$ by the square equations, and
$|B||D|\le(1+|C|^2)/2<.55$. Both normalized absolute values
exceed $.49$.
