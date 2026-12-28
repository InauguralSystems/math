# A309 · Unequal coils at both ends of the input diagonal

Status: Proof draft

## 1. A shortest bridge still gets hit

There is a square-free Jordan arc through zero, smooth and regular
away from zero, with the following property. Trim the two arms
independently as in [L328](closestbridge.md), take **any** minimizing
pair, trim again to that pair and bridge straight across. As the two
initial trims tend to zero, on **every** such cap there are transverse
squares with

* $X,Z$ deep in separate coils on one retained arm, $Y$ on the other
  retained arm and $W$ in the open bridge,
* the strict sign and turn inequalities of [L247](graded.md) for the
  same labels and the same four directions,
* $q=k-[f]/A\to q_*$ for any prescribed $0<q_*<1$, with
  $|[f]|\to\infty$ on the local lift.

Here we may take the actual area $A$ of the whole capped loop after
closing the arc as in §8. More generally any supplied areas in a fixed
compact subinterval of $(0,\infty)$ work. We can also keep $k=0$
and get $[f]=-Aq_*+o(1)$. Equal initial trims give hits on both sides
at every small depth. This tests [turn-calmness](turncalm.md).
A candidate need not realize the selector.

The construction combines [L330](twincoils.md) with the unequal radii
of [L250](cancelturns.md). The original large sums from a single
deep coil fail the joint test, as in [A307](bridgeturns.md). Here
the two depths can differ by a chosen number of laps. Their tangent
turns cancel up to this difference. Their areas accumulate at different
rates. Skipping both kinds of coils still gives square-free local caps.
So this defeats the shortest-bridge rule, leaving the general
turn-calm tail question open.

## 2. Placing two families of centers

Use $P(s)=s\exp(i\omega\log s)$ and
$F(z)=\arg z-\omega\log |z|$ modulo $2\pi$ as in L330. Choose a
rate just above the fold $\omega_0$ there. Use the central square
$(X_0,Y_0,Z_0,W_0)$ from L330 §§2–3, with $Y_0=1$ and
$X_0,Z_0$ on $-P$ and
$$
 \begin{gathered}
  .64<|X_0|<.65,\quad .76<|Z_0|<.78,\quad .087<|W_0|<.088,\\
  -\pi<F(W_0)<-\pi/2,\qquad 9<D=|1+i\omega|<9.06 .
 \end{gathered}
$$
Choose the rate so the full original arms $\pm P$ with zero have
no square and $L_X/L_Z$ is irrational, where
$L_X=\log |X_0|$, $L_Z=\log |Z_0|$. Indeed take $t=L_Z$ as local
variable in the fold equation $E(t,\omega)=0$ of L330 §2.
Since $E_\omega>0$, $E_t=0$ and $E_{tt}<0$ at the fold, the rate
is strictly increasing just to its right and has derivative zero
at the fold. There $dL_X/dt=-u/(1-u)<0$ in that notation.
Both logs are negative, so the derivative of their ratio is nonzero.
This adds only countably many exclusions to those of L330 §3.

Take arbitrarily small $\kappa>0$ with $h=1.60\kappa$ and
$$
 \left|\{L_X/h\}-.25\right|<.005,\qquad
 \left|\{L_Z/h\}-.75\right|<.005,
$$
where braces denote fractional part. Set $1/h=(n-.25)/(-L_X)$
and use density of irrational rotation for the second condition.
On $-P$ put two centers for each $j\ge1$,
$$
 s_j=e^{-jh},\qquad C_{Xj}=P(s_j)X_0,\qquad C_{Zj}=P(s_j)Z_0 .
$$
Put their negatives on $P$. The two grids together have log spacing
at least $.49h$ on each arm and stay at log distance at least
$.245h$ from the grid of $s_j$.

Write $\mu_j=\kappa s_j$. Give the two centers scales $\mu_j$ and
$\lambda\mu_j$ respectively with $\lambda<1$ fixed sufficiently
close to one as specified in §5. Both get
$N_j=\lceil j/\mu_j^2\rceil+10$ turns.

## 3. Inserting the coils and protecting the third corner

