# A307 · Counting turns on the opposite-arm bridges

Status: Proof draft

## 1. The conclusion and the choice of parameters

The controls [C44](twincoils.md) and [C45](coilchain.md) can be
made with the following additional property. Make the two preliminary
cuts independently and choose **any** closest pair, then trim to the
minimizers. On the patch with this straight bridge every square passing
the area and turn bound of [L247](graded.md) has real alternating sum
$O(r^2)$, where $r$ is the greater final cut radius. In particular
these bridges are [turn-calm](turncalm.md). The estimate is uniform
in the cuts and in the labels, with a constant depending on the
fixed example. We specialize the allowed rate and spacing in §5.
We do not assert this for every spacing in the earlier constructions.

Thus even the shortest bridges suffice to rule out these local models
at the sole exceptional point of a square-free loop. The models
themselves are square-free **patches**. Their closing arcs contain
a square. On the patch we count only squares using the replacement,
with all four corners on the patch. For a hypothetical square-free
loop, every square on a late capped approximation lies there by
compactness.

The particular witnesses in the original arguments are easier.
For C44 they fail at large sum regardless of the extra spacing
choice. For C45 we give the barrier a controlled tangent lift in §7.
The conclusion for *all* squares here concerns closest bridges.
On a general crosscut a triple from C45 might even be deleted
by the trim.

## 2. What the joint test pays for a lap

Write $B=f(W)+f(Y)-f(X)-f(Z)$ and
$\mathcal T=\alpha(W)+\alpha(Y)-\alpha(X)-\alpha(Z)$ in the notation
of L247, with real primitives and lifted tangent angles along the
capped patch. The area $A$ of the whole approximating loop is bounded
below by some $A_*>0$. Equivalently we can test the patch for any
period $A\ge A_*$. Changing an input diagonal negates the alternating
sums. A lap change at a vertex shifts the two sums consistently.
The necessary estimates, for the **same** integer $k$, are
$$
 k=B/A+c/\pi,\qquad 0<c<\pi,\qquad
 |\mathcal T+\pi/2-2\pi k|\le\pi .
$$
In particular
$$
 |\mathcal T|\le 7\pi/2+2\pi|B|/A_* .                         \tag{1}
$$
We use this weaker inequality throughout, so the exclusions apply
with the extra determinant sign of L247 as well. At corners we allow
the full closed interval of the short signed turn. Either orientation
of the local arc is harmless in (1), since reversing the traversal
adds a constant half turn to the tangent lift and leaves primitive
differences between fixed points unchanged.

Use the smoothed [L72 module](interleaved.md) of A301 §4 and
its translates, rotations and positive dilations by $\mu$ about a
center $C$ (also its copies under negation). All coils have the
same handedness. Along a module assign a nonnegative depth $t$
equal to its angular parameter on each spiral, $2\pi N$ on the
terminal join and zero outside. Keep the adjoining values up to
a bounded error across the small smoothing intervals. In particular
$t$ can jump by $\pi$ at the entrance. Measure increments relative
to the straight entry of the module, comparing at the actual point
$P$. They obey
$$
 \alpha(P)-\alpha_{\rm in}=t+O(1),\qquad
 f(P)-f_{\rm in}=\tfrac12\mu^2 t+
          \tfrac12\det(C,P-P_{\rm in})+O(\mu^2).               \tag{2}
$$
The constants are independent of $N$. On the increasing spiral
the derivative direction differs from $t$ by a bounded continuous
offset. On the decreasing one use the reversed direction and the
same terminal value of $t$, so the turn unwinds. The four rounded
corners are in graph charts with bounded angular ranges. For the
area, in coordinates of the module the radial error
$(1+\exp(-100e^s))^2-1$ is integrable on the whole positive
half-line. Thus the primitive differs from $t/2$ by a bounded
constant on the way in and back. The radial join has zero centered
integral. Smoothing can be confined for each fixed $N$ to four
pieces of total old and new length below one. Translating the center
contributes the displayed endpoint difference. A whole module thus
has bounded net turn and net integral $O(\mu^2+|C|\mu)$.
In particular counting the return with a *negative depth* would
give the wrong tangent lift.

Use the active part of a module inside radius $1.01\mu$ about its
center. We choose the rounding inside that radius, retaining the
specified turns and the outer straight lines. Outside that ball
the module position lies on the straightened model. We can put
$t=0$ there.

