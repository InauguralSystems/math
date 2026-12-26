# Dense primitive phases in both gaps of every small circle

Status: Proof draft

## 1. The local example

There is a positive Jordan curve with an open arc about $p=0$ containing
no square of positive side, in any labeling. The curve is locally a
continuous graph in some frame at every other point. The closing arc
contains a unit square.

Let $A$ be the enclosed area, $\lambda=(x\,dy-y\,dx)/2$, and $f$ a
primitive along the punctured curve, reduced modulo $A$. On each compact
subarc away from $0$ this is ordinary piecewise smooth integration.
Equivalently one can use [L216 §1](collarphase.md) on the graph patches,
since their increments agree. The construction has countably many
smooth pieces and the tip, so the trace has area zero. Write
$d_A(u)=\operatorname{dist}(u,A\mathbb Z)$.

**Claim.** Every sufficiently small circle of radius $r$ about $0$
has exactly two open gaps with ends on different arms, one on each
side of the curve. Direct either gap $\alpha$ from the incoming end
$a$ to the outgoing end. For **every** target $\xi\in\mathbb R/A\mathbb Z$
there are three points $X,Y,Z$ of the punctured local arc with
$$
 Z-Y=i(Y-X),\qquad W=X+Z-Y\in\alpha
$$
such that
$$
 d_A\left(f(X)+f(Z)-f(Y)-f(a)-
           \int_{\alpha[a,W]}\lambda-\xi\right)\le C r^2.          \tag{1}
$$
Here $C$ is independent of the radius, gap and target. All three old
corners are at distances comparable to $r$ from the tip.

In particular the circular test in [L217](tipcircle.md) is possible
locally with any prescribed limiting distance in $[0,A/2]$. The
example does not address the test on **arbitrary** shrinking crosscuts.
The key is to make small changes in one old corner produce much larger
changes in the logarithmic radius of the missing corner. We arrange
this for two different triples at once.

## 2. Two critical triples at the same spiral parameters

For $\omega>0$ put
$$
 P(s)=s\exp(i\omega\log s),\qquad
 F(z)=\arg z-\omega\log|z|\pmod{2\pi}.
$$
Use the outgoing arm $P(s)$ and the incoming arm $e^{i\Delta}P(s)$.
Initially use all $s>0$. Multiplication by $P(s)$ preserves both
arms and all values of $F$.

Choose a root $q\in(1.2116,1.2117)$ of
$$
 q^{19}-q^{16}-q^{15}+1=0
$$
by the negative and positive signs at the respective ends. Take
$\omega=\pi/(2\log q)$ and set
$$
 x_+=\frac{q}{1+q},\qquad x_-=\frac1{1+q^{19}} .
$$
For either $x=x_\pm$, take
$$
 Y=1,\qquad Z=(1+i)x,\qquad X=1+i(Z-1)=(1-i)(1-x),
 \qquad W=i(2x-1).
$$
These satisfy the triple equation. We have $0<x_-<1/2<x_+<1$.
For the next phase comparisons only, use units of $\pi/2$, so the
period is $4$ and the radial term is $-\log_q|z|$. The difference
of the phases of $X$ and $Z$ is
$$
 -1+\log_q\frac{x}{1-x},
$$
equal to $0$ or $-20$. Also $x_+/x_-=q^{16}$ by the polynomial,
so the two $Z$ phases agree modulo $4$. Choose $\Delta$ to be this
common phase, converted back to radians.

The following table gives representatives in the indicated units.

| Angle | Representative in units of $\pi/2$ | Strict bounds |
|---|---|---|
| $F(W_+)$ | $-11-\log_q(2x_+-1)$ | $(0,3/2)$ |
| $\Delta$ | $1/2-\log_q(\sqrt2 x_+)$ | $(3/2,2)$ |
| $F(W_-)$ | $3-\log_q(1-2x_-)$ | $(3,7/2)$ |

