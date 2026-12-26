# A square-free spiral arc with odd total local count

Status: Proof draft

## 1. A local obstruction to a vanishing argument

There is a positive Jordan traversal with an open arc about a tip
having both properties below.

* There is **no square of positive side on the arc**, in any vertex
  order.
* The **total** signed all-good rectangle reading of
  [L179](arcflux.md), restricted to that arc at every sufficiently
  small forward gap, is odd. The same holds for the positive circular
  progression reading of [L205](stepdiam.md) at these gaps.

The closing arc contains a square. The example refutes the implication
from square exclusion on a neighborhood to vanishing of its local
count. In [C37](spiralphase.md) a single branch has degree $+1$.
Here we must account for **all** other branches as well.

Use the two arms and closure of [C37 §4](spiralphase.md) with parameters
$\omega>0$, $0<\Delta<\pi$ close to the values
$$
       \omega_*=\frac{\pi}{4c},\qquad \Delta_*=\frac{\pi}{2},
       \qquad c=\log\sqrt2 .
$$
At radius $0<r\le2$ put $P_\omega(r)=r\exp(i\omega\log r)$.
Come inward on $e^{i\Delta}P_\omega(r)$ and go outward on
$P_\omega(r)$, with a common tip at zero. Join at radius two by
the positive circular arc with the outward detour giving a unit
square as in [C37](spiralcut.md). The detour fits since
$\Delta>2\arctan(1/8)$. Write
$$
 F_\omega(Z)=\arg Z-\omega\log|Z|\pmod{2\pi},\qquad Z\ne0.
$$
The full arms at all positive radii have phases $\Delta,0$
respectively. Multiplication by $P_\omega(r)$ preserves each full arm.

Use clock $-r$ on the first arm and $+r$ on the second, rescaling
the period by a constant if desired. Our open arc is $(-1,1)$ in
these units. We will find parameters at which even the **full**
arms together with zero contain no square.

## 2. Counting all the local rectangles

Fix $0<g<1/2$. In first clock $p$ put $V=\gamma(p)$,
$R=\gamma(p+g)$ and $w=R-V$. Use the targets
$$
           S=V-i(1+t)w,\qquad Q=R-i(1+t)w,\qquad t>0 .
$$
Count minus the degree in $(p,t)$ of the two signed distances in
order $S,Q$, positive inside, selecting all-good hits in clock order
$V,S,Q,R$ with the forward span in the open arc.

Every hit straddles the tip strictly. Indeed
$|Q|^2-|S|^2=|R|^2-|V|^2$, impossible on either strictly radially
monotone arm, including an interval ending at zero. Thus it suffices
to use $-g\le p\le0$ with both ends clear. This is also the count
obtained by cutting only at the clock of $S$ in $(-1,1)$ since a span
of this size meeting that arc lies within the arms.

On compact positive gap bands $|w|$ has a positive minimum, giving
a common finite upper truncation for $t$ by size. The goodness and
order tests are locally constant on the hits as in [L175](fourgood.md).
These statements hold through small changes of both spiral parameters.
The traversals vary uniformly, even at zero by the radial bound, so
signed distances vary continuously by winding stability. When the
arms contain no square the face $t=0$ is clear, giving a well-defined
integer independent of $g$ on this range.

We will cross a single square at that face by varying the spiral
parameters. Its transverse sign need not be determined. A change by
one in absolute difference ensures odd degree on one side.

## 3. Squares with a vertex near zero

In positive geometric order write the square as $V,S,Q,R$, choosing
$S$ as a vertex of least radius. Suppose the ratio of the least
to greatest radius tends to zero along squares on the full arms
with parameters tending to $(\omega_*,\Delta_*)$. Scale to maximum
radius one by a phase-preserving similarity. In any limit $S=0$,
$V=iQ$, $R=(1+i)Q$ and $Q\ne0$. In particular $S$ is eventually
the unique least-radius vertex. Since the phase difference from
$Q$ to $V$ tends to $\pi/2$, $Q$ must be outgoing and $V$ incoming.
Also $R$ is outgoing since $F_{\omega_*}(1+i)=0$.

Divide by the outgoing $Q$. In this normalization write
$$
 S=z,\qquad Q=1,\qquad R=1+i(1-z),\qquad V=z+i(1-z).
$$
Put $\ell=x+iy=\log(R/(1+i))$ near zero. Thus
$$
       z=\frac{2(1-e^\ell)}{1+i},\qquad
       R=(1+i)e^\ell,\qquad V=i(2e^\ell-1).
$$
The two base phase conditions solve exactly for the parameters as
a real analytic map $T$,
$$
       T(\ell)=(\omega,\Delta),\qquad
       \omega=\frac{\pi/4+y}{c+x},\qquad
       \Delta=\pi/2+F_\omega(2e^\ell-1).                         \tag{1}
$$
Use the branch near zero of the phase at $1$. For $\ell\ne0$ the
remaining condition is
$$
                      F_\omega(z)=0\ \text{or}\ \Delta
                      \pmod{2\pi}.                              \tag{2}