For **every** closest pair both bridge endpoints have bounded depth.
Indeed, if one endpoint is at depth greater than $6\pi$ in its
module, its distance to the center is less than the smallest radius
of the preserved return turn $2\pi\le t\le4\pi$, by the shift of
two radians. The rounding at the terminal join can be chosen to
preserve this strict inequality. That whole earlier-index return
turn is still available in the preliminarily retained arm, since it
comes **later** in the order outward from the tip. The other endpoint
is outside the module ball by the protection in A301. The ray from
the center toward that other endpoint meets the available turn at
a point strictly closer to the other endpoint, a contradiction.
The short-turn convention at the two bridge joins is legitimate.
The retained direction away from either cut cannot point into the
segment, by minimality.

Now use the shortest-bridge geometry of [A299](closestbridge.md).
There is exactly one interior bridge vertex $W$ and three retained
points $X,Y,Z$ with $Z-Y=i(Y-X)$. The geometric argument there uses
only square exclusion on the patch and the distance between its
retained arms. By A301 §7 the endpoint radii are between $r/1.79$
and $r$, and $|W|$ is between them. Retained radii are bounded
below by a fixed positive multiple of $r$, by the assignment of
parameters in A301 §5. We show in §3 that all the old radii are
also at most $Cr$.

For fixed spacing the resulting band meets only a bounded number
of modules, independently of depth. This holds also for all
intervening portions between the cuts and the old vertices since
position radius and arm parameter have uniformly bounded ratio.
On the flattened portions the tangent differs from the model
tangent by $O(\kappa)$, and the length in this range is $O(r)$.
Thus, with depth zero off the active parts and $\mu_i$ the module
scale at vertex $i$ (zero off them), (2) yields
$$
 \begin{aligned}
 \mathcal T&=t_Y-t_X-t_Z+O(1),\\
 2B&=\mu_Y^2 t_Y-\mu_X^2 t_X-\mu_Z^2 t_Z+O(r^2).
 \end{aligned}                                                   \tag{3}
$$
We may reverse both signs for the other diagonal. The same estimates
hold on the initial corners of a bridge with the tangent intervals
allowed above, even when a vertex is at a cut.

For C44 the exhibited $X,Z$ are always in gaps between windows.
From (1) and (3) we get $t_Y\le C+C r^2t_Y$, hence $t_Y=O(1)$ for
a passing witness. In particular every witness whose absolute sum
stays bounded away from zero eventually fails. A separate issue is
what other triples might complete on that bridge.

## 3. The normalized model triples

We will choose $\omega=\omega_0+\epsilon^2$ as in A302 and then fix
one sufficiently small $\epsilon>0$. In the next three sections
all the estimates for choosing the parameters are uniform as
$\epsilon\to0$. Normalize the three old vertices by the spiral
similarity at their greatest radius. Every subsequential limit is
on the two opposite model arms at $\omega_0$, including their common
zero. A nonconstant triple cannot have a zero vertex. For $Y=0$
this would require two neighbors at equal radius a quarter turn
apart. For $X=0$ or $Z=0$ two radii would be in ratio $\sqrt2$
with phase-angle difference $\pm\pi/4$. Thus $2=q^n$ for a positive
integer $n$, where $q=u/(1-u)$ is from A301, an impossibility because
$q$ is not an algebraic integer. Indeed its primitive irreducible
polynomial is $2q^3-2q-1$, by substitution and the rational root
test. The missing $W$ cannot be zero either, again by the equal
radii test. A collapsed triple has common radius one and $W$ there
as well. Compactness now gives the asserted bound by $Cr$ in §2.

Divide a limiting triple by $Y$ and write its vertices as
$x,1,z$, with
$$
 x=(1-i)+iz,\qquad z=\pm\exp((1+i\omega_0)\ell),\qquad
 F(x)=0\bmod\pi .
$$
Here and below $F$ uses the rate under discussion. With local lifts
the last residual has derivative in $\ell$ equal to
$(1+\omega_0^2)(\Re z-\Im z)/|x|^2$. Its only possible singular
root is the A301 fold. To see this put $z=(1+i)v$ and
$x=(1-i)(1-v)$, $v$ real. Then
$$
       \sqrt2\,v=\pm q^{1/2+2m},\qquad
       \sqrt2(1-v)=\pm q^{-1/2+2n}
