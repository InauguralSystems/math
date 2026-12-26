# Two companion bounds at each radius above the largest square

Status: Proof draft

## 1. Keeping the two orders separate

Let $\Gamma$ be a Jordan curve of trace area zero, diameter $D$ and
enclosed area $A$. Write $S$ for its largest inscribed square side,
taking $S=0$ if absent. Use the chord lifetime $B$ and directed
action $\lambda=\lambda(1)$ of [L309](sideratio.md). For $S<t\le D$
look at all rectangles inscribed in $\Gamma$ with one side $t$.
Allow every clock order. Define

* $h_-(t)$ as the greatest companion **strictly smaller** than $t$,
  using zero for an empty choice.
* $h_+(t)$ as the least companion **strictly greater** than $t$,
  using $+\infty$ for an empty choice.

For $S\le s\le D$ put
$$
 C_\pm(s)=S^2/2+\int_S^s h_\pm(t)\,dt .
$$
Use the extended Lebesgue integral and zero integral for $s=S$.
Then
$$
 \boxed{\displaystyle
     \min\{B(s), C_+(s)\}\le\lambda\le B(s)+C_-(s).}              \tag{1}
$$
When $S=0$ this is [L316 (1)](sidegap.md) at $a=0$.
When $S>0$ that argument at $a=S$ tests the level of a shear
which vanishes on the inner disk. Here the inner shear stays
quadratic, so both inequalities test the **original** square
action, with $S^2/2$ in both accumulated profiles.

The two sides can be tested at different radii. The upper inequality
at $D$ is already in [L314](dualshort.md), which also controls
$A-\lambda$ there. Here we retain $B(s)$ at intermediate radii
and also use the least longer companion. No common family realizing
the two extrema is assumed.

## 2. Radial profiles between the two orders

Compactness gives the stated extrema when the choices are nonempty.
On $(S,D]$, $h_-$ is upper semicontinuous and $h_+$ lower
semicontinuous. Indeed a positive limiting shorter length or a
finite limiting longer length gives a genuine rectangle at the
limiting base. Equality of the two lengths is excluded there.
The same argument keeps the two graphs uniformly away from the
diagonal on any compact subinterval of $(S,D]$.

Take a smooth positive slope $p(t)$ for $t>0$, equal to $t$ except
on a compact subset of $(S,D)$, with
$$
                   h_-(t)<p(t)<h_+(t) \quad(S<t\le D).
$$
Put $g(s)=\int_0^s p(t)\,dt$. The radial shear is smooth at zero
because it is quadratic there. Beyond $D+1$, smoothly interpolate
back to the quadratic by a cutoff on the constant difference.
This retains nonnegativity and changes nothing on late model
displacement disks. The support of $g-\psi$, $\psi(s)=s^2/2$,
is compact and bounded away from $[0,S]$.

Interpolate linearly between $\psi$ and $g$ with parameter $v$.
At any match in that support on late smooth models, the two sides
must be $t$ and $(1-v)t+vp(t)$ by [L314 §2](dualshort.md).
Such matches are impossible on all sufficiently late models,
uniformly over $v$. Otherwise compactness would give a limiting
$t\in(S,D]$, a limiting $v\in[0,1]$ and a genuine rectangle
with companion strictly between $h_-(t)$ and $h_+(t)$. The
companion is positive since the slope is positive there. It cannot
equal $t$ either, since $t>S$.

It follows from the speed calculation of L314 §2, or the argument
in [L311 §3](sidevariation.md), that $\lambda[g]=\lambda$.
Indeed at an interior level the derivative along the interpolation
is almost everywhere the profile difference at a match, hence zero.
At either endpoint of the range it is zero wherever differentiable.
Integrate on each late model and use [L308](sidecharts.md).
This does not require the perturbation to be small. On the original
disk $g$ is increasing. The comparisons of [L307 §2](sideextension.md)
and L314 (4), as detailed in [the equality test](circleequality.md),
now give
$$
            \min\{B(s),g(s)\}\le\lambda\le B(s)+g(s).
$$

To approach $C_-$ use upper approximations of $h_-$, and for $C_+$
use lower approximations of $\min(h_+,N)$ with $N>D$. Here are
details for possibly discontinuous bounds. On a compact interval
$J\subset(S,D)$ take the suprema of $h_-(u)-n|u-t|$ over $u\in J$
or the infima of $\min(h_+(u),N)+n|u-t|$. These continuous functions
converge pointwise to their respective targets by semicontinuity.
Clip the first from above at $t$ and the second from below at $t$.
Mix each with a small positive fraction of $t$ to give a strict
uniform margin from both forbidden graphs on $J$.

