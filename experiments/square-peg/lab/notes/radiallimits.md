# Limiting angle profiles of square-free radial arms

Status: Proof draft

## 1. Result

Consider the arm $z(u)=\sqrt u\,e^{2\pi i f(u)}$ of
[L33](radial.md), with $0<u\le1$, $z(0)=0$ and $f$ continuous
in turns. If the arm contains no nondegenerate square, then,
as $u\downarrow0$,
$$
 \begin{aligned}
 \operatorname{osc}_{[u,eu]} f&=o((\log(1/u))^{3/2}),\\
 |f(u)|&=o((\log(1/u))^{5/2}),\\
 \left|u f(u)-\int_0^u f(v)\,dv\right|&=o(u(\log(1/u))^{3/2}).
 \end{aligned}                                                   \tag{1}
$$
The first estimate holds with any fixed factor greater than one.
Thus the example in [L231 §1](logbarrier.md) is extremal for
the scalar comparisons but cannot give the order of growth
of a square-free arm. No relative linearity hypothesis is needed
here. We do not obtain a smaller fixed exponent in (1).

Take any sequence $s_n\to\infty$, put $R_n=e^{s_n}$, and take
positive $H_n$ with
$c s_n^{3/2}\le H_n\le C s_n^{3/2}$ for fixed $0<c\le C$.
Study
$$
 g_n(v)=\frac{f(v/R_n)-f(1/R_n)}{H_n},\qquad 0<v\le R_n.
$$
We will first show that a subsequence converges locally uniformly
on $(0,\infty)$ to zero or to
$$
                G(v)=K\log\frac{v+b}{1+b},
                  \qquad K\ne0,\qquad b\ge0.                    \tag{2}
$$
The last step rules out even (2) by considering how a large
angular increment was first attained.

## 2. Compactness except possibly at one radius

By [L230](laggedradial.md), the $g_n$ are eventually bounded
on each compact interval in $(0,\infty)$. Moreover
$$
         \limsup_n\operatorname{osc}_{[v,ev]}g_n\le C_0          \tag{3}
$$
for every fixed $v>0$, with the **same** $C_0$ for all $v$.
Indeed a fixed number of L230 windows suffices, and the ratio
$(1+s_n-\log v)/s_n$ tends to one. Pass to a diagonal
subsequence along which the values at positive rationals and
the oscillations on every closed interval with positive
rational endpoints converge. Denote the latter limits by $W(I)$.

Call a point regular for this sequence if it has a neighborhood
on which $W(I)\le C_*|I|$ for all such intervals, with one
finite $C_*$ for that neighborhood. Here $|I|$ denotes length.
On the open set of regular points, $g_n$ converge locally
uniformly to a locally Lipschitz function $G$. In fact on
each smaller compact interval a finite rational mesh of
sufficiently small width makes the limiting oscillation on
every mesh cell arbitrarily small. Convergence at the mesh
points gives the uniform Cauchy criterion. The bound on
rational intervals then passes to the limit by continuity.

We need a consequence of L230 with **arbitrary separated
starting bands**. Fix $0<\alpha<\beta<\gamma<\lambda$ and
write $q_0=\gamma-\beta$. There are $\kappa_0,C_1>0$ such
that for large $n$, whenever
$I\subset[\alpha,\beta]$, $J\subset[\gamma,\lambda]$ and
$|I|,|J|\le h_n$ with $h_n\asymp 1/\sqrt{s_n}$ chosen below,
$$
 \min(\operatorname{osc}_I g_n,\operatorname{osc}_J g_n)
                         \le C_1 h_n .                           \tag{4}