$$
At $\ell=0$ the tip itself completes the square only at the central
parameters. The sequential argument above means that for **any**
sufficiently small chart at zero in (1), there are a parameter
neighborhood and $\eta>0$ such that every square of radius ratio
below $\eta$ is described by that chart. No traversal-order
assumption was used in this classification.

## 4. Resolving the fold

The derivative of $T$ has rank one at zero. We need to check the
other local solution of (1). Use coordinates $(\omega,x)$, so
$y=\omega(c+x)-\pi/4$. At fixed $\omega$ direct differentiation gives
$$
       \frac{\partial\Delta}{\partial x}
         =\frac{-2(1+\omega^2)e^x\sin y}{|2e^\ell-1|^2}.          \tag{3}
$$
Thus $\Delta$ has a nondegenerate maximum at
$x_0(\omega)=\pi/(4\omega)-c$. Locally the drop from the maximum
is $(x-x_0)^2$ times a positive analytic function, by Taylor expansion.
Taking its positive square root as a factor on $x-x_0$ gives a
coordinate in which the two solutions are reflections. In a small
chart there are exactly two solutions off the fold for values
attained sufficiently near zero. The second satisfies
$$
 x'=2x_0-x+O((x-x_0)^2),\qquad
 \ell'=\ell-2y(1/\omega_*+i)+O(|\ell|^2).
$$

