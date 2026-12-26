# A rotating cut meets an aligned progression on two spirals

Status: Proof draft

## 1. Which comparison fails

For a base $V=\gamma(p)$, $R=\gamma(p+g)$ put $w=R-V$. The
[L201](stepgap.md) configurations considered here have positive turn
and all four corners good. A projection cut uses a unit normal $n$.
At a hit where one of $V,R$ supports the entire forward span in this
projection, $(in)\cdot w$ cannot vanish. Indeed if $w$ is parallel
to $n$, the two outer vertices project strictly beyond opposite ends
of the base.

One might try to choose such cuts continuously as the projection
line rotates and separate the two signs of $(in)\cdot w$. Here is a
local obstruction. On a specific positive Jordan curve, fix a small
clock band $0<g_1<g_2$ near the spiral tip. Let $H(n,p,g)$ be continuous,
positive at $g_1$ and negative at $g_2$, uniformly for all directions
and all relevant first clocks. There is an all-good hit on the cut
$H=0$ **with $w$ parallel to $n$**. It suffices to define $H$ on the
family of bases below, for every unit $n$. This includes cuts indexed
by unoriented lines by taking $H(-n,p,g)=H(n,p,g)$.

The curve contains an explicit square. The example tests the
continuity argument using local step geometry. It does not preclude
comparisons using additional consequences of global square exclusion.

## 2. Fitting three points to one spiral

Use radians and natural logarithms. Set
$$
 a=e^{i\delta}=(7+24i)/25,\quad
 V=-.30+ih,\quad R=V+1,\quad S=V-a,\quad Q=R+\bar a.
$$
These points satisfy L201 (1) exactly, with $0<\delta<\pi/2$.
For $h\in[.920,.923]$ write $\phi_Z=\operatorname{Arg}Z$ in
$(-\pi,\pi]$ and $r_Z=|Z|$. We will use the strict bounds
$$
\begin{array}{c|cc}
 Z&r_Z&\phi_Z\\\hline
 S&(.581,.582)&(-3.078,-3.072)\\
 V&(.967,.971)&(1.885,1.887)\\
 Q&(.980,.981)&(-.041,-.037)\\
 R&(1.155,1.159)&(.920,.922).
\end{array}                                                       \tag{1}
$$
For two points in order of increasing radius put
$$
 B(X,Y)=\frac{\phi_Y-\phi_X}{\log(r_Y/r_X)} .
$$
The difference $B(S,Q)-B(Q,R)$ is in $(-.051,-.050)$ at $.920$
and $(.048,.049)$ at $.923$. By continuity choose any intervening
zero. Write $\omega$ for the common value, so $5.78<\omega<5.84$.
The bounds and sign checks are detailed in §6. Uniqueness is
unnecessary.

For $0<r\le2$ put
$$
 z_Z(r)=r\exp\big(i[\phi_Z+\omega\log(r/r_Z)]\big).
$$
Follow $z_V$ inward from radius 2 to the origin, then $z_R$ outward
from zero to radius 2. Both arms extend continuously to zero.
The outgoing arm contains $S,Q,R$ at the stated radii, with the
actual changes of argument $\phi_Q-\phi_S$ and $\phi_R-\phi_Q$.
At every common positive radius the incoming angle exceeds the
outgoing one by
$$
 \Delta=\phi_V-\phi_R+\omega\log(r_R/r_V)\in(1.95,2.05).
$$
Thus the two simple arms are disjoint away from zero.

## 3. Closing the curve and checking the angle labels

Join the outgoing end to the incoming end by the counterclockwise arc
of radius 2 through angle $\Delta$, with the following outward detour.
In coordinates rotated so the angular midpoint points along the
positive horizontal axis, remove the open central subarc between
angles $\pm\arctan(1/8)$. From its lower end go radially out to
$(4,-1/2)$, then visit
$$
                (5,-1/2),\quad (5,1/2),\quad (4,1/2)
$$
and return radially to the upper end. The replacement stays in the
removed sector and strictly outside radius 2 except at the joins.
It gives a Jordan curve with a unit square. The rightmost edge is
traversed upward, so the bounded component lies to its left and the
orientation is positive. The replacement preserves the net angular
change $\Delta$ about zero.

The four clocks are in order $V,S,Q,R$. Close each successive arc by
the chord back to its start. Each resulting loop has winding zero
about both remaining points.

* The $VS$ loop lies in the closed disk of radius $r_V$, excluding
  $Q,R$ by (1).
* The $SQ$ loop lies in the closed sector $[\phi_S,\phi_Q]$ of width
  less than $\pi$, excluding $V,R$. The $QR$ loop similarly lies
  in $[\phi_Q,\phi_R]$, excluding $V,S$. These sectors are convex.
* On $RV$ the outward spiral, closure and inward spiral give total
  change $\omega\log(2/r_R)+\Delta-\omega\log(2/r_V)=\phi_V-\phi_R$.
  The chord $VR$ reverses it in the upper half-plane. Thus this loop
  has winding zero at the origin. The radial segments from zero to
  $S,Q$ have negative ordinate away from zero and miss the chord.
  The one to $S$ cannot meet the $RV$ arc by radius. The one to $Q$
  can reach only the incoming arm, at radii from $r_V$ to $r_Q$.
  Its angles there lie between $1.88$ and $2$ by (1) and
  $\phi_V+\omega\log(r_Q/r_V)<2$. This excludes $\phi_Q$.