Start with $0<s\le 2$ on each arm. For a center at parameter $a$ use
the tangent line with the original velocity for
$|\log(s/a)|\le .20h$, cutting smoothly back to the spiral by
$.22h$. As in L330 §5 the error in position is $O(\kappa^2 a)$
and in derivative $O(\kappa)$, using a fixed smooth cutoff rescaled
in log parameter. Call this the flattened path. The windows are
disjoint. Each half of the straight core has length at least
$$
 D a(1-e^{-.20h})\ \ge\ (9\cdot .64\cdot .20\cdot1.60-o(1))\mu_j
 \ >\ 1.8\mu_j .
$$
In the tangent coordinate pointing along increasing $s$, scaled
by the assigned scale, replace $[-1.5,1.5]$ by the smoothed
[L72 module](interleaved.md) of L330 §4. At $X$ use the module
itself, at $Z$ its reflection in the real axis of this coordinate.
Keep central symmetry. In the unreflected module the two spirals are
$$
 U(t)=(1+g(t))e^{it},\qquad V(t)=(1+g(t+2))e^{it},
 \qquad g(t)=\exp(-100e^t).
$$
Travel in increasing $s$ follows $U$ from $\pi$ up to $2\pi N_j$,
then the radial join, then $V$ down to zero, between straight exits.
For each fixed module choose the four roundings sufficiently small
to keep both spirals intact on $[2\pi,2\pi(N_j-1)]$, to satisfy
the return-turn comparison of §6, and to confine all parts off
the straight exits to radius $1.01$ about the center in this
coordinate. The exits extended to infinite rays together with this
module exclude squares by L330 §4, also after reflection.

Use the deleted parameter slot for each insertion with a regular
smooth parametrization matching its ends. Every point at parameter
$s$ is within $O(\kappa s)$ of its old position, so has phase error
$O(\kappa)$ uniformly. The original $P$ is untouched throughout
$|\log(s/s_j)|<.025h$, since $.22+.025=.245$. We will keep $Y$
in this small window.

## 4. Why the tighter spacing works

The large protected disks in L330 do not fit this grid. We show
directly that for all sufficiently small admissible $\kappa$ the
modified arc is simple and square-free even if **any subset** of the
insertions is omitted on the flattened path.

Work by contradiction along $\kappa\downarrow0$. In a square divide
by $P(r)$ with $r$ the largest vertex radius. Since $P(s)/P(r)=P(s/r)$,
a subsequential limit lies on the original full arms with zero.
It must collapse by §2. Thus all four points are on the same arm
with $s/r\to1$. An alleged double point of modulus $r>0$ has the
same property for both parameters. No positive parameter gives zero.

Use unscaled lengths in a frame with horizontal axis tangent to that
arm in the increasing direction at $r$. Over the parameter range in
question, including all involved centers, the flattened path is a
graph of slope $o(1)$ and its horizontal speed is $D+o(1)$. This
follows from the derivative bound in §3. Call points on the inserted
parts other than the straight exits active. The exits themselves lie on the flattened
graph, regardless of the parametrization of the slot. Without an active point
the graph rules out both a double point and perpendicular sides.
Otherwise let $m$ be the largest scale of an active module involved.
Then $m\le(1/.64+o(1))\kappa r$. Two distinct involved centers have
horizontal separation at least
$$
 (D-o(1))r\cdot .49h\ \ge\ (9\cdot .49\cdot1.60\cdot .64-o(1))m
 \ >\ 4.5m .
$$
Here the centers' parameters divided by $r$ tend to one.

Move every active point to its own center, by at most $1.01m$.
A square has equal horizontal and vertical widths $w$. For a double
point set $w=0$. The slope bound after the moves gives
$$
 w\le 2.02m+o(1)(w+2.02m).
$$
The moved points span horizontally at most $(4.04+o(1))m$.
Thus only one module contributes active points. Its own simple arc
with straight exits rules out a double point, since in the center's
tangent frame any base point beyond the straight core projects
farther than $1.8m$ from the center by monotonicity.

A square contained in this module with its straight exits is
impossible too. For any remaining case use the center's tangent
frame and divide lengths by $m$. All four points stay bounded and
some point on the flattened path beyond the straight core projects
to $|x|\ge1.5$. Take a limit. It is a positive square, since an
active point is in the closed disk of radius $1.01$ and the far
point is on the real axis with $|x|\ge1.5$. All points outside
that disk are real by the slope estimate.