Write $\ell=s v$ for $s>0$ small and $|v|=1$. For
$v_*=(1+i\omega_*)/|1+i\omega_*|$, the displayed linear reflection
sends $v_*$ to $-v_*$. Since $z$ has a simple zero in $\ell$,
the limiting ratio $z(\ell')/z(\ell)$ on that ray is $-1$.
Its phase tends to $\pi$ modulo $2\pi$. Choose a small closed arc
of directions with $v_*$ in its relative interior and $\Im v>0$.
By shrinking the arc and the range of $s$, uniformly on it we have
the following properties.

* $T$ is regular at $s v$ by (3).
* If $F_\omega(z(sv))=0$, the other solution has phase distinct
  from both $0$ and $\Delta$, by the phase of the ratio.

Here and below $\omega,\Delta$ on the ray mean $T(sv)$. Take the
chart of §3 inside this fold chart.

## 5. Avoiding all squares of comparable radii

Shrink to a closed parameter box about the central values as in §3.
Let $B$ consist of the parameters there admitting a square on the
full arms with least to greatest radius ratio at least $\eta$.
The set $B$ has empty interior by [C37 §§2–3](spiralphase.md).
Outside countably many rates, only countably many phase differences
permit any square on the arms.

Normalize the greatest radius to one. The four radii lie in
$[\eta,1]$ and the normalized side has a uniform positive lower
bound. Otherwise a limit at positive radius would have all corners
on one arm, since the phases are separated. The arms are smooth
regular arcs there with derivatives continuous in the parameters.
All small secants in that neighborhood lie in a narrow double cone
about the limiting tangent, contradicting perpendicular sides.

The incidence with this normalization is compact, so $B$ is closed.
For **each fixed ray** as in §4, the small $s\ge0$ with $T(sv)\in B$
form a finite union of closed intervals and points. Here we use the
standard local finiteness of connected components of semianalytic
sets (Bierstone and Milman, *Semianalytic and subanalytic sets*,
[§2](https://doi.org/10.1007/BF02699126)). Indeed, on a small closed
$s$ interval include the four radii in $[\eta,1]$ with maximum one,
each assignment of arms and each geometric ordering. The complex
points are real analytic in these variables on a neighborhood of
the box, since the radii are bounded away from zero. Use the square
equalities and the positive lower side bound. This is a compact
semianalytic set, hence has finitely many connected components.
Their projections to the line are compact intervals or singletons.

Some ray therefore avoids $B$ for all sufficiently small $s>0$.
Otherwise on each ray an interval starting at zero would lie over
$B$. For every sufficiently large integer $m$ take the closed set
of directions in our arc for which $T(sv)\in B$ throughout
$0\le s\le1/m$. These sets would cover the arc, so one would contain
an open subarc by Baire's theorem. On the corresponding open sector
$T$ is a local diffeomorphism by §4, contradicting the empty interior
of $B$.

## 6. A single transverse crossing

Fix the ray supplied by §5. Along it a continuous real lift has
$$
 F_{\omega(s)}(z(sv))=-\omega_*\log s+C+O(s|\log s|),\qquad
 \frac{d}{ds} F_{\omega(s)}(z(sv))=-\frac{\omega_*}{s}+O(|\log s|).
$$
Both estimates follow by writing $z(sv)=s$ times a nonvanishing
analytic factor. Thus it crosses $2\pi k$ transversely for every
large positive integer $k$. Choose such an $s_*$ sufficiently small.
The other preimage fails both conditions in (2) by §4, and the
first has phase zero, distinct from $\Delta$. The origin case is
excluded by (3) and the strict maximum at the central parameters.
All comparable-radius squares have been excluded by §5.
Consequently, up to phase-preserving similarities there is precisely
one square on the full arms here. On either side in a sufficiently
small interval there are **no squares**. Indeed the two local inverse
branches of $T$ vary continuously there, and the indicated zero of
(2) is simple.

The normalized square has $V$ incoming, then $S,Q,R$ outgoing with
$0<|S|<1<|R|$. For fixed $0<g<1/2$ there is just one labeling in
the short arc count. Multiply by $P_\omega(b)$ with
$b=g/(|V|+|R|)$. The first clock is $-b|V|$ and the last is $b|R|$.
Cyclic shifts would have to wrap around the rest of the closed curve.

These square labels are good. Check first the limiting normalized
square $V=i,S=0,Q=1,R=1+i$ on the central traversal. Close each
successive arc by its chord back to the start. Each resulting loop
has winding zero about the other two poles.

* The $VS$ and $SQ$ loops lie in the closed unit disk and reach
  radius one only at $V$ and $Q$, respectively.
* The $QR$ loop lies in the sector from $0$ to $\pi/4$ in argument,
  missing the origin and $V$.
* On $RV$ the argument change about zero is
  $\Delta_*-\omega_*c=\pi/4$, reversed by the chord. The whole loop
  misses $[0,1]$, since it stays at radius at least one with equality
  only at $V$. Thus its winding vanishes at $Q$ as well.

These checks give goodness as in [C37 §3](spiralcut.md). The labels
persist to the nearby normalized squares by continuity of the arcs
and distinct poles. They persist under scaling down by $P_\omega(b)$
along the same arms by local constancy.

## 7. Verifying the degree jump at fixed gap

We must verify transversality **with the gap fixed**. Work locally
at the scaled crossing. Allow a general positive square with vertices
$\widehat V,\widehat S,\widehat Q,\widehat R$ near it and the ray
parameter $s$. This gives five real variables. Use local real lifts
of the four phase equations placing the vertices on their assigned
arms and add the equation
$$
                  |\widehat V|+|\widehat R|-g=0.
$$

To see that this system has invertible derivative, use
$\widehat Q\ne0$ and $z=\widehat S/\widehat Q$ as the complex
coordinates on squares. Divide the other vertices by $\widehat Q$
as in §3, subtracting its phase from their equations. First eliminate
the argument of $\widehat Q$ by its outgoing phase. The two normalized
base equations now eliminate $\ell$ at each $s$ by (1) and (3).
Explicitly their derivative in the two parameters at fixed $\ell$
is triangular with nonzero diagonal $-(c+x),-1$. Thus regularity
of $T$ gives invertibility in $\ell$, and $\ell$ is a nonsingular
coordinate in $z$. The remaining normalized equation at $S$ crosses
transversely in $s$ by §6. Finally the gap equation has derivative
$g>0$ in $\log|\widehat Q|$.

Conversely use $\widehat V,\widehat R$ as square coordinates, which
determine the other two vertices by the rectangle formula at $t=0$.
Eliminate both base arguments by their phase equations and one
base radius by the gap. This leaves the first clock
$p=-|\widehat V|$ and $s$. The two remaining target equations
therefore have invertible derivative in $(p,s)$. Signed distances
give the same regularity since each local phase is a smooth defining
function with nonzero normal derivative on its arm away from zero.

On the box in $(p,t,s)$ of §2 with $s$ in a short closed interval
about $s_*$, the two-output boundary degrees sum to zero on the
compact selected class. This is the boundary calculation of
[L175 §5](fourgood.md), now with $s$ replacing the variable gap.
Both $p$ ends and the top $t$ face are empty. On $t=0$ the single
regular zero contributes $+1$ or $-1$. Thus the two local rectangle
integers at the ends of the interval differ by one in absolute
difference. Choose the odd side. By §2 this works for every
sufficiently small fixed gap. Each ray interval supplies an
existence conclusion. We have not certified which side is odd for
a given numerical pair.

## 8. The circular reading on the same arc

At these final square-free arm parameters, use the deformation of
[L205 §3](stepdiam.md) at fixed gap with the same local order.
For its targets one has
$$
 |Q|^2-|S|^2=(1+2\lambda\cos\delta)(|R|^2-|V|^2).
$$
Indeed $Q-S$ is the displayed multiple of $R-V$ and the two
midpoints differ perpendicularly to the base. Again neither $p$ face
can contribute. At all ordered hits the span is in the disk about
zero of radius $\max(|V|,|R|)$, touching at a base end. This excludes
flat hits as in L205 §2. All truncations and labels therefore persist
to the circular progression count. Its total is the same odd integer.

The isolated calculation here uses the actual signed distances
and good labels on a **closed curve containing a square elsewhere**.
A proof ruling out odd concentration must use information beyond the
absence of squares on the concentrating arc.

[Local numerical checks of the crossing](../SPIRALJUMP.md)