For the first row subtract $12$ from the lift using argument $\pi/2$.
For the third add $4$ to the lift using argument $-\pi/2$. The strict
bounds follow from
$$
 q^{25}(2x_+-1)^2>1,\quad q^{11}(2x_+-1)<1,\quad
 2q^3 x_+^2>1,\quad 2q^2 x_+^2<1,\quad q(1-2x_-)^2>1.
$$
The positive factors on the left increase in $q$ on the bracket, so
rational endpoint substitution suffices. See the
[exact checks](../DOUBLEFOLD.md). Thus in radians the missing corners
have phases strictly in $(0,\Delta)$ and $(\Delta,2\pi)$ respectively,
with $3\pi/4<\Delta<\pi$.

## 3. Moving off the two folds

Use radians from here on. For $Y$ varying in the plane near $1$, set
$$
 Z=e^{i\Delta}P(e^t),\qquad X=(1-i)Y+iZ,\qquad W=X+Z-Y.
$$
Near each triple choose a real lift
$E=F(X)-\Delta$ vanishing at that triple, with parameters allowed to
vary. This is smooth since $X\ne0$. At $Y=1$, differentiation using
$dF(z)=\operatorname{Im}((1-i\omega)\,dz/z)$ gives
$$
 E_t=(1+\omega^2)\operatorname{Re}(Z/X)
     =(1+\omega^2)\frac{\operatorname{Re}Z-\operatorname{Im}Z}{|X|^2}.
$$
At each chosen point both components of $Z$ are $x$. There
$$
 E_t=0,\qquad E_{tt}=-\frac{2\omega x(1+\omega^2)}{|X|^2}<0,
 \qquad E_\Delta=-\frac1{1-x}<0.
$$
Indeed $X_\Delta=-Z$ and $Z/X=ix/(1-x)$ there, and the explicit
$-\Delta$ contributes $-1$.

Decrease $\Delta$ slightly with $\omega$ fixed. In each chart the
strict local maximum as a function of $t$ persists by $E_{tt}<0$,
and its value becomes positive by $E_\Delta<0$. The values at the
ends of a fixed small interval remain negative. Strict concavity
therefore gives two simple zeros approaching the fold in each chart.
Choose one in each.

Put $R=\log|W|$ before solving for $t$. At the folds
$$
 R_t=\operatorname{Re}\frac{(1+i)(1+i\omega)Z}{W}
     =\frac{2x}{2x-1}\ne0,\qquad
 \|D_Y E\|=\frac{\sqrt{2(1+\omega^2)}}{|X|}>0 .
$$
At the nearby simple zeros solve for $t=t(Y)$ by the implicit
function theorem. The derivative of the resulting log radius is
$$
                 D_Y R - R_t\,D_Y E/E_t .
$$
Its norm tends to infinity at both branches, since $D_Y R$ stays
bounded and $E_t\to0$. Choose the decrease so both norms exceed
$1000$ at $Y=1$. These strict inequalities, the simple roots and the
sector margins persist in an open set of $(\omega,\Delta)$.

Fix parameters in this open set for which the two **full** spiral
arms together with zero contain no positive square. Such parameters
exist by [C37 §§2–3](spiralphase.md), the arm classification used
in [L207](spiraljump.md). Outside a countable set of rates only
countably many relative phases are excluded, so every open parameter
rectangle contains an admissible pair. We use no assertion about
the signed count at these parameters.

We now have two smooth triples $X_\pm(Y),Y,Z_\pm(Y)$ with missing
corners $W_\pm(Y)$ on a fixed closed disk about $1$ small enough
that the maps extend to a neighborhood. Both $X_\pm,Z_\pm$ lie on
the incoming arm. Shrink the disk so that the triples remain
nondegenerate, all moduli are bounded above and away from zero,
and $F(W_\pm(Y))$ stay in compact subintervals of their respective
open sectors. Write
$$
 L_\pm(Y)=\log|W_\pm(Y)|,\qquad \|D L_\pm(1)\|>1000.           \tag{2}
$$

## 4. Regularly spaced insertions on just one arm