$$
with integers $m,n$. Add and multiply by $\sqrt q$, then use the
known fold to replace $\sqrt{2q}$, obtaining
$$
              \pm q^{1+2m}\pm q^{2n}=q^{-1}+q^{-2}.
$$
The largest exponent must match on both sides, or clearing negative
powers gives a monic integer polynomial up to sign. Thus $1+2m=-1$
and $2n\le-2$. The sign at the odd exponent is positive by size.
The remaining term must also match, so $v=u$.

All other roots are simple and the fold is quadratic by A301.
The allowed normalized shapes lie in a compact range avoiding zero,
so there are only finitely many of them. This includes the collapsed
shape $x=z=1$, a simple root.

## 4. When all three old points may move

Put $D_0=\sqrt{1+\omega_0^2}$. Each actual point in an active
module has phase error at most $(1.01D_0+o(1))\kappa$ by
differentiating $F$ at its center in normalized coordinates. Its
log radius differs from that center's by $O(\kappa)$. The other
points have phase error $O(\kappa^2)$ by straightening. For a
simple limiting root the implicit function theorem therefore gives
an $O(\kappa)$ error in each of the two ratios
$$
                 L_X=\log|X/Y|,\qquad L_Z=\log|Z/Y|
$$
relative to the corresponding **unmodified** root at the current
rate. For the collapsed root those reference values remain zero.

At the fold the derivative loss matters. Use the labels of A302
for its two branches. Divide by the spiral similarity at $|Y|$
with a common negation as needed, and now write
$$
 Y=e^{ib_Y},\qquad Z=-P(e^\ell)e^{ib_Z},\qquad X=(1-i)Y+iZ .
$$
The residual is $E=F(X)-\pi-b_X$, for errors $b_i$ as above.
At the fold the three phase derivatives, in the order $Y,X,Z$,
are
$$
                  1+q,\quad -1,\quad -q.
$$
Indeed $(1-i)/X=1/(1-u)$ and $Z/X=iq$. Use $M$ from A302 §3
on the plus branch. For $h$ of order $\epsilon^{3/2}$ and
$\kappa=h/(\lambda M)$, $\lambda=1$ or $1.45$, we have
$M\asymp1/\epsilon$, so $\kappa=o(\epsilon^2)$. On both branches
the changes from the unmodified log ratios satisfy
$$
 \begin{aligned}
 |\Delta L_X| &\le
 \left(2.02\,\frac{2u-1}{2(1-u)}+o(1)\right)M\kappa,\\
 |\Delta L_Z| &\le
 \left(2.02\,\frac{2u-1}{2u}+o(1)\right)M\kappa .               \tag{4}
 \end{aligned}
$$
Here is a uniform justification. Substitute
$b_i=\epsilon^2 d_i$ and $\ell=\ell_0+\epsilon v$, divide $E$
by $\epsilon^2$ and use the analytic substitution of A302 §2.
The two limiting roots in $v$ at $d=0$ are simple and opposite.
All nearby solutions in the original chart have bounded $v$ by
the nonzero quadratic term and $b_i=o(\epsilon^2)$, hence belong
to these branches. The absolute value of $E_\ell$ is asymptotic
to the same positive constant times $\epsilon$ throughout
$|b_i|\le(1.01D_0+o(1))\kappa$. Differentiating implicitly gives
$\partial_{b_i}\ell=-E_{b_i}/E_\ell$. The direct derivatives at
fixed $\ell$ stay bounded. The partial derivatives in $\ell$ of
$L_X,L_Z,\log|W|$ tend to $-q,1,2u/(2u-1)$ respectively, and
$$
 M\sim \frac{2u}{2u-1}\frac{(1+q)D_0}{|E_\ell|}.
$$
The sum of the three absolute phase derivatives tends to $2(1+q)$.
Integration along the segment of errors gives (4). In particular
each change is less than $.20h$ for small enough $\epsilon$,
including simultaneous perturbations of all three points.

## 5. A spacing that works for every triple

For both original constructions we can choose
$h\in[\epsilon^{3/2},2\epsilon^{3/2}]$ satisfying
$$
 \begin{split}
  \operatorname{dist}(L_i^\pm,h\mathbb Z)&>.25h
                 \qquad(i=X,Z),\\
  \operatorname{dist}(L_i^j,h\mathbb Z)&>\delta h
                 \qquad\text{for the simple roots with }L_i^j(0)\ne0 .
 \end{split}                                                    \tag{5}