If only one is outside, the sum of squared radii on its diagonal
is at least $1.5^2>2(1.01)^2$, impossible. Three outside are
collinear. If two outside are adjacent, one of the other two has
the same abscissa as the far point. If opposite and on the same
side, the midpoint lies outside the disk. If opposite and on
different sides, the diagonal is longer than $2(1.01)$.
This exhausts the cases.

## 5. Placing the loose corner on an arbitrary closest bridge

For two small initial trims take any closest pair $A_0,B_0$, in
order of increasing modulus. Rotate everything by $\pi$ if necessary
so $A_0$ belongs to the positive arm. The estimates from L330 §7 use
only the position and phase bounds of §3. In brief, at the larger
initial parameter $r$ compare the two available parameters $r$ and
$e^{\pi/\omega}r$ on opposite arms. This gives
$|B_0-A_0|\le .44|B_0|$. The endpoints tend to zero by simplicity.
Writing $b=B_0/A_0$, the phase comparison then gives
$$
 1.34<|b|<1.79,\qquad |b-1|<.8,\qquad
 \frac{d}{dt}F(A_0(1+t(b-1)))<-.2,\quad 0\le t\le1 .
$$
The modulus increases and the phase lift decreases from near zero
to near $-\pi$. Thus the segment meets $P(s_*)W_0$ for a unique
$s_*>0$ in this phase passage. The intersection stays a fixed
fraction of the length away from both ends, by the strict margins
on $F(W_0)$ and a uniform upper bound on the phase speed from
$|b-1|<.8$ and $|1+t(b-1)|\ge1$.

Take the two consecutive grid values bracketing $\log s_*$
and choose the **farther** one $\log s_j$, so
$$
 .80\kappa\le|\log(s_j/s_*)|\le1.60\kappa.
$$
In coordinates divided by $P(s_*)$ let $T$ be a unit vector along
the bridge and $v=(1+i\omega)W_0$. Since
$dF_{W_0}(T)=\det(v,T)/|W_0|^2$ and the divided length is at most
$.8|W_0|$, we have
$$
 .25 |W_0|\le|\det(v,T)|\le D|W_0|.
$$
Now divide the original picture by $P(s_j)$, translate $W_0$ to
zero and scale by $1/\kappa$. Write the resulting bridge line
as $\nu\cdot w=d$ with unit normal $\nu$. Taylor expansion gives
$$
 |d|=|\det(v,T)|\,|\log(s_j/s_*)|/\kappa+O(\kappa),\qquad
                   .015\le |d|\le1.30<\sqrt2 .                \tag{1}
$$
Indeed the lower leading bound is $.25\cdot .087\cdot .80$ and
the upper one is $9.06\cdot .088\cdot1.60$. The transverse speed
bound and $|B_0|-|A_0|>.34|A_0|$ also keep every bounded portion
of this line inside the open segment for small enough $\kappa$.

In the coordinates divided by $P(s_j)$ write
$$
 X=X_0+\kappa p,\qquad Z=Z_0-i\kappa z,\qquad
 Y=1+\kappa y,\qquad W=W_0+\kappa w .
$$
The clockwise rotation of $(X,Z)$ to $(W,Y)$ gives exactly
$$
 y=(1+i)(p-z)/2,\qquad w=(1-i)(p+z)/2.                        \tag{2}
$$
In the circular limit the variables $p,z$ range independently
over circles of radii $1,\lambda$ centered at zero. For $\lambda=1$
first use $p=z$. Then $y=0$ and $w$ runs over the circle of
radius $\sqrt2$. By (1) the line cuts it transversely at two
nonantipodal points. In fact for the unit normal $e$ to the tangent
$1+i\omega$ at $Y_0$, writing $b_*=\sqrt{2-d^2}>.55$, we have
$$
 w_\pm=d\nu\pm b_* i\nu,\qquad
 \max_\pm |e\cdot w_\pm|^2
 \ \ge\ d^2(e\cdot\nu)^2+b_*^2(e\cdot i\nu)^2\ \ge\ .015^2.
$$
Use the better point. Varying the arguments of $p,z$ together
gives $(\dot w,\dot y)=(iw,0)$. Varying them oppositely gives
$(0,-w)$. Thus the two scalar normal constraints on $w$ and
$y$ in these variations have absolute Jacobian determinant at
least $.55\cdot .015$, since $|\nu\cdot iw|=b_*$. With $d=0$
both intersections could instead lie on the tangent, explaining
the farther grid choice.