Truncate both arms at radius $2$. Keep the incoming arm unchanged.
For a small positive $\kappa$, on the outgoing arm take
$$
 s_j=e^{-100\kappa j},\quad C_j=P(s_j),\quad
 \mu_j=\kappa s_j,\quad u_j=P'(s_j)/|P'(s_j)|,\quad
 N_j=\lceil j/\mu_j^2\rceil+2,\qquad j=1,2,\ldots .
$$
All smallness conditions on $\kappa$ are imposed **after** fixing
the parameters and the two charts.

Use the tangent straightening of [L208 §2](spiralgraft.md).
Specifically, on $|s/s_j-1|<20\kappa$ add to $P(s)$ the difference
$$
 C_j+P'(s_j)(s-s_j)-P(s)
$$
multiplied by a smooth cutoff in $(s/s_j-1)/(10\kappa)$ equal to
one on $[-1,1]$ and zero outside $(-2,2)$. The windows are disjoint
for small $\kappa$ because their logarithmic widths are
$40\kappa+O(\kappa^2)$. They are all below radius parameter $1$.
Call the resulting map $B$. Since $|P''(s)|=O(1/s)$, uniformly
on the windows
$$
 |B(s)-P(s)|=O(\kappa^2 s_j),\qquad
 |B'(s)-P'(s)|=O(\kappa),\qquad (|B(s)|)'=1+O(\kappa).
$$
The last bound follows by differentiating the norm away from zero.
Thus the flattened arm is simple by strict radial increase.

Use the compact module of [L72 §§1–5](interleaved.md). With
$h(t)=\exp(-100e^t)$, its ends on the real line are
$l=-1-h(\pi)$ and $b=1+h(2)$. Its three pieces in order are
$$
 (1+h(t))e^{it}\quad(\pi\le t\le 2\pi N_j),
 \quad\text{a radial segment inward},\quad
 V(t)=(1+h(t+2))e^{it}\quad(2\pi N_j\ge t\ge0).
$$
The module is simple, lies in the disk of radius two, meets the
two exterior real rays only at its ends, and together with those
rays contains no positive square. Replace the straight subinterval
$C_j+\mu_j u_j[l,b]$ by the module translated, rotated and scaled
in these same coordinates. This interval lies in the straight core
because $|P'(s_j)|=\sqrt{1+\omega^2}>1$ and $|l|,b<2$.

For clarity, within $|z-C_j|\le 9\kappa s_j$ the modified trace is
contained in this module and its two exterior rays. Indeed, the two
ends of the straight core differ in radius from $s_j$ by at least
$10\kappa s_j(1-O(\kappa))>9\kappa s_j$ on their respective
sides. Strict radial increase excludes the rest of $B$. Other
modules lie in radial intervals $s_k[1-2\kappa,1+2\kappa]$
disjoint from $s_j[1-9\kappa,1+9\kappa]$, by the center spacing.
After division by $P(s_j)$ the full incoming arm and zero form a
fixed closed set missing $1$, so they too stay out of the ball.
Every module lies within $2\kappa s_j$ of its center.
These estimates give simplicity at all replacements. Away from
them the two arms are disjoint by the phase separation, since
$F(B(s))$ stays within $O(\kappa^2)$ of zero modulo $2\pi$.
On the modules this error is $O(\kappa)$.

Parametrize each replacement on the deleted interval. The diameters
tend to zero with the centers, so the traversal is continuous at the
tip. Away from zero the changes are locally finite. Each join at a
module has nonopposite one-sided tangent directions since the spiral
has nonzero angular velocity and the other piece is radial there.
A projection positive on both tangents gives a local graph. The
straightening joins are smooth and regular.

Close from the outgoing end to the incoming end along radius two
counterclockwise through $\Delta$, with the outward detour of
[the rotating cut example §3](spiralcut.md). In coordinates rotated
to place the midpoint direction on the positive real axis, replace
the open central arc between angles $\pm\arctan(1/8)$ by radial
segments to $(4,\pm1/2)$ and the three sides through $(5,\pm1/2)$
in order from bottom to top. This fits since $\Delta>3\pi/4$.
It lies outside radius two except at the joins and contains the
four corners of a unit square. The tangent directions at these
joins and corners are nonopposite, as are those at the spiral
ends by their nonzero radial derivatives. The traversal is positive
since it goes upward on the rightmost vertical side. The incoming
arm winds infinitely often at zero, precluding a local graph there.