$$
For detail choose an integer $C_2\ge10$ with
$2^{C_2}q_0/2>1$. Use $N=C_2+\lceil\log_2 R_n\rceil$,
$M=2^d$ the least power of four at least $16N$, and
$h_n=\kappa_0/\sqrt M$, where
$3\kappa_0\le 3q_0/10$ and $9\kappa_0^2<\alpha q_0$.
Apply the recursion of L230 (4) to $I,J_0=J$ with
$q=\min J-\max I\ge q_0$. Its bounds (5)–(6) still hold,
using $h_n$ in place of $h$. The checks for $k\ge d$ use
only these bounds. For $k<d$ use instead
$$
 |J_k|^2\le9\kappa_0^2\,2^{2k}/M
      <\alpha\,2^k q\le\min I\min J_{k+1}.
$$
The stopping check uses $2^Nq/2>R_n$. Every interval before
stopping stays in $(0,R_n]$, as does the final interval in
$[R_n/4,R_n]$. Thus the left side of (4) is at most
$(4N+\operatorname{osc}_{[1/4,1]} f)/H_n=O(h_n)$ as claimed.

Suppose $p$ is not regular. Given any $v>p$, choose the two
fixed bands above with $p,v$ in their respective interiors.
There is a **fixed** rational interval $I_*$ in the first
with $W(I_*)>3C_1|I_*|$. For large $n$ its partition into
$\lceil |I_*|/h_n\rceil\le 2|I_*|/h_n$ equal pieces must
contain one with oscillation exceeding $C_1h_n$.
By (4) every subinterval of the second band of length at most
$h_n$ has oscillation at most $C_1h_n$. Partitioning any fixed
rational interval $J_*$ there yields
$W(J_*)\le C_1|J_*|$ on passing to the limit. Thus every
$v>p$ is regular. There is at most one exceptional point.

## 3. The square equations constrain the derivative

On each component of regular points, either $G$ is constant or
$$
                     G'(v)=1/(Av+B)                              \tag{5}
$$
for constants $A,B$ with the denominator nowhere zero there.
Here is a proof requiring no differentiability of the original
angles.

Work on any relatively compact open subinterval $U$ of that
component with $\sup U<2\inf U$. At any four differentiability
points $x,y,a,b\in U$ satisfying $x+y=a+b$ and $x\ne y$, put
$d_x=G'(x)$ and similarly for the other points. Then
$$
 d_x d_a d_b+d_y d_a d_b-d_x d_y d_b-d_x d_y d_a=0.              \tag{6}
$$
By symmetry take $x<y$. With $y=a+b-x$, the left side is the
Jacobian determinant in $x,a,b$ of
$$
 P=(G(x)-G(y),G(a)-G(y),G(b)-G(y)).
$$
The map is differentiable at the chosen triple. On a closed
cube about it small enough to retain $x<y$ and all four
arguments in $U$, use the following approximation:
$$
 P_n=(g_n(x)-g_n(y),g_n(a)-g_n(y),g_n(b)-g_n(y))
                   -(p_X,p_Z,p_W)/H_n.                          \tag{7}
$$
The phases are those of [L33 §1](radial.md), well defined
since $|a-b|<\sqrt{xy}$. They are unchanged under the common
scaling of radii squared by $1/R_n$. The convergence to $P$
is uniform. A value in $H_n^{-1}\mathbb Z^3$ would give an
actual square, since the centering constant cancels.

If the derivative $T$ at the center were invertible, choose
the cube so small that $T^{-1}$ applied to the remainder of
the linear approximation has maximum norm less than a quarter
of the cube half-width throughout. Let $k_n/H_n$ be a nearest
lattice point to the central value of $P$. Then
$T^{-1}(P_n-k_n/H_n)$ has strict opposite signs on each pair
of corresponding faces for large $n$. Poincaré–Miranda gives
a forbidden square, proving (6).

Let $D$ be the full-measure differentiability set in $U$, and
$E\subset D$ the set of nonzero derivatives. If $E$ is null,
absolute continuity gives constancy. Otherwise for every
sufficiently small signed $h$, there is a positive measure of
$x$ with $x,x+h\in E$, by continuity of translations in
$L^1$. For any $z,z+h\in D$ choose such an $x\ne z+h$ and
apply (6) to
$$
                  (x,a,b,y)=(x,x+h,z,z+h).