Here are the uniformity details for replacing the circles by actual
laps. Use a third variable $a$, imposing
$$
 y=(P(e^{\kappa a})-1)/\kappa,\qquad |a|<.03.
$$
At $\kappa=0$ use $(1+i\omega)a$, so the three real equations
including the bridge equation have invertible derivative in
the two angles and $a$ at the chosen root. The bound on $a$ keeps
$Y$ inside the untouched window of §3. Local angular coordinates
may be lifted to bounded intervals of real spiral times, accounting
for the fixed frame rotations and the reflection at $Z$. The
implicit function theorem and finitely many smaller compact
charts still covering the line data in (1) allow these choices, with a positive lower bound
on transversality, for one fixed $\lambda<1$ sufficiently close
to one and all sufficiently small admissible $\kappa$. Fix such
a $\kappa$.

On either leg $U$ or $V$ substitute the lifted times plus $2\pi n$
at $X$ and plus $2\pi m$ at $Z$. The spiral equations are uniformly
$C^1$ close to the circular ones as $n,m\to\infty$, provided
$N_j-n,N_j-m\to\infty$ too. Thus each of the four choices of
legs gives a nearby transverse solution with errors $o(1)$ in
the lifted parameters, uniformly on the chosen charts. Its $W$
is in the open segment. The old corners have radii $>.63s_j$,
whereas $|B_0|<.17s_j$ since $|W|<.09s_j$ in original lengths
and $|b|<1.79$. The parameter errors of §3 therefore leave
**all three** beyond the final trims. No cyclic traversal order is
required.

## 6. Controlling the turn and area between the coils

Take the traversal used for the joint test in [A305](turncalm.md)
and a single lift across the capped patch. Both bridge endpoints
have bounded coil depth by the return-turn comparison of A307 §2.
Indeed a point at spiral time above $6\pi$, or at the terminal
connector, is strictly nearer its own module center than **every**
point on $V$ with $2\pi\le t\le4\pi$, since $4\pi+2<6\pi$.
Preserve this inequality at the connector roundings. This whole
outer turn occurs toward increasing arm parameter from the deep
point and is available in the initial trim. The opposite endpoint
is far outside the module by the bound on $|b|$. On the ray from
the center toward that endpoint, a point of the outer turn would
give a shorter pair. Reflection changes nothing. At the two bridge
joins the one-sided tangents cannot be opposite, since moving into
the retained arm toward the other endpoint would decrease distance.
Use the short turns there.

In the part spanning the four corners all radii are comparable
to $s_j$. Thus there are $O_\kappa(1)$ windows, uniformly in $j$.
The base pieces have total length $O_\kappa(s_j)$ and bounded net
turn by the derivative bound and the bounded change of log parameter.
Each complete module has bounded net turn and primitive increment
$O_\kappa(s_j^2)$ independently of its number of turns. More
precisely, relative to its straight entry the estimates at spiral
time $t$ for a module of physical scale $\eta$ and center $C$
are
$$
 \begin{split}
 \Delta\alpha &=\sigma t+O(1),\\
 \Delta f &=\sigma\eta^2 t/2+
       \tfrac12\det(C,\Delta\gamma)+O(\eta^2),
 \end{split}                                                   \tag{3}
$$
with $\sigma=+1$ at the $X$ family and $-1$ at the reflected $Z$
family. These are (2) of A307 and its reflection. The errors in
the two radial area densities relative to $1/2$ are integrable
over the positive half-line. The centered connector is radial.
The tangent angle on the spiral is its signed angle plus a bounded
offset, and the return unwinds the incoming turn. The four roundings
use graph charts and can have total length less than $\eta$.
These facts give (3) with the **same sign on both legs**. Reversing
the traversal adds a constant $\pi$ to directions and leaves
differences of primitives between named points unchanged.

Write $B=[f]$ and $\mathcal T=[\alpha]$ with brackets in the order
$W+Y-X-Z$. Put $m=n+\ell$ with $\ell$ integral. The endpoint bound
and (3) give
$$
 B=-\pi\mu_j^2\big((1-\lambda^2)n-\lambda^2\ell\big)
           +O_\kappa(s_j^2),\qquad
 \mathcal T=\mathcal T_0+2\pi\ell+o(1).                        \tag{4}
