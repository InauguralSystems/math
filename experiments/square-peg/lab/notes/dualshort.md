# Two convex profiles bound the action by shorter companions

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a Jordan curve of trace area zero enclosing area $A$,
with diameter $D$. Write $\lambda=\lambda[\psi]$ for the directed
square action of [L307](sideextension.md), where $\psi(u)=|u|^2/2$.
Let $S$ be the largest side of an inscribed square, or zero if
there is none. For $a>0$ set
$$
 Y_-(a)=\max\big(\{0\}\cup
   \{y:0<y\le a,\ \Gamma\text{ carries a rectangle of sides }a,y\}\big).
$$
The vertices can have any clock order. Compactness of the vertices
gives the maxima when positive and upper semicontinuity of $Y_-$,
which vanishes for $a\ge D$.

Then
$$
 \boxed{\displaystyle
 \max\{\lambda,A-\lambda\}
      \le \frac{S^2}{2}+\int_S^D Y_-(a)\,da .}                   \tag{1}
$$
In particular, if there is no square, **each** of the two actions
is bounded by the integral of the shorter companions alone.
The same inequality with $A/2$ on the left holds for every Jordan
curve, taking $A$ to be the closed-domain area. On a circle,
$S=D/\sqrt2$, $\lambda=A/2$ and $Y_-(a)=\sqrt{D^2-a^2}$ for
$S<a<D$, giving equality.

For $s=|u|$ and $a\ge0$ consider the radial functions
$$
 L_a(s)=\tfrac12(s^2-a^2)_+,\qquad
 H_a(s)=
 \begin{cases}
 as,&0\le s\le a,\\
 (s^2+a^2)/2,&s\ge a.
 \end{cases}                                                    \tag{2}
$$
These are convex conjugates. Indeed in
$\sup_{x\ge0}(sx-L_a(x))$ a maximizer is $x=\max(a,s)$.
Put $\ell(a)=\lambda[L_a]$ and $h(a)=\lambda[H_a]$. We prove
$$
 \begin{gathered}
 \ell(0)=h(0)=\lambda,\qquad
 \ell(D)=0,\qquad h(D)=A,\\
 0\le-\ell'(a),\ h'(a)\le
 \begin{cases}
 a,&0<a\le S,\\
 Y_-(a),&a>S
 \end{cases}
 \qquad\text{for a.e. } a>0 .
 \end{gathered}                                                 \tag{3}
$$
The two derivative bounds are separate. They need not select the
same rectangle.

## 2. Comparing profiles and reading speeds

Use the smooth models of [L308](sidecharts.md), in fixed area
units. Equivalently first normalize to $A=\pi$ and scale back,
multiplying lengths by the length scale and levels by its square.
Write $g$ for a continuous nonnegative radial shear with $g(0)=0$.
Define $\lambda_j[g]$ by [L307 (3)](sideextension.md) with
$T_{-g(u)}E_j$ in place of $GE_j$. The proof of L307 §2 works
unchanged, since the time pullback still commutes with translation
and the projector. Thus $\lambda_j[g]\to\lambda[g]$ independently
of the smooth sequence. By padding as in [L309 §3](sideratio.md)
these levels are nondecreasing in $g$ and 1-Lipschitz in the
uniform norm on a disk containing all displacement supports.
Such a disk exists since $D_j\to D$. Also
$$
                 \lambda[g]\ge\min\{B(s),g(s)\}                 \tag{4}
$$
at each radius. In L309 §2 one pads by $g$ to recover the global
structural map and uses the negative shift on the circle when
$g(s)>c$. This argument needs only nonnegativity, radiality and
the normalization at zero.

The profiles in (2) are respectively nonincreasing and
nondecreasing in $a$. Their changes for $0\le a\le b$ are bounded
in absolute value by $(b^2-a^2)/2$ at every $s$. This proves local
Lipschitz continuity and the speed bounds by $a$. Since $L_D$
vanishes on the limiting disk, $\ell(D)=0$ by comparison with
the zero shear on the disks of radii $D_j$. For each fixed $s>0$,
$H_a(s)\to\infty$ as $a\to\infty$. By (4) and $B(s)\to A$ at
zero, $h(a)\to A$. We will obtain $h(D)=A$ from the speed bound
past $D$.

