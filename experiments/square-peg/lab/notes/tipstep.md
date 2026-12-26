# A circular progression through each early graph point

Status: Proof draft

## 1. Eliminating the line and the opposite turn

Take an inward tip as in [L187](cuspray.md) between arbitrary continuous
graphs $f<b$ for $0<x\le c$, both zero at zero. The positive traversal
enters on $b$ and leaves on $f$. Assume all-good square exclusion and a
sufficiently short contact arc $I$ in the chart, with the tip strictly
inside it and $\mu(I)\ne0$. No slope bound will be used.

Then **every sufficiently early point on either graph** occurs as the
corresponding middle point $V$ or $R$ of a circular progression
$$
 V=(q,b(q)),\quad R=(x,f(x)),\quad w=R-V,\quad
 S=V-e^{i\delta}w,\quad Q=R+e^{-i\delta}w,\quad
                         0<\delta<\pi/2 .                       \tag{1}
$$
The clock order is $V,S,Q,R$, all corners are good, and the full span
is inside the chart. One may prescribe $q$ or $x$ separately. Under
full square exclusion the local reading $\nu(I)$ of [L201](stepgap.md)
here equals $\mu(I)$.

First inspect any short selected hit of L201 meeting the interior cut
at $S$, for either sign of $\delta$. Take the span small enough that
the hit stays inside the chart. Since $Q-S$ is a positive enlargement
of $R-V$, strict projection order on a single graph is impossible.
The span must strictly straddle the tip. Put
$$
 h=b(q)-f(x),\qquad d=x-q,\qquad C=\cos\delta,\qquad D=\sin\delta .
$$
Then
$$
 S_x=q-Cd-Dh,\quad Q_x=x+Cd-Dh,\quad
 S_y=b(q)+Ch-Dd,\quad Q_y=f(x)-Ch-Dd.                            \tag{2}
$$
If $d>0$ then $Q_x>S_x$, so $Q$ must lie on the open lower bank
and $Q_x<x$. Thus $Dh>Cd$. At $R$ the rays to $V,Q$ both point
strictly left. The turn between them measured along the forward arc
from $V$ to $Q$ must lie strictly between $-\pi$ and $\pi$.
Indeed that arc misses the downward ray at the lower pole $R$,
and both directions are in the same left semicircle of this lift.
By L201 (2) the turn is $\pi-\delta$, hence $\delta>0$.
Reflection and reversal give the case $d<0$ at $V$.
For $d=0$ strict order at equal abscissa puts $S$ on the upper and
$Q$ on the lower bank, and $Dh>0$ with $h>0$.
In every case
$$
               h>0,\qquad Dh>C|d|,\qquad S_x<q,\quad Q_x<x.     \tag{3}
$$
This also excludes the flat case directly.

## 2. Why these hits have the rectangle degree

Here it suffices to use positive shapes. At small fixed clock span use
the turn-then-stretch homotopy of [L200 §2](circlestep.md) with the
cut $S\in I^\circ$. Keep positive strictly convex all-good hits.
Their order again forces the span across the tip since
$Q-S=(1-2\lambda\cos\theta)w$ with multiplier at least one.

The leg lengths are at least the base length. Thus L180 §3 excludes
hits on the contact cuts. The fixed span gives a positive lower bound
on base length and a uniform upper bound on $t$. At a limiting flat
hit the four points remain distinct in clock order, with
$S_x=q-\lambda d$ and $Q_x=x+\lambda d$. Again the span must strictly
straddle the tip. For $d>0$ the lower point $Q$ would have $Q_x>x$,
impossible, and similarly for $d<0$. Four points at the same abscissa
are impossible as well. Therefore no flat limit occurs and the signed
reading at the end of the homotopy, using only (1), is $\mu(I)$ by
[L179 §2](arcflux.md). This proves the stated comparison by §1.

As the span decreases to zero, all four clocks tend uniformly to the
tip since they straddle it. At a fixed small span $g_0$ the selected
hits are compact, so each of $q,x$ has a positive minimum there.
Append the output $q_*-V_x$ and variable $g$ as in L187 §2, with
$q_*$ positive below that minimum. Truncate tiny gaps, where this
output is positive. Its signs at the two ends agree with a decreasing
affine gap cut, so the augmented degree is $\mu(I)$.
The proof with $x_*-R_x$ is identical. This proves (1) with either
prescription.

## 3. A test using separate slopes on the two prefixes

For arbitrarily small $a,b_0>0$ suppose there are real $m,n$ with
$$
\begin{aligned}
 b(y)&\le b(a)+m(y-a)             &&(0\le y\le a),\\
 f(y)&\ge f(b_0)+n(y-b_0)         &&(0\le y\le b_0),\\
 y+m f(y)&\le a+m b(a)            &&(0\le y\le b_0),\\
 y+n b(y)&\le b_0+n f(b_0)        &&(0\le y\le a).
\end{aligned}                                                       \tag{4}
$$
Then $\mu(I)=0$ under all-good square exclusion. These are four
non-strict inequalities with no derivative or monotonicity requirement.

Indeed in §2 one can instead prescribe
$\max(V_x/a,R_x/b_0)=1$ for all sufficiently small positive $a,b_0$.
Use the output one minus this maximum, with the same end signs.
Write $s=S_x,z=Q_x$ at the resulting hit. Regardless of which graph
contains each point, (2) and (3) give
$$
 \frac{b(q)-b(s)}{q-s}
 \le\frac{Dd-Ch}{Dh+Cd}
 <\frac d h
 <\frac{Dd+Ch}{Dh-Cd}
 \le\frac{f(x)-f(z)}{x-z}.                                         \tag{5}
$$
The two strict margins against $d/h$ are
$C(h^2+d^2)/(h(Dh\pm Cd))$. If $q=a$, the first line of (4) now
forces $d>mh$, contradicting its third line at $y=x$. If $x=b_0$,
the second forces $d<nh$, contradicting the fourth at $y=q$.

The prefix test by itself also follows from L187 (1) by taking an
exit of its connected set from the same rectangle. The circular
progression supplies the actual three equal distances and the explicit
margins in (5). No uniform positive lower bound for these margins is
known here. With $m=n=0$ the test just asks for a simultaneous upper
record and lower record at a common abscissa. Staggered records can
defeat such an argument, as illustrated in [L96](stagger.md).

[Exact slope intervals and a repeating example](../TIPSTEP.md)
