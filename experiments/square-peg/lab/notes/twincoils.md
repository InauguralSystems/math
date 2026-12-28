# A301 · Coils on opposite arms defeat every shortest bridge

Status: Proof draft

## 1. What the control tests

There is a compact Jordan arc through zero, smooth and regular elsewhere,
containing no positive square in any labeling. Trim each arm at any
positive parameter, independently, discarding the part nearer zero in
traversal order. Take **any** [closest pair](closestbridge.md) between the
two retained pieces. Trim again to that pair and connect them by the straight segment.
As both initial trims tend to zero, the supremum of
$$
                 |\Phi|=|f(X)+f(Z)-f(Y)-f(W)|
$$
over squares $XYZW$ on this capped arc tends to infinity. Here
$f$ integrates $\lambda=(x\,dy-y\,dx)/2$ along the capped arc.
In the squares we construct, $W$ is in the open segment, $Y$ is
on one retained arm, and $X,Z$ are on the other. The three old
corners lie strictly beyond the final trims.

In fact the construction works for **every** sufficiently small segment
joining opposite arms with
$$
                 |B-A|\le .44\max(|A|,|B|).                    \tag{1}
$$
Take the trimming points to be $A,B$. For the primitive on a
concatenation use the indicated occurrences in the traversal.
For each fixed period $a>0$, the values of $\Phi$ come within
$O(|B-A|^2)$ of every residue modulo $a$. We may also ask that
$|\Phi|$ tend to infinity in doing so. The local model can be closed to
a Jordan loop smooth off zero, with a square on the closing arc.
For symmetric initial trims at **every** sufficiently small depth,
two choices of closest bridge give loose corners on opposite sides
of that loop. Both bridges are actual crosscuts along a sequence
of depths.

**Limitation.** The same tip has square-free finite-length truncations
if we skip coils instead of bridging straight across. The example tests
the three retained corners and their alternating sums. It gives no
obstruction to calm tails in general.

## 2. The fold with phase difference fixed at half a turn

For $s>0$ and $z\ne0$ put
$$
 P(s)=s\exp(i\omega\log s),\qquad
 F(z)=\arg z-\omega\log|z|\pmod{2\pi}.
$$
Use the two arms $P$ and $-P$. Multiplication by $P(s)$ preserves
$F$. All angles below are in radians. Let
$$
 u^3+u^2+u=1,\qquad u>0,\qquad q=\frac{u}{1-u},\qquad
 \omega_0=\frac{\pi}{2\log q}.
$$
At $\omega_0\simeq8.9655867$ use
$$
 Y=1,\quad X=(1-i)(1-u),\quad Z=(1+i)u,\quad W=i(2u-1).
$$
Their radii in this order are about $1,.64532,.76889,.08738$.
The identity
$$
 2u^5-(1-u)^3=(2u^2-2u+1)(u^3+u^2+u-1)
$$
gives $|Z|=q^{-3/2}$ and $|X|=q^{-5/2}$. Thus $F(X)=F(Z)=\pi$.
Also $q^{13}(2u-1)<1<q^{14}(2u-1)$ by substitution at the
upper and lower ends respectively of $.54368<u<.54370$.
So $F(W)$ has a representative strictly between $-\pi$ and $-\pi/2$.

Use the construction of [L222 §§2–3](doublefold.md) with a change
of rate. Vary $Y$ near $1$ and put
$$
 Z=-P(e^t),\qquad X=(1-i)Y+iZ,\qquad W=X+Z-Y.
$$
These are square equations with $Z-Y=i(Y-X)$. Write
$E=F(X)-\pi$ with the lift vanishing at the displayed configuration,
$t_0=\log(\sqrt2 u)$. At $Y=1$,
$$
 E_t=(1+\omega^2)\operatorname{Re}(Z/X)
     =(1+\omega^2)\frac{\Re Z-\Im Z}{|X|^2}.
$$
At the fold,
$$
 E_t=0,\qquad E_{tt}=\frac{-2\omega_0 u(1+\omega_0^2)}{|X|^2}<0,
 \qquad E_\omega=-t_0 q-\log|X|>0 .
$$
The last formula uses $X_\omega=-t Z$ and $Z/X=iq$ there.
The strict local maximum therefore rises through zero as the rate
increases. For every sufficiently close $\omega>\omega_0$ there
are two nearby simple roots, by strict concavity and negative values
at the ends of a small fixed interval. Choose either branch.
Solve locally for $t=t(Y)$ and hence $X(Y),Z(Y),W(Y)$.