Here is the smooth speed calculation used below. Let $g_b(u)$
be jointly smooth in the parameter and displacement, radial,
nondecreasing in $s$ and zero at the origin. On each smooth
model $c_j(b)=\lambda_j[g_b]$ is locally Lipschitz. At every
interior level $0<c_j(b)<A$, the proof of
[L311 (2)](sidevariation.md) applies to this shear. It uses
$g_b(0)=0$ to exclude the diagonal and compactness on the model,
with no condition on the shear outside the displacement support.
At the resulting pair of nonzero chords,
$$
 u_i=u_o=u,\quad p_i-p_o=\nabla g_b(u),\quad
 c_j(b)=\Lambda_i-\Lambda_o+g_b(u).
$$
In particular if $s=|u|$ and $y=\partial_s g_b(s)>0$, the two
parallel chords differ by $iyu/s$, giving a rectangle of sides
$s,y$.

At almost every parameter with interior level, every such match
satisfies
$$
                       c_j'(b)=\partial_b g_b(u).               \tag{5}
$$
Indeed use the four endpoint clocks and $b$ as variables. With
$F=u_i-u_o$ and $G=\Lambda_i-\Lambda_o+g_b(u_i)$ one has
$dG=-p_o\cdot dF+\partial_b g_b(u_i)\,db$ at the match, by
$d\Lambda=-p\cdot du$. Apply [L300 §3](sideintegral.md) with
parameter $b$ and level function $c_j$. At either endpoint
level $0,A$ the derivative is zero wherever it exists in the
open parameter interval. No differentiable choice of contacts
is needed. We use (5) only on smooth models and pass upper
bounds on integrated speeds to the limit.

## 3. The two smoothings

Fix a compact parameter interval in $(S,\infty)$ and a slightly
larger open interval with closure there. Take $\epsilon_j\downarrow0$.
In each construction the smoothed shear tends uniformly on the
compact parameter interval and the common support disk to the
desired shear. Its model levels therefore converge pointwise to
the stated limiting levels by §2.

**The lower profile.** Smooth $r_+$ on the real line by convolution
with a nonnegative even smooth kernel of mass one supported in
$[-\epsilon_j,\epsilon_j]$, obtaining $P_j$. Use
$$
       g_{j,a}(s)=P_j((s^2-a^2)/2).
$$
For all late $j$ this vanishes at zero throughout the larger
interval. Put $q=P_j'((s^2-a^2)/2)\in[0,1]$. The radial derivative
is $sq$ and the parameter derivative is $-aq$.

Fix $a$ outside the countable union of the exceptional null sets
in (5) and of the nondifferentiability sets. If the limsup of
absolute speeds is positive, take a subsequence attaining it with
interior levels and matches. Pass further so that $s_j\to s$
and $q_j\to q>0$. Then $s\ge a$, since $P_j'$ vanishes below
$-\epsilon_j$. If $s>a$, we have $q=1$, giving a limiting square
of side $s>S$. Thus $s=a$, and the limiting rectangle has sides
$a,aq$. Its shorter length $aq$ equals the limiting absolute
speed, hence is at most $Y_-(a)$.

**The upper profile.** Regard $H_a(|u|)$ as a function of $(a,u)$
on the larger parameter interval. Its parameter derivative
$\min(|u|,a)$ is continuous everywhere, including at $u=0$.
Its spatial gradient for $u\ne0$ is
$\max(a,|u|)u/|u|$, continuous also across $|u|=a$.
Convolve in $(a,u)$ with a nonnegative smooth kernel of mass one,
radial in $u$ and supported in a ball of radius $\epsilon_j$.
Write $K_j(a,u)$ for the result on a neighborhood of the compact
interval and take
$$
                  g_{j,a}(u)=K_j(a,u)-K_j(a,0).
$$
Convexity in $u$ and rotational invariance are preserved, so this
shear is nonnegative and radially nondecreasing. On compact sets
$\partial_a g_{j,a}(u)\to\min(|u|,a)$ uniformly, since the
subtracted derivative tends uniformly to zero. The spatial
gradients converge locally uniformly off $u=0$.