$$
Here all $L$ values are at the unmodified roots for the current
rate, the argument $0$ in $L_i^j(0)$ denotes $\epsilon=0$, and
$\delta>0$ is a fixed small number. Take $\lambda=1$ to keep the
original A301 sizing, or $\lambda=1.45$ for A302. The first line
strengthens their original spacing requirements.

Indeed put $T=1/h$, varying on
$[\epsilon^{-3/2}/2,\epsilon^{-3/2}]$. From the expansion of the
roots in §4, for some fixed $v_0>0$ and up to branch interchange,
$$
 L_Z^\pm=-\tfrac32\log q\pm v_0\epsilon+O(\epsilon^2),\qquad
 L_X^\pm=-\tfrac52\log q\mp qv_0\epsilon+O(\epsilon^2).
$$
A fixed positive fraction of this interval puts the three phases
$$
            \left(\tfrac12 T\log q,\ v_0\epsilon T,\
                       qv_0\epsilon T\right)\pmod1
$$
in a small fixed box about $(1/2,0,0)$. In fact their normalized
interval measures converge to uniform measure on the three-torus.
For any nonconstant integer character the frequency times the
interval length diverges in absolute value, since $q$ is irrational.
Averaging that exponential gives limit zero. Approximation of a
continuous nonnegative bump inside the box by trigonometric
polynomials proves the fraction bound. Make the box sufficiently
small and use $\epsilon^2 T=o(1)$ to get the first line of (5).
Each forbidden condition in the second line removes a fraction
$2\delta+o(1)$ by periodicity. There are finitely many, so choose
$\delta$ small enough and then $\epsilon$ sufficiently small.

For A301 one can still avoid the countable exceptional rates before
choosing $h$. Alternatively the uniform square exclusion of A302 §4
applies for either fixed $\lambda$ because $\kappa=o(\epsilon^2)$
and $h/\kappa\to\infty$. Fix these parameters henceforth.

## 6. The other squares on every closest bridge

If $Y$ and one of $X,Z$ are in active modules, the log ratio of
those two radii has distance $O(\kappa)$ from $h\mathbb Z$. This
rules out both fold branches by (4) and (5). At a simple root the
same comparison rules out every log ratio whose limit is nonzero,
since $\kappa=o(h)$. A ratio with logarithm tending to zero has
reference logarithm $O(\epsilon^2)$ by smooth dependence on the
rate at a simple root. That too is $o(h)$. The two center indices
must therefore be equal. The finiteness and compactness in §3
ensure these exclusions hold simultaneously for all triples when
the fixed parameters are chosen sufficiently small.

There are now two cases in (3).

* If $Y$ is inactive, all active terms have the same sign in
  $\mathcal T$. Hence $|B|\le C r^2(1+|\mathcal T|)$.
* If $Y$ is active, every other active term comes from a module
  of **exactly the same scale**, including the case of multiple
  vertices in one module. Factoring that common square scale out
  of (3) gives the same estimate.

Together with (1) this bounds $|B|$ by $O(r^2)$ on every passing
square. In particular no cancellation with unequal lap areas was
silently discarded. Ruling out such cancellation is exactly where
the additional spacing was used. Comparison to the real primitive
in [A305](turncalm.md) gives the claimed conclusion.

## 7. The displayed hits for arbitrary crosscuts

For the crosscuts in [A302 §§5–8](coilchain.md) the old triple has
only one active point, but a long passage could itself carry large
turn. We explain how to choose the first hits in that proof so
their large sums fail the turn test as well. Assume the test path is
a regular smooth arc or a finite piecewise regular arc with ordinary
short turns, including nonopposite one-sided directions at both
joins with the retained arms. Bare rectifiability does not supply
a continuous tangent lift. If a triple is discarded by trimming, the hit is
only a test of an old triple with a passage prefix, and there is
no square on the replacement to which L247 would apply.

**Making the chain radial.** In the half-turn construction A302 (3)
restrict to the interval about $\pi$ modulo $2\pi$ on which
$|\sin t|\le .9$ and $\cos t<0$. The endpoints still suffice
in the crossing argument since $.9>1.45/2$. On this interval each
image has strictly monotone log radius. Indeed the derivative of
the first scaled coordinate is
$\pm (\operatorname{Im} V)'(t)/1.45+o(1)$ uniformly, by the
uniform derivative estimates of §§2–3 of A302 and the bounded
turn speeds. The displayed derivative of $\operatorname{Im} V$
is negative and bounded away from zero on this interval since
$|\cos t|\ge\sqrt{.19}$ and the radial derivative on retained
turns is below $.001$ in magnitude.