Write $R=\log|W|$, $H=F(W)$ using the negative lift above, and
$L_X=\log|X|$, $L_Z=\log|Z|$. All derivatives in the following
bounds include $t(Y)$ and are evaluated at $Y=1$. As the fold is
approached,
$$
 M=\|DR\|\longrightarrow\infty,\quad
 \frac{\|DH\|}{M}\to0,\quad
 \frac{\|DL_X\|}{M}\to\frac{2u-1}{2(1-u)},\quad
 \frac{\|DL_Z\|}{M}\to\frac{2u-1}{2u}.
$$
Indeed $Dt=-E_Y/E_t$ diverges in norm since
$\|E_Y\|=\sqrt{2(1+\omega^2)}/|X|$. The partial derivatives
at fixed $t$ stay bounded. At the fold
$W_t/W=2u(1+i\omega_0)/(2u-1)$, so $H_t=0$ and
$R_t=2u/(2u-1)$. Also $(L_X)_t=-q$ and $(L_Z)_t=1$.

Choose a rate in $(\omega_0,9)$ close enough that
$$
 M>1000,\qquad \|DH\|<.001M,\qquad
 \max(\|DL_X\|,\|DL_Z\|)<.11M.                                \tag{2}
$$
Keep $H$ strictly between $-\pi$ and $-\pi/2$, $|X|,|Z|$ between
$.63$ and $.79$, and $|W|$ between $.08$ and $.09$ on a small
closed neighborhood of $1$. The next step lets us choose the rate
subject to all these strict conditions.

## 3. Why the original arms may be square-free

The generic **two-parameter** choice of [L222](doublefold.md) alone
would not justify prescribing the phase difference $\pi$. Here the
single-arm argument of [C37 §2](spiralphase.md) works with period
$\pi$. We give the details.

A square on the union of the two full arms cannot contain zero. Its
two neighbors would have the same radius and differ by a quarter
turn, whereas distinct equal-radius points on this union are
antipodes. In any other square, antipodal opposite vertices would
again require a quarter turn at the same radius. Antipodal adjacent
vertices $v,-v$ would leave two vertices $v\pm2iv,-v\pm2iv$ with
common sign, equal radii and nonzero sum. Thus all four radii differ.

Divide by one vertex. Each normalized vertex still satisfies
$F=0\pmod\pi$. Write $z_j=1+c_j z$, with $c_j=0,1,1+i,i$ in
order, $z\ne0$, and $x_j=|z_j|^2$. If the circumcircle misses zero,
the reciprocal points lie on a circle and are noncollinear. The
three lifted phase equations for $j=1,2,3$ have rank two in $z$,
since the derivatives act by
$$
   v\mapsto\operatorname{Im}((1-i\omega)(1-1/z_j)v/z).
$$
The weights $(-1)^j x_j$ annihilate those columns by the identities
$\sum(-1)^j x_j=\sum(-1)^j\bar z_j=0$. Their pairing with the
rate column is $-\sum(-1)^j x_j\log x_j/2\ne0$ by strict convexity
and the distinct radii at equal pair sums. Thus solutions are isolated,
hence countable. If the circle contains zero, each $\arg z_j$ is
a multiple of $\pi/4$ by inscribed angles. Then each $x_j$ is an
integer power of $\exp(\pi/(2\omega))$, and equality of the opposite
sums gives a nonzero Laurent polynomial by distinctness. This again
excludes only countably many rates. Fix a remaining rate satisfying (2).

## 4. Smooth finite coils

Use the module of [L72 §§1–5](interleaved.md) with $N\ge4$ turns.
Its trace with the two exterior real rays is a simple piecewise
smooth line without squares. Its returning spiral runs in decreasing
$t$ and has the formula
$$
 V(t)=(1+\exp(-100e^{t+2}))e^{it},\qquad 0\le t\le 2\pi N.
$$
We need the turns with $2\pi\le t\le2\pi(N-1)$ intact.
We can smooth all four joins, retaining these turns, the original
line outside radius $1.5$ and square exclusion. The smoothing size
may depend on $N$.