At a common good parameter take a subsequence of matches realizing
a positive limsup of absolute speeds, with $s_j\to s$.
By (5) the limiting speed is $\min(s,a)$, whence $s>0$.
Spatial gradient convergence now gives a limiting rectangle of
sides $s,\max(a,s)$. A value $s\ge a$ would give a square larger
than $S$. Consequently $s<a$, and the limiting speed $s$ is again
at most $Y_-(a)$. In particular smoothing the cone at zero cannot
contribute a positive limiting speed from a collapsing displacement.

In both cases the parameter derivatives of the shears are bounded
uniformly on the compact interval and common disk, hence so are the
model speeds. On every subinterval the absolute change of the
limiting level is at most the integral of $Y_-$, by the fundamental
theorem of calculus on the models and reverse Fatou. Differentiation
gives (3) above $S$. In particular $h$ is constant beyond $D$ and
therefore equals $A$ there and at $D$. Integrating (3) proves (1).

For a general Jordan trace take the exterior smooth approximations
of L300 §4. Their areas tend to the closed-domain area. For their
largest square sides $\limsup S_j\le S$, and at each fixed $a>0$
we have $\limsup Y_{-,j}(a)\le Y_-(a)$ by compactness. Apply
reverse Fatou to the piecewise bound in (3) on a common bounded
length interval, using $Y_{-,j}(a)\le a$ also below $S$. This
proves the assertion with $A/2$.

## 4. A family of related comparisons

Here is a variation for null traces, with lengths in fixed units.
Fix $p>0$ and let $t>0$. Take the conjugate radial profiles
$$
 G_t(s)=\int_0^s\min(v,tv^p)\,dv,\qquad
 G_t^*(s)=\int_0^s\max(v,(v/t)^{1/p})\,dv.
$$
Their radial derivatives are inverse strictly increasing functions.
Put
$$
 V_t(x)=\int_0^x v^p\,{\bf1}_{tv^p<v}\,dv .
$$
For $p=1$ omit the single parameter $t=1$ in derivative arguments.
Elsewhere both profiles are jointly $C^1$ in $(t,u)$, including
at zero. Indeed differentiation under the integral for $G_t$
gives $\partial_tG_t(x)=V_t(x)$ by dominated convergence, since
the equality set in $v$ is null. The same argument works for
$G_t^*$, and differentiating the conjugacy value at its unique
maximizer gives
$$
              \partial_tG_t^*(y)=-V_t(x),\qquad
              y=\min(x,tx^p).
$$
Equivalently this identity follows by bounding the difference
quotient with the maximizers at the two parameters and using
their continuity.

Let $M_p(t)$ be the largest $V_t(x)$ among rectangles on
$\Gamma$ with sides $x,y=\min(x,tx^p)$, adjoining the value zero.
This is upper semicontinuous away from the omitted parameter by
compactness and continuity, since $V_t(0)=0$. Then
$$
              \max\{\lambda,A-\lambda\}
                    \le\int_0^\infty M_p(t)\,dt .               \tag{6}
$$
Indeed apply the smoothing for $H$ to each profile on compact
parameter intervals away from the omitted parameter. Here both
derivatives converge uniformly on compact sets. A positive
limiting speed forces $x>0$ and
$y>0$. For $G_t$ the tested displacement length is $x$, and for
$G_t^*$ it is $y$, with companion $x$. Thus (5) bounds either
limiting absolute speed by $M_p(t)$ in the integrated sense of
§3. As $t\downarrow0$, $G_t$ tends uniformly to zero on the
support disk and $G_t^*(s)\to\infty$ for every $s>0$, giving
levels $0,A$ in the limit by (4). As $t\to\infty$ both profiles
tend uniformly to $\psi$ there. Integration gives (6), using
continuity at $t=1$ when $p=1$. The bound is finite since
$M_p(t)\le V_t(D)$ and $\int_0^\infty V_t(D)\,dt=D^2/2$.

For $0<p<1$ a square on the profile has $V_t(x)=0$. For $p>1$
squares must in general be included. In their absence all positive
contributions in (6) come from $0<y=tx^p<x$. At $p=1$ the sweeps
are precisely the two ranges of quadratic ratios in
[L310](ratioderivative.md). These comparisons impose necessary
bounds on the rectangle sizes and leave open whether the absence
of a square forces a violation.