The log radius at a crossing differs from the midpoint of the
two log centers by $o(h)$, by the same invertible system used in
A302 §5. Consecutive such midpoints differ by $h/2$, including
ties of centers. Thus the pieces between successive crossings join
into a simple graph over log radius, with the angular margins and
length estimates of A302. No loop erasure is needed. On any
outward-oriented piece its lifted tangent is within $\pi/2$
of the lifted polar angle. At a join, both tangent choices are
in that open semicircle, so the short turn preserves the same
bound. The graph stays in a fixed strip in the phase coordinate,
which gives a total signed turn $O(1+|\log |W||)$ from a hit $W$
back out to a clean circle as in A302 §7.

**The prefix.** Write $j$ for the window of the turn at the hit,
so $|\log |W||=O(1+j)$ at our fixed spacing. Follow the incoming
arm from the clean circle to the start of the test, follow the
test to the first hit, then return by the barrier and a circular
arc as in A302 §7. This is a Jordan curve. The turning theorem
and the barrier estimate bound the **combined** turn of the incoming
part and test prefix by $O(1+j)$, regardless of how often either
winds separately. If a join between these parts and the return is
tangent in opposite directions, cut off a sufficiently small disk
there and connect its two incident ends by a chord. For two regular
germs distance to the join is strictly monotone sufficiently near
it, and the remaining compact portion misses the disk. The chord
introduces at most two bounded turns. Pass to the limit. Only a
bounded number of such cuts is needed. If $W$ is a corner of the
test, allowing its whole tangent interval costs at most another $\pi$.

Suppose the three old vertices are retained. Write $r$ now for
the maximum radius of the test arc. Use local lifts across the cap,
starting from the incoming clean point $c$. The combined primitive
from $c$ to $W$ is $O(r^2)$ by A302 §7. From $c$ to its opposite
clean point $d$ the cap has net turn $O(1)$ and primitive $O(r^2)$,
by closing with the clean circle and applying the turning and area
theorems. The three old radii are comparable to $s_j$, and
$s_j\le |W|/.08\le r/.08$. Each old point can therefore be reached
from its own clean point along the old arm, crossing $O(1+j)$
modules between these scales. The intervening radii are at most
$Cr$. The complete modules have total net primitive $O(r^2)$ by
geometric summation, and the flattened path contributes the same
bound. Use (2) at the one active vertex, the pivot. This gives
$$
             |\mathcal T|=t_Y+O(1+j),\qquad
             |B|\le C r^2+C\mu_j^2 t_Y .
$$
Thus a passing hit would require $t_Y=O(1+j)$ and
$|B|=O(r^2+(1+j)\mu_j^2)\to0$. If the test stays outside the
disk of radius $r/5$, the ratio of the scales is bounded, so
the number of modules and the barrier turn are even $O(1)$.
Then $|B|=O(r^2)$ for a passing first hit. In particular the
hits selected for divergent absolute sums in A302 §8 fail the
joint test. This argument does not exclude other hits on an
arbitrary replacement. The all-squares argument in §6 used the
straight bridge and its three retained vertices.

**Endpoint cusps in the shallow case.** For A302 §8 we can also
allow opposite one-sided directions where the passage joins an
arm, keeping regular one-sided germs. All old vertices here are
strictly beyond the cuts by the $1.4r$ bound, and the meeting $W$
is interior to the test. No direction at such a cusp is being
tested. In coordinates along the common ray pointing away from
the cusp, the two germs are graphs over $x>0$ with a strict
vertical ordering. All ordered secants near the join miss one
fixed vertical ray. Indeed only pairs with equal abscissas could
give a vertical direction, and their vertical differences have
fixed sign. Thus the lift through this join costs at most $2\pi$.
To see the same bound in the turning-theorem argument, truncate
the two germs at the same small abscissa and join by a vertical
segment. The segment is simple with the remaining arc for
sufficiently small truncations by compact separation and the
graph property. Its turns cost at most $2\pi$. Only two such
joins are involved, so the bounds at the retained vertices
and at the first hit are unchanged up to a bounded error.