Here is a justification. Each corner has nonopposite one-sided
tangents and is a Lipschitz graph in a suitable frame. In that frame
write the graph near the corner as a broken line plus a function
whose derivative tends to zero at the corner. Convolve the graph
with a smooth nonnegative even kernel of radius $\delta^2$ on
$|x|\le\delta/2$, using a smooth cutoff back to the original graph
on $\delta/2<|x|<\delta$ with derivative $O(1/\delta)$. Use
disjoint charts and let $\delta\downarrow0$. Simplicity holds by
the graph representation and compact separation. On any shrinking
interval about the corner the new graph differs from the convolved
broken line by a function of Lipschitz constant $o(1)$. Indeed the
derivative error from the remainder tends to zero, the broken line
is unchanged outside the kernel width, and the cutoff cost is
$O(\delta)$ by Lipschitz continuity.

If squares persisted along a sequence, at least two corners of each
would be in the bounded modified module since the rays are collinear.
The squares are bounded and must collapse by original square exclusion.
At a smooth point the local tangent cone excludes perpendicular sides.
At a corner scale the squares to unit side. Uniform Lipschitz bounds
keep the four abscissas separated, and the graph estimate puts the
limiting four points in convex or concave graph order, since the
convolved broken line is convex or concave. This is impossible.
The extreme abscissas of the square occur at opposite vertices, with
the other two strictly on opposite sides of their diagonal.

Use this rounded line between $-1.5$ and $1.5$ in the tangent
coordinate. It lies within radius two there. Only finitely many
corners need smoothing for each module.

## 5. Keeping both other vertices between coils

For a small $\kappa>0$ take logarithmic spacing $h=M\kappa$.
Choose $\kappa$ arbitrarily small subject to
$$
 \operatorname{dist}(L_X(1),h\mathbb Z)>.2h,\qquad
 \operatorname{dist}(L_Z(1),h\mathbb Z)>.2h.                    \tag{3}
$$
Indeed, as $1/h$ ranges over $[0,T]$, each excluded condition
occupies $.4T+O(1)$ by periodicity, since both logarithms are
nonzero. Their union leaves arbitrarily large admissible values.

Use $P$ on $0<s\le2$ and make insertions at
$$
  s_j=e^{-jh},\quad C_j=P(s_j),\quad \mu_j=\kappa s_j,\quad
  v_j=P'(s_j)/|P'(s_j)|,\quad
  N_j=\lceil j/\mu_j^2\rceil+4,\qquad j\ge1.
$$
Use the exact negatives of all positions on the other arm. As in
[L222 §4](doublefold.md), straighten the window
$|s/s_j-1|<20\kappa$ to the tangent line on its middle half. Add
$C_j+P'(s_j)(s-s_j)-P(s)$ times a fixed smooth cutoff equal to one
for $|s/s_j-1|\le10\kappa$, rescaled to the window. The changes
in position and derivative are $O(\kappa^2s_j)$ and $O(\kappa)$,
since $|P''(s)|=O(1/s)$. The flattened path has radial derivative
$1+O(\kappa)$. Substitute the rounded module of §4 in coordinates
$C_j+\mu_j v_j z$ between $z=-1.5,1.5$. Parametrize the replacement
on the deleted parameter interval. A smooth regular parametrization
matching the straight ends may be used by a smooth change of speed
on the interior of the interval.

The windows are disjoint since $M>1000$. The ball of radius
$9\kappa s_j$ about $C_j$ sees only that module and its straight
exits. Indeed the two ends of the straight core differ radially
from $s_j$ by more than $9\kappa s_j$. Other modules stay out by
spacing, and the opposite arm stays out by the fixed phase difference.
Every point of parameter $s$ differs from its original position by
$O(\kappa s)$, giving $O(\kappa)$ error in $F$. These facts give
a simple arc smooth off zero and continuous there, including
both arms and the tip. All bounds on positions and protection are
uniform in the number of turns and in the choice of any subset
of insertions.

For later use take a pivot on a preserved turn, normalized by $P(s_j)$.
With $v=(1+i\omega)/|1+i\omega|$ it becomes
$$
             y(t)=1+\kappa v V(t).
$$
As $|V|<1.01$, (2) and Taylor's theorem give
$$
 |L_X(y)-L_X(1)|,\ |L_Z(y)-L_Z(1)|<.12h,\qquad
 |H(y)-H(1)|<.002h.                                           \tag{4}
$$
The other old vertices $P(s_j)X(y),P(s_j)Z(y)$ are on the opposite
unmodified spiral. Their log radii stay at distance $>.08h$ from
$h\mathbb Z$ by (3). The entire straightening windows have log
half-width less than $21\kappa<.08h$. Thus the two vertices are
on unchanged portions for the whole family of turns. Each moves
within a single gap. This is why inserting coils on **both** arms
works here.

## 6. No squares on the modified tip