## 5. Excluding squares across nearby insertions

The spacing tends to zero with $\kappa$, so we check exclusion even
for a square spanning several windows. Suppose positive squares on
the two modified arms and zero exist for a sequence $\kappa\downarrow0$.
Assign each module point its center parameter $s_j$ and each other
point its original arm parameter. The outgoing point at assigned
parameter $s$ differs from $P(s)$ by at most $O(\kappa s)$.

Set $P(0)=0$ and assign zero parameter to the tip. Let $M$ be the
greatest radius of a square vertex. Divide all four
positions by $P(M)$. The assigned parameters divided by $M$ are
bounded by $1+O(\kappa)$. On a subsequence the normalized corners
limit to the original full arms with zero, using
$P(s)/P(M)=P(s/M)$ and the relative position estimate. By the choice
in §3 this limit square must collapse. Its common point has modulus
one, so eventually all corners belong to the same arm and their
normalized parameters tend to one.

If no module is used, near that point the normalized tangents
converge uniformly on the shrinking parameter range to the tangent
of the corresponding arm at parameter one. For $B$ this follows
from the derivative estimate and similarity of $P$. Hence all
secants are confined to a double cone of half-angle less than
$\pi/4$, excluding perpendicular sides.

Otherwise take a used center $s_j$ and normalize instead by $P(s_j)$.
Then $s_j/M\to1$, all corners tend to $1$ and all assigned parameters
divided by $s_j$ tend to one. Replace each module vertex temporarily
by its own center. Each replacement moves it by at most
$(2+o(1))\kappa$ in the new normalization. All four resulting points
lie on the normalized graph of $B$ where, in coordinates along and
perpendicular to $P'(1)$, its slope on their parameter span is
$o(1)$. This follows from the same uniform derivative bound.

The original normalized square has identical widths $w$ in the two
orthogonal directions by quarter-turn symmetry. The replaced points
therefore have horizontal width at most $w+(4+o(1))\kappa$ and
vertical width at least $w-(4+o(1))\kappa$. The slope bound yields
$$
 w\le (4+o(1))\kappa+o(1)\big(w+(4+o(1))\kappa\big),
 \qquad w\le (4+o(1))\kappa .
$$
One square vertex is within $2\kappa$ of the chosen center. Every
other is within $2\kappa+\sqrt2 w<9\kappa$ of it for sufficiently
small $\kappa$. The protection estimate of §4 now confines all
four vertices to one module and its exterior rays, contradicting
L72. Thus the arms are square-free for all sufficiently small
$\kappa$.

## 6. Hitting every radius on each turn

On any sufficiently small circle centered at zero the incoming arm
has exactly one point, of phase $\Delta$. The outgoing arm meets
the circle by continuity, and all its points there have phase within
$O(\kappa)$ of zero modulo $2\pi$. Since these intersections are
compact, the two complementary intervals adjacent to the incoming
point are exactly the gaps whose ends belong to distinct arms.
The one on the side of smaller angles is interior. Indeed the
incoming tangent points in the direction $-(1+i\omega)z$ and the
tangent to the circle in increasing angle is $iz$. Their determinant
is $-|z|^2$, so increasing angle crosses to the right of the
positive traversal. By the sector margins in §3, missing corners
of the plus branch at this radius lie in the interior gap and
those of the minus branch in the exterior gap, provided $\kappa$
is sufficiently small.

On the returning spiral of module $j$ take
$$
 Y_j(t)=C_j+\mu_j u_j V(t),\qquad
 y(t)=Y_j(t)/P(s_j)=1+\kappa u V(t),\qquad
 u=\frac{1+i\omega}{|1+i\omega|}.