$$
Here $\mathcal T_0=O_\kappa(1)$ may depend on the cap, chart and
legs but is independent of $n,m$. To specify this lift, on each
chosen leg write the tangent angle as $\sigma t$ plus a constant
and the argument error from the radial derivative, which tends to
zero. The constant includes the frame, traversal direction and
whole turns dictated by the lift. By (3) its difference from the
local entry angle is bounded. Use the bounded angular parameters
at the circular solution of §5, dropping the radial derivative
error and the lap multiples. Use the circular solution's $Y$
direction on the original arm and the bridge direction for $W$
on the same lift. This defines $\mathcal T_0$. The uniform errors
from §5 then give the $o(1)$ in (4). In particular the second
leg cannot be assigned the negative of its actual depth to
manufacture a cancellation.

## 7. The sign, integer and area simultaneously

At the circular solution use the positive traversal directions
at the inputs and outputs as diagonal unitary matrices $U_0,V_0$,
and put
$$
 R=\tfrac12\begin{pmatrix}1-i&1+i\\1+i&1-i\end{pmatrix},
 \qquad H=V_0^* R U_0 .
$$
The real determinant $\det\operatorname{Im} H$ is nonzero by
§5. Indeed projecting the input variations under $R$ onto the two
output normals gives this matrix in unit frames, exactly the two
normal constraints there. Switching the leg at $X$ reverses its
circular tangent and flips the determinant. Fix the leg giving
**negative** determinant. Its magnitude is bounded below on the
finitely many compact chart pieces. The actual determinant stays
negative at deep solutions.

Now $\det H=\exp(-i(\pi/2+\mathcal T_0))$ cannot equal $-1$.
A unitary matrix of determinant $-1$ has form
$\left(\begin{smallmatrix}a&b\\\bar b&-\bar a\end{smallmatrix}\right)$
and the determinant of its entrywise imaginary part is
$(\operatorname{Im}a)^2+(\operatorname{Im}b)^2\ge0$. Compactness
therefore keeps $\mathcal T_0+\pi/2$ uniformly away from odd
multiples of $\pi$. For any integer $k$ choose the unique $\ell$
giving
$$
           |\mathcal T_0+\pi/2+2\pi\ell-2\pi k|<\pi .
$$
The margin is uniform, $\ell=k+O_\kappa(1)$ and (4) preserves
the strict inequality at the actual square.

Use either $k=0$ or $k=-\lfloor\sqrt j\rfloor$. With the given
area $A$ choose $n$ nearest to
$$
 \frac{A(q_*-k)}{\pi\mu_j^2(1-\lambda^2)},\qquad m=n+\ell .
$$
Both go to infinity and both are $o(N_j)$. Hence all deep-solution
estimates apply. Equation (4) now gives
$$
 B=A(k-q_*)+O_\kappa\big((1+|k|)s_j^2\big),\qquad
                   q=k-B/A\longrightarrow q_* .
$$
Eventually $0<q<1$. Thus the very integer forced by the area is
the one used in the turn inequality. This gives the two conclusions
of §1 with the actual signs at the same square. Equal radii would
lose the $(1-\lambda^2)n$ term and this tuning would fail.

## 8. Sides, closure and the remaining escape

Close the arms near radius two as in L330 §9 with a square on the
closing arc. The smoothed loop is regular away from zero. Use a
local patch with room beyond the last insertion and below the closing
joins. The capped loops are simple for late trims by minimality and
compact separation. Their areas tend to the positive area of the
original loop as in A305 §1, so the permitted area range applies.

For equal initial trims symmetry gives two distinct minimizing
pairs since the endpoint radii are unequal. The $W$ points have
phases uniformly near $F(W_0)$ and $F(W_0)+\pi$ respectively
by §5. Paths of constant phase to a fixed circle above the
insertions and below the closing joins miss both arms by §3.
On this circle the two transverse crossings separate the paths'
endpoints, so the loose corners are on opposite sides of the
original loop. This argument locates the loose corners. It does
not require that the entire bridges avoid the initially discarded
portions.

Finally cut at $s_j$ on each arm and restore the flattened path
to zero in place of **all** inward modules. The cuts are in gaps
by §3. The replacement has finite length by the uniform speed
bound, lies in a shrinking disk and is simple with the retained
arms by §4. That section also excludes every square on this capped
local patch. No common empty radial annulus between successive
coil disks is required. Thus even shortest bridges carrying
candidates at every depth on both sides coexist with turn-calm
tails.