We spell out the uniformity of [L222 §5](doublefold.md). Suppose
there were positive squares along $\kappa\downarrow0$, allowing
arbitrary subsets of insertions. For greatest vertex radius $r$,
divide by $P(r)$. The normalized parameters $s/r$ are bounded, and
$P(s)/P(r)=P(s/r)$. Thus a subsequential limit lies on the full
original arms with zero. By §3 it collapses at a point of modulus
one. All vertices eventually belong to the same arm, with normalized
parameters tending to one.

If no vertex is in a module, secants on the normalized flattened
path over this shrinking parameter range lie in a double cone of
half-angle less than $\pi/4$ by the derivative estimate. Otherwise
use a module containing a vertex, negate if necessary and divide
instead by $P(s_j)$ at its center. Here $s_j/r\to1$. Move each
module vertex temporarily to its own center, a displacement at
most $(2+o(1))\kappa$ in this normalization. The resulting four
points lie on the flattened path, which in the tangent frame at
parameter one has slope $o(1)$ over their parameter span.

A square has equal widths $w$ in the two coordinate directions.
After the moves the horizontal width is at most $w+(4+o(1))\kappa$
and the vertical width at least $w-(4+o(1))\kappa$. The slope
bound gives $w\le(4+o(1))\kappa$. Thus every vertex was within
$2\kappa+\sqrt2 w<9\kappa$ of the chosen center. The protected
ball and §4 exclude such a square. This proves square exclusion
for every sufficiently small admissible $\kappa$, uniformly even
if we omit any collection of modules.

## 7. Why all closest bridges work

Let $r$ be the larger of the two initial trim parameters in §5,
without identifying parameters inside modules with actual radii.
The points of parameters $r$ and $e^{\pi/\omega}r$ on opposite
arms are both available for small $r$. Before modification they
lie on one ray, at distance $(e^{\pi/\omega}-1)r<.43r$.
Afterwards the distance changes by $O(\kappa r)$. Every minimizing
pair has larger radius at least $(1-O(\kappa))r$, so satisfies (1).
Its endpoints tend to the tip by compactness and injectivity. The
open segment misses the retained pieces by minimality.

Take any sufficiently small segment satisfying (1), naming the
endpoint of smaller radius $A$. Negate everything if necessary
so $A$ is on the positive arm. Write $b=B/A$, $m=|b|$,
$\theta=\arg b$ in $(-\pi,\pi]$. The inequality $|1-1/b|\le .44$
gives $1\le m\le 1/.56<1.79$ and $|\theta|\le\arcsin(.44)<.46$.
By the endpoint phases, taking their errors below $.01$ each,
$$
         |\theta-\omega\log m+\pi|<.02 .
$$
Indeed this difference before adding $\pi$ is within $.02$ of an
odd multiple of $\pi$, and lies between $-.46-9\log(1.79)$ and
$.46$. Hence $m>\exp((\pi-.46-.02)/9)>1.34$ and
$\Re b>1.19$. In particular there is no tie in endpoint radii.

Along $A z(t)$, $z(t)=1+t(b-1)$, $0\le t\le1$, the modulus
increases. The phase decreases strictly, since
$$
 \frac{d}{dt}F(Az(t))=
 \frac{\Im b-\omega(\Re b-1+t|b-1|^2)}{|z(t)|^2}<- .2
$$
using $|b-1|\le .44m<.8$ and $8.9<\omega<9$. The log radius
derivative has absolute value below $.8$. Choose the phase lift near
zero at $A$, hence near $-\pi$ at $B$. The segment is therefore
a graph of log radius $g$ over this phase interval, with Lipschitz
constant at most four. For small enough $\kappa$, the interval
contains all $H(y)$ of (4) in its interior by the fixed strict
margins at $H(1)$.

Choose $j$ by nearest spacing, so
$$
             |\log s_j+R(1)-g(H(1))|\le h/2 .
$$
For sufficiently small segments $j$ is positive and tends uniformly
to infinity. In **each** preserved turn of module $j$, consider
$$
          \log s_j+R(y(t))-g(H(y(t))).
$$
The term $g$ changes from its central value by at most $.008h$.
In the two directions of $v e^{it}$ parallel and antiparallel
to the gradient of $R$ at $1$, Taylor expansion gives
$$
        R(y(t))-R(1)=\pm h |V(t)|+O(\kappa^2)
$$
with the respective signs. All constants are fixed after choosing
the rate. Both strict signs thus occur on each turn, and continuity
gives a zero $t_k$ in its open interior. Fix a single admissible
$\kappa$ small enough for all the preceding estimates.