$$
Here $u$ is independent of $j$. The arm makes arbitrarily many
returns to circles centered at the tip. For instance on every
turn the modulus of $y(t)$ takes values both above and below $1$,
by choosing $u e^{it}=\pm1$. This gives at least $N_j$ distinct
visits to radius $s_j$.

Fix either branch, omitting its subscript. For each such $Y_j(t)$ use the other old corners
$P(s_j)X(y(t))$, $P(s_j)Z(y(t))$ and the missing corner
$W_j(t)=P(s_j)W(y(t))$. For all sufficiently small $\kappa$ the
arguments stay in the disk of §3. For all large $j$ the other
old corners are on the unmodified incoming arm below radius two
by the uniform modulus bounds. The square equations hold under
the common similarity.

On **each** complete turn the vector $u e^{it}$ visits both unit
directions parallel to the gradient of $L$ at $1$. At these two
positions the difference
$$
 \log|W_j(t)|-\log(s_j|W(1)|)
    = \kappa D L(1)[u V(t)] + O(\kappa^2)
$$
has opposite signs, with magnitude greater than $500\kappa$ by
(2) and $1\le |V(t)|<2$. The remainder is uniform by smoothness
on the fixed disk. Fix a single positive $\kappa$ satisfying all
smallness conditions for both branches and §§4–5.

The centers $\log(s_j|W(1)|)$ have spacing $100\kappa$ and tend
to $-\infty$. Given any sufficiently small $r>0$, choose $j$ with
$$
          |\log r-\log(s_j|W(1)|)|\le50\kappa .
$$
This choice is made separately for the two branches. In each open
turn $(2\pi k,2\pi(k+1))$, $0\le k<N_j$, continuity gives a time
$t_k$ with $|W_j(t_k)|=r$. Even if a gradient direction was visited
at a turn endpoint, the strict inequalities give an interior hit.
All these hits are in the specified gap because $F$ is invariant
under the similarity. As $r\to0$, $j\to\infty$ and $s_j$ is
comparable to $r$ with constants independent of the chosen turn.
The modulus bounds in §3 give the claimed comparability for all
three old corners.

## 7. Primitive values at the hits

Take real lifts along the two arms away from zero. This is legitimate
even for unbounded primitives, by fixing an anchor on the closing
arc and integrating on the punctured curve. Between any two of the
$X$ positions at module $j$, the real primitive difference is
$O(s_j^2)$, and likewise for $Z$. Indeed on the unchanged spiral the
form in radial coordinate $s$ is $(\omega/2)s\,ds$, and all those
radii are $O(s_j)$. This bounds the whole range even when the
locations backtrack.

Use increasing $t$ on the returning spiral for the calculation.
Although the traversal there has decreasing $t$, the differential
of $f(Y_j(t))$ is the pullback in the chosen parameter. Exactly,
$$
 d f(Y_j(t))=\tfrac12\mu_j^2(1+h(t+2))^2\,dt+
               \tfrac12 d\det(C_j,Y_j(t)).
$$
The determinant term changes by $O(s_j^2)$ between any two positions.
Consecutive hit times differ by at most $4\pi$, so successive
primitive changes are $O(s_j^2)$. Between first and last hit the
increase is at least
$$
 \pi\mu_j^2(N_j-2)-O(s_j^2)\ \ge\ \pi j-O(s_j^2).
$$
Consequently the real values $G_k=f(X_k)+f(Z_k)-f(Y_j(t_k))$,
where $X_k,Z_k$ are the other old corners at $t_k$, have successive
differences bounded by $C_1s_j^2$ and total drop tending to infinity.

For large $j$ that drop exceeds the fixed period $A$. Every residue
then has a representative between the first and last values. Taking
the first index at or below this representative gives error at most
$C_1s_j^2$, without a monotonicity assumption. Apply this to
$f(a)+\xi$. Every circular prefix has absolute integral at most
$\pi r^2$ in the centered coordinates. Since $s_j=O(r)$, this proves
(1), uniformly over both gaps and all targets.

The proof uses the radial overlap of the images of separate turns.
It supplies no connected family of marks across a collar and no
assertion for a prescribed noncircular passage.