Use a smooth cutoff inside $J$ to return to $t$ outside a slightly
smaller interval. Approximate the continuous difference from $t$
by smooth compactly supported functions in the interior of $J$,
within the strict margin. Exhaust $(S,D)$ by such intervals. For
fixed $N$, the omitted ends cost at most $N$ times their length
in the integral error. Bounded convergence on each interval, then
monotone convergence as $N$ increases, prove (1). The order of
limits matters. Each fixed smooth profile is tested on arbitrarily
late models before taking the envelope limit.

## 3. Consequences under square exclusion

Suppose $S=0$. At any minimizer $r$ of $B(s)+s^2/2$, interior
by [L305](sidemin.md), (1) gives
$$
 \min_s(B(s)+s^2/2)-\lambda
   \ \ge\ \int_0^r (t-h_-(t))\,dt>0 .                           \tag{2}
$$
For comparison, recover the endpoint of [L316 §4](sidegap.md)
from the other half of (1). We have $0<\lambda<A$. By [L313](sidestrict.md) there is a unique
$r_\lambda\in(0,D)$ with $B(r_\lambda)=\lambda$. For every
$s<r_\lambda$, (1) forces $C_+(s)\le\lambda$. Thus
$$
 r_\lambda^2/2 < \int_0^{r_\lambda}h_+(t)\,dt\le\lambda           \tag{3}
$$
by monotone convergence and strict inequality of the lengths.

**Every** $0<t\le r_\lambda$ occurs on the original curve as
a strictly shorter side. If any such $t$ lacked a longer companion,
a neighborhood would lack one too. Otherwise compactness at the
positive length would give a longer companion or a square. That
neighborhood intersects $(0,r_\lambda)$ in positive length, making
(3) infinite. In particular $r_\lambda<D/\sqrt2$ by the diagonal
at $r_\lambda$. This endpoint depends on the directed action.
No comparison with the invariant length in [L290](widthfan.md)
is needed. The longer-side assertion of [L315](longprofile.md)
uses a different selection.

For a trace of positive area one may take the corrected exterior
sequence of [L302 §2](exteriorchord.md). Exactly as in the upper
equality test, for each fixed shear the model levels are Cauchy.
Applying §2 on this sequence proves (1) with its limiting level and
lifetime. This argument does not assume that all approximation
sequences have the same limit or assert strict decrease there.

## 4. Tests and scope

On the unit circle $S=\sqrt2$, $D=2$ and $\lambda=\pi/2$. For
$t>S$ the only possible positive companion is $\sqrt{4-t^2}$.
Here $B'(t)=-\sqrt{4-t^2}$ on $(S,2)$ from [L306](sideconvex.md).
Thus $B(s)+C_-(s)=B(S)+1=\pi/2$ throughout $[S,2]$. Dropping the
initial $S^2/2$ would fail even on this curve.

On the $1$ by $4$ box, $S=1$. For $1<t\le3$ a companion of
length one is realized by parallel sides of length $t$ on the
two long edges. Both sides cannot exceed one, by projecting
onto the short axis. Thus $h_-=1$ and $h_+=+\infty$. For
$1\le s\le3$, the overlap formula of L306 gives $B(s)=4-s$.
Indeed $(4-sx)(1-sy)\le4-s$ for $x,y\ge0$ with $x^2+y^2=1$
and $sy\le1$, since $1-x\le y$ and $4-sx\ge1$. Horizontal
translation attains the bound. The upper side of (1) is $7/2$,
the only action surviving [L309 (7)](sideratio.md) in this box.

[sidebounds.py](../sidebounds.py) integrates supplied interval bounds
with rational arithmetic. Each row gives a right endpoint, an upper
bound on $h_-$ and a lower bound on $h_+$ on the whole preceding
interval. A third entry of **None** asserts absence of a longer companion
almost everywhere there. Use zero for an unknown lower bound. This requires a proof beyond point samples.
The program uses the diagonal $t$ to tighten each interval and
returns the lower and upper tests at the last endpoint for the
given $B(s)$. [The tests](../test_sideorders.py) include a circle,
a box, changes of scale and order, and the empty-choice conventions.
The program cannot establish that bounds supplied to it hold on a
curve or force a violation on every hypothetical counterexample.