At a zero, $P(s_j)W(y(t_k))$ is on the open segment by equality
of phase and radius. Its radius is between $.08s_j$ and $.09s_j$,
so $|B|<1.79\cdot .09s_j<.17s_j$. All three old radii exceed
$.63s_j$, and their parameters are therefore strictly beyond the
final trims by the uniform position estimate. Equations (4) ensure
they are on actual retained portions. This gives the required
squares, with side comparable to $s_j$ and hence to $|B-A|$.
No cyclic traversal order is claimed.

## 8. The primitive range

On the capped local arc use the real primitive $f$ from §1.
Evaluate $\Phi$ at one such hit per preserved turn, ordered by
increasing $t$. The range of each of the $X,Z$ terms is $O(s_j^2)$
because each moves within one unchanged gap, where the radial
primitive differential is $(\omega/2)s\,ds$. The $W$ term varies
by $O(s_j^2)$ along the straight bridge. The arms may have very
large primitive increments elsewhere. They contribute the same
constants at all these hits.

On the preserved spiral, before any common negation,
$Y=C_j+\mu_j v_j V(t)$. In the direction of increasing $t$,
$$
 d f(Y)=\tfrac12\mu_j^2|V(t)|^2\,dt+
           \tfrac12 d\det(C_j,Y).
$$
The formula holds even for traversal in decreasing $t$ and is
unchanged by common negation. The determinant term varies by
$O(s_j^2)$. Successive hit times differ by at most $4\pi$.
From first to last the increase in $f(Y)$ is at least
$$
       \pi\mu_j^2(N_j-4)-O(s_j^2)\ \ge\ \pi j-O(s_j^2).
$$
Thus successive values of $\Phi$ differ by $O(s_j^2)$, with
a net drop tending to infinity. The interval between first and
last contains subintervals tending to infinity in length and
distance from zero. Choose a representative of any prescribed
residue there and take the first crossing by the sequence.
This proves both assertions in §1, without monotonicity.
It also works for the old primitive anchored around a fixed
closing arc and a bridge prefix, since those choices only change
constants common to all the hits on this bridge.

## 9. The two sides and the calm choice

At any equal initial trim parameters, central symmetry gives a second
minimizer with the roles of the arms reversed. The pair is different
since endpoint radii are unequal. The loose corners $W$ obtained
above have phases in a fixed compact subset of $(-\pi,-\pi/2)$
for one choice and in the translate by $\pi$ for the other. They
lie on opposite sides. Indeed the constant-phase paths to a circle
in an unchanged gap avoid the arms by the fixed phase margins.
On that circle the two transverse arm crossings separate the two
points. This comparison applies even if a bridge meets the portions
discarded at the initial trims.

Now make both initial trims at the same parameter
$e^{-(j+1/2)h}$ between modules. All discarded points have
strictly smaller radius than this parameter, by radial increase
outside the modules and their radial bounds. All retained points
have at least this radius. Thus any closest bridge also misses
the initially discarded pieces by radial increase along the
segment. The two symmetric
bridges are actual crosscuts on opposite sides.

One may close the arms beyond radius two by the counterclockwise
semicircle from the positive to the negative arm with the outward
unit-square detour of [L222 §4](doublefold.md). Smooth the finitely
many joins in small disjoint graph charts, keeping the four vertices
of that square. In each chart convolve locally as in §4 and add
a smooth bump correcting the value at the marked abscissa. The
graph stays simple and the changes can be arbitrarily small.
Take the local tip arc inside radius one, away from these joins.

Finally cut both arms between the $n$th and $(n+1)$st modules as
above. Restore the flattened paths from those cuts to zero,
omitting all subsequent modules. The new tail is inside the
shrinking disk of the cut radius. It has finite length by the
uniform speed bound on the flattened path. Section 6 shows that
the capped **local arc** has no squares whatsoever. This is the
same escape as in [L212 §6](localdefect.md). Uniformly large
real sums on straight closest bridges, even with phase density
and all three other corners retained, leave this choice available.

## 10. Exact checks and scope

Run `python3 -B twincoils/check.py` from the lab directory.
The [rational check](../twincoils/check.py) encloses the rate
at the fold using Machin's identity and series bounds. It checks
the radii, the phase sector, the limiting response ratios and the
numerical bridge inequalities in §7. Square exclusion, the choice
of a rate slightly above the fold and the sufficiently small
spacing are existence arguments. The finite calculation gives no
specific admissible rate or spacing.