At any of the four poles use the two successive arcs between the
other three points avoiding that pole. The vanishing windings make
their lifted angular changes equal to those on the two corresponding
chords. The quadrilateral in the stated order is strictly convex,
so those directions and their intermediate chord directions fit in
its interior corner of width less than $\pi$. This gives exactly
the four good tests of [L175](fourgood.md) since the arcs are paths
in the punctured closed Jordan disk.

## 4. The unavoidable alignment

For every $0<t\le1$ multiply the four points by
$$
                       b(t)=t\exp(i\omega\log t).
$$
This takes each point to the same arm at $t$ times its radius.
Clock order and the shape persist. The angle tests persist too, by
local constancy on distinct convex configurations, or by continuity
of the eight integer windings just computed.

Choose a period-one clock proportional to radius on each arm with
the same positive rate $k$ of clock per unit radius. For example
use $k=1/6$ and give the remaining third of the lap to the closure.
With zero clock at the tip, the lifted first clock and span are
$$
                 p(t)=-k t r_V,\qquad g(t)=k t(r_V+r_R).
$$
Take any $0<g_1<g_2\le g(1)$. The bases have $w(t)=b(t)$.
Set $n(t)=b(t)/t$. The continuous function
$H(n(t),p(t),g(t))$ has opposite signs at the two corresponding
values of $t$. At a zero the base is aligned. The projections of
$S,Q$ along $n(t)$ lie $7t/25$ beyond the respective base ends.
The whole forward span can be confined to any prescribed neighborhood
of the tip by choosing $g_2$ small enough.

This also locates the discontinuity for a projection width cut. At
alignment, both extremal projection values on the span occur strictly
inside it since $V,R$ are strictly between the values at $S,Q$.
For this *fixed* normal the width is locally constant in both span
endpoints. Avoiding the exceptional widths for one direction does
not supply continuous choices through a rotation.

## 5. Local sign of the hit

This family has a nonzero local degree at every fixed span in §4.
Here is a transverse calculation independent of the angle argument.
Use the unscaled configuration. At fixed gap let $u,v$ denote the radii
of the first and last base points respectively. Increasing $p$ decreases
$u$ and increases $v$, so $\log(v/u)$ increases with nonzero derivative.
Locally apply a direct spiral similarity fixing the first point at
$V$ by multiplying by $b(r_V/u)$, with the same formula for $b$ at
arguments above one. This preserves local sides and moves the last
point with velocity $D_R=(1+i\omega)R$ per unit of $\log(v/u)$.
The transformed arms agree locally with the original arms because
the four points are separated from their ends.

Write $D_Z=(1+i\omega)Z$. At $S,Q$ the oriented tangent is along
$D_Z$, so the inward derivative on a vector $U$ is
$\det(D_Z,U)/|D_Z|$. Suppress these positive denominators. In columns
$\log(v/u),\delta$ the two signed-distance rows are
$$
 \begin{pmatrix}
 \det(D_S,-aD_R)&\det(D_S,-ia)\\
 \det(D_Q,(1+\bar a)D_R)&\det(D_Q,-i\bar a)
 \end{pmatrix}.
$$
The first column has both entries equal to
$$
 (1+\omega^2)(-24h^2/25+32h/25+126/625).
$$
The lower minus upper entry in the second column is
$48h/25+48\omega/125-57/25$. The parenthesis in the first formula
exceeds $.55$ and the difference exceeds $1.70$. The determinant is
positive. Changing the second coordinate to $-\delta$ then negating the
degree as in L201 gives local reading $+1$. Similarity gives the same
sign on the scaled family. This does not count other hits at that gap.

## 6. Rational checks

From the lab directory run

~~~sh
python3 spiralcut.py
python3 -m unittest test_spiralcut
~~~

The [checker](../spiralcut.py) uses rational arithmetic. For the
four arguments in (1) use
$$
 \phi_V=\pi/2+\arctan(.30/h),\quad
 \phi_R=\pi/2-\arctan(.70/h),\quad
 \phi_S=-\pi+\arctan((.96-h)/.58),\quad
 \phi_Q=-\arctan((.96-h)/.98).
$$
All these arguments and each radius are monotone over the chosen
height interval. At the two ends use the alternating arctangent
series through 32 and 33 terms for lower and upper bounds. Use
$\pi=16\arctan(1/5)-4\arctan(1/239)$. For $A\ge B>0$ squared radii,
set $x=(A-B)/(A+B)$. Then $\log\sqrt{A/B}$ lies between
$\sum_{j=0}^{15}x^{2j+1}/(2j+1)$ and that sum plus
$x^{33}/(33(1-x^2))$ by the geometric tail bound. Substitution
gives the two sign intervals in §2. For the common rate use
$3.031<\phi_Q-\phi_S<3.041$ and (1), then substitute those bounds
into the expressions in §§2–3. The Jacobian bounds use the indicated
extreme values of $h,\omega$ in each term. The
[tests](../test_spiralcut.py) include a separate expansion of the two
normal derivatives. These computations check inequalities for the
example. The conclusions about the cut use the continuous family.

[Keeping the branch while removing every square from the arms](spiralphase.md)