$$
Three nonzero derivatives force the fourth nonzero. Thus
$z\in E$ if and only if $z+h\in E$. Chaining small steps
through the dense set $D$ proves $E=D$.

Divide (6) by the product of derivatives. For $q=1/G'$ on $D$,
$$
 q(z+h)-q(z)=q(x+h)-q(x)=c(h).
$$
The increment is independent of the pair, since $x$ may be
chosen to work simultaneously for any two pairs. For small
$h,k$ use three points $z,z+h,z+h+k\in D$ to obtain local
additivity of $c$. On a positive-measure subset of $D$,
$|q|$ is bounded. The translation argument on this subset
bounds $c$ near zero. Local additivity and boundedness imply
continuity at zero by taking integer multiples, then
$c(h)=Ah$ locally by rational approximation. Another chain of
small steps gives $q(v)=Av+B$ on $D$. A Lipschitz bound for
$G$ on $U$ bounds $|q|$ away from zero there by density.
Integrating gives (5) everywhere on $U$. The alternatives and
constants agree on overlapping intervals, proving the assertion
on the component.

## 4. Removing the possible exceptional point

Suppose $p$ is exceptional. On either side the limit $G$ is
bounded near $p$ by the compact bounds of §2. In case (5)
this forces $Ap+B\ne0$, since a pole would give logarithmic
divergence. Thus each side has a Lipschitz extension to $p$.

The infimum of $W(I)$ over rational intervals containing $p$
in their interior must be positive. Otherwise rational
neighborhoods shrinking to $p$ with $W$ tending to zero
would give a common one-sided value. On each interval about
$p$, the $g_n$ would converge uniformly to this continuous
extension, by using one such neighborhood and compact
convergence on its complement. The two Lipschitz bounds would
then give regularity at $p$.

Consequently, after further extraction, there are intervals
$[l_n,r_n]$ shrinking to $p$ on which the two endpoint values
of $g_n$ converge to **distinct** numbers $L,R$. Indeed take
two extremizers in each of a shrinking sequence of rational
neighborhoods at sufficiently late indices, and use boundedness.
Fix small $\epsilon>0$ with $(1+\epsilon)/(1-\epsilon)<1.01$.
Apply [L32](recurrence.md) on
$[p(1-\epsilon),p(1+\epsilon)]$ in the rescaled variable,
dividing its additive loss by $H_n$. This gives
$$
     |L-R|\le4\operatorname{osc}_{[p(1+\epsilon),2p(1+\epsilon)]}G .
$$
Hence $G$ satisfies (5) on the right with $Ap+B\ne0$.

Fix $a_0,b_0$ slightly to the right of $p$, with
$y_0=a_0+b_0-p$. For $y=a+b-p$ define
$$
       Q(a,b)=(G(a)-G(y),G(b)-G(y)).
$$
Its derivative $T$ at $(a_0,b_0)$ is invertible. Indeed the
determinant is
$$
 d_{a_0}d_{b_0}d_{y_0}\big((Ay_0+B)-(Aa_0+B)-(Ab_0+B)\big)
             =-d_{a_0}d_{b_0}d_{y_0}(Ap+B)\ne0.
$$

In (7) let $x\in[l_n,r_n]$ and let $(a,b)$ run over a small
fixed closed square centered at $(a_0,b_0)$. All of $a,b,a+b-x$
stay in a compact subinterval to the right of $p$, with
$x<a+b-x$ and the strict L33 width inequality for the phases.
The last two components of (7) approach $Q(a,b)$ uniformly,
also in $x$. Choose the lattice target nearest
$$
            \big((L+R)/2-G(y_0),\,Q(a_0,b_0)\big).
$$
After subtraction of this target apply $T^{-1}$ to the last
two coordinates only. As in §3 their face signs are strict
and opposite for a sufficiently small square and large $n$.
The first coordinate has strict opposite signs at $l_n,r_n$,
since the square can also be chosen to keep the variation
of $G(a+b-x)$ from $G(y_0)$ below $|L-R|/8$ for large $n$.
Poincaré–Miranda gives the contradiction. This eliminates $p$.

## 5. First passage through large unit increments

We now have local uniform convergence on $(0,\infty)$.
The normalization gives $G(1)=0$. A nonconstant affine limit
violates (3) as $v\to\infty$. Thus §3 gives either zero or
(2), since $Av+B$ cannot vanish at any positive radius.

Write $F(s)=f(e^{-s})$, $D(s)=F(s+1)-F(s)$ for $s\ge0$.
In the above convergence, uniformly on bounded intervals of $h$,
$$
 \frac{D(s_n+h)}{H_n}\longrightarrow
             G(e^{-h-1})-G(e^{-h})=:d(h).                       \tag{8}
$$
In (2) this increment has constant nonzero sign. Its magnitude
is constant if $b=0$, and strictly decreases to zero as
$h\to+\infty$ if $b>0$, since the absolute derivative of
$G(e^{-h})$ is $|K|/(1+b e^h)$.

Suppose $D(s)$ is not $o(s^{3/2})$. Reflecting the arm if
necessary, take $S_n\to\infty$ and $\eta>0$ with
$D(S_n)\ge\eta S_n^{3/2}$. Set $H_n=\eta S_n^{3/2}/2$.
Let $b_n$ be the **first** hit of $2H_n$ by $D$ on $[0,S_n]$
and $a_n$ the last hit of $H_n$ before $b_n$, for large $n$.
Throughout $[a_n,b_n]$ one has $1\le D/H_n\le2$ and
$s\asymp S_n$, by L230.

Choose any centers $s_n\in[a_n,b_n]$. The compactness argument
applies with these $H_n$. Every resulting limit has
$d(0)\ge1$. Pass further so that $b_n-s_n$ tends to
$\ell\in[0,\infty]$.

* If $\ell=\infty$, then $d(h)\ge1$ for every fixed $h\ge0$.
* If $\ell<\infty$, (8) gives $d(\ell)=2$. For every fixed
  $h<\ell$ the first-hit property gives $d(h)\le2$, including
  negative $h$ before the chosen excursion.

Both alternatives exclude strict decrease to zero. Thus $b=0$
in (2) and $G(e^{-h})=h\,d(0)$. Since every choice of centers
has a subsequence of this kind, we have
$$
 \sup_{\substack{s\in[a_n,b_n]\\0\le v\le1}}
 \frac{|F(s+v)-F(s)-vD(s)|}{H_n}\longrightarrow0.               \tag{9}
$$
Indeed centers witnessing failure would contradict uniform
convergence along their subsequence.

Use the inverse chart of [L231 §2](logbarrier.md) on the
subexcursion from $D/H_n=3/2-\rho$ to $3/2+\rho$, staying
between those levels. Such a subexcursion exists by continuity.
Only this interval is needed in the proof there. Estimate (9)
gives its required phase error, hence an actual square for
large $n$. We conclude $D(s)=o(s^{3/2})$.

Finally (8) now gives $d(0)=0$ in every limit from §1,
which rules out (2) altogether. Local uniform convergence
along subsequences to zero gives the first claim of (1).
Summing the unit increments gives the second. For the last,
use the integral of $f(u)-f(v)$ on $0<v<u$. The dyadic
sum in [L230 §4](laggedradial.md) has the same summable
majorant after dividing by $u(\log(1/u))^{3/2}$, and each
fixed dyadic contribution tends to zero. This proves (1).

The compactness estimate (4) uses the specific normalization
$s_n^{3/2}$. At smaller normalizations the loss of four turns
at each reflection can dominate the available oscillation on
a starting piece. The argument by itself does not bound all
unit increments, or cover an arm with repeated visits to
centered circles.
