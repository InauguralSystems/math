# A near-diameter companion at every small side from one endpoint

Status: Proof draft

## 1. A local condition

Let $(a,b)$ be an isolated ordered diameter pair of a Jordan curve
$\Gamma$. Write $D=|a-b|$, $n=(a-b)/D$ and $e=i n$. Assume **either**
of the following conditions at $a$.

* There is a regular $C^2$ arc through $a$ on which squared distance
  to $b$ has a nondegenerate maximum at $a$.
* The two arms from $a$ have distinct limiting unit secants $\tau_1,
  \tau_2$ with $n\cdot\tau_j<0$ for both. No monotonicity of either
  arm is required.

In any two prescribed neighborhoods of $a,b$, for **every** sufficiently
small $s>0$ there is a rectangle with two parallel edges of length
$s$, one in each neighborhood (take balls inside the neighborhoods).
These edges oriented in the same direction have opposite clock signs.
Thus the largest companion side tends to $D$ as $s\downarrow0$.
For any closed interval of lengths inside this sufficiently small
range, the solutions in those neighborhoods contain a compact
connected subset projecting onto the interval, even keeping the
four vertex clocks.

This is a degree proof. The arc at $b$ needs no regularity, nor is
there any global area assumption. Compare the density-one result of
[L274](oneside.md) for null traces and the prescribed-side result
of [L282](chordcylinder.md) for all Jordan curves.

## 2. The chord at the controlled end

Use a positive boundary traversal. Given $z$ near $b$, seek $A,A'$
near $a$ in forward order with
$$
              |A'-A|=s,\qquad (A-z)\cdot(A'-A)=0 .              \tag{1}
$$
We will then ask for $z'=z+A'-A$ on the other arc. In either case
there is a $C^1$ function $H(z)$ near $b$, with $H(b)=D$ and
$\nabla H(b)=-n$, satisfying
$$
 H(z)<D\ \text{on the punctured arc near }b,\qquad
       (A'-A)/s=-i\nabla H(z)+o(1) .                            \tag{2}
$$
The approximation is uniform on a fixed small closed neighborhood,
for the solutions used below.

### Smooth case

Use positive arclength $\alpha(t)$ with $\alpha(0)=a$ and
$\alpha'(0)=e$. The tangent direction follows from the outward
support $n$. Put $A=\alpha(t)$ and $A'=\alpha(t+s u)$. Use the
$C^1$ extension $V=u\int_0^1\alpha'(t+\lambda s u)\,d\lambda$
of $(A'-A)/s$. At $z=b,s=0,t=0,u=1$ the equations
$$
                    |V|^2=1,\qquad (A-z)\cdot V=0
$$
have invertible derivative in $u,t$. The first row is $(2,0)$
and the last entry of the second is the second derivative of half
the squared distance. Thus there is a continuous solution for small
$s,z-b$, with $u>0$. At $s=0$ it selects the local maximum $t(z)$
of the distance. Put $H(z)=|\alpha(t(z))-z|$. Its gradient is
$(z-\alpha(t(z)))/H(z)$ by stationarity. The unit tangent and the
chosen orientation give (2), using isolation for the strict inequality.

### Corner case

Write $\tau_-,\tau_+$ for the incoming and outgoing arm directions
viewed from $a$. Then
$$
      \frac{e\cdot\tau_-}{-n\cdot\tau_-}
                       <\frac{e\cdot\tau_+}{-n\cdot\tau_+}.
$$
Indeed the open half-plane beyond the support is exterior. On a
sufficiently small circle about $a$ truncate each arm at its first
hit going outwards. Close the resulting arc by the circular arc
through the exterior support direction. This loop surrounds a small
point just beyond the support, since the outward radial ray from
that point crosses the return once. Its interior near $a$ is the
exterior side of the Jordan boundary, so the loop runs clockwise.
Here and below the inside side of a shared subarc can be compared
by straightening it in a local Jordan chart. The clockwise return
through $n$ goes from the upper direction to the lower, proving
the order since the two limiting rays are distinct.

Use short fixed arm clocks increasing away from $a$. Write
$u=|A-a|/s$ on the incoming arm and $v=|A'-a|/s$ on the outgoing
arm. On a compact box of positive $u,v$,
$$
               (A'-A)/s=v\tau_+-u\tau_-+o(1).
$$
The limiting equations for $V=v\tau_+-u\tau_-$ are
$$
                |V|^2=1,\qquad (a-z)\cdot V=0.
$$
At $z=b$ there is one positive solution, with $V=e$, by the strict
slope order. Its derivative is invertible, since the two rays are
independent and the two gradients in $V$ are independent. Choose
a small open rectangle $U$ in the positive quadrant containing this
solution. For all $z$ close to $b$ the unique solution in its closure
is interior with $V=i(a-z)/|a-z|$.

Use the entire open preimage of $U$ in the two fixed arm clocks.
On its boundary the normalized equations (1) remain free of zeros,
also during straight interpolation to the limiting equations. This
follows from the uniform error and the strict boundary margin.
The map to the scaled radii has degree one over $U$ for all small
$s>0$, since each clock starts below and ends above its target
interval. In particular the equations have nonzero degree even with
backtracking. Every solution in this domain satisfies (2) with
$H(z)=|a-z|$, by compactness and uniqueness in the limiting box.
No continuous choice of these solutions has been made.

## 3. A degree on the rough arc

Use the local orientation-preserving coordinates
$$
       \Psi(z)=(r,w)=(D-H(z),(z-b)\cdot e).
$$
For solutions of (1) chosen as in §2, we have
$$
        \Psi(z+A'-A)-\Psi(z)=s(0,g(z))+o(s),\qquad g(z)>0,        \tag{3}
$$
where $g=e\cdot(-i\nabla H)$ is bounded away from zero near $b$.
This is the uniform first-order expansion in the fixed $C^1$ chart.
The first component vanishes to first order by orthogonality.

Take an excursion of the arc through $b$ with ends at $r=c>0$
and interior in $r<c$, using first hits from $b$ on both sides
for small $c$. Here $r$ has a strict minimum zero on the arc.
Traverse the excursion $Z(t)$ from the lower to the upper end
in $w$, for $0\le t\le1$, using physical points and writing
$R(t),W(t)$ for their two coordinates. This order is the negative
boundary traversal. Indeed close the chart arc by the vertical
segment down its right side. The resulting loop is clockwise and
near $b$ its interior agrees with the Jordan interior. Points
with $r<0$ close to $b$ are exterior to both, since $H>D$ puts
a point outside the closed diameter disk about a boundary point of
$\Gamma$. The closed Jordan domain lies in each such disk by
convexity. Take the whole excursion short enough to avoid any
half-lap ambiguity.

Write $g(t)=g(Z(t))$. We claim that on a fixed trimmed triangle
$t_1\le t\le u\le t_2$ the vector
$$
      F_s(t,u)=\Psi(Z(t))+s(0,g(t))-\Psi(Z(u))                  \tag{4}
$$
has nonzero degree at zero for all small $s>0$, even under a uniform
$o(s)$ perturbation on the boundary.

Choose small disjoint end intervals $[0,\delta]$, $[1-\delta,1]$,
so vectors from the upper to the lower end interval point within
$\pi/12$ of down. The middle has $\max R<c$. Take $0<\kappa<1/4$
so small that on the middle $R+\kappa W$ is strictly below its
value at zero, and $R-\kappa W$ strictly below its value at one.
Take $t_1$ at the last hit before the middle of a level of
$R+\kappa W$ strictly between its middle maximum and initial value.
Take $t_2$ at the first hit after the middle of a level of
$R-\kappa W$ between its middle maximum and final value.

The diagonal of the triangle maps up. On $t=t_1$ until the upper
end interval we have $F_r+\kappa F_w\ge\kappa s\min g$.
On $u=t_2$ except in the lower end interval we have
$F_r-\kappa F_w\le-\kappa s\min g$. In the omitted portions the
vectors point within $\pi/6$ of down for small $s$. All these
directional restrictions persist with strict half-plane inequalities
and slightly enlarged cones for any uniform $o(s)$ perturbation.
Following the boundary from $(t_1,t_1)$ to $(t_1,t_2)$ and then
$(t_2,t_2)$, the first passage from up to down is through the tilted
right half-plane and the second from down to up through the tilted
left half-plane. More explicitly each of the two half-planes of
directions is an open semicircle. The down cone meets the first near
its clockwise end and the second near its counterclockwise end.
Thus the angular lift decreases by one full turn after closing along
the diagonal. This proves the claim.

## 4. Combining the equations

In the smooth case use the solution of §2 at $z=Z(t)$ and replace
the first two terms in (4) by $\Psi(Z(t)+A'-A)$. By (3) the
boundary degree is unchanged. Any zero gives the desired rectangle.

In the corner case use four variables, the two arm clocks and
$(t,u)$ in the triangle. Take as first two outputs the normalized
equations $|(A'-A)/s|^2-1$ and $(A-Z(t))\cdot(A'-A)/s$.
For the last two use
$$
                  \Psi(Z(t)+A'-A)-\Psi(Z(u)).
$$
Homotope the last two to (4). On the zero set of the first two
this changes them by $o(s)$ by (3), enough for the boundary test.
On the boundary of the arm domain the first two never vanish
together. Now homotope the first two as in §2 and then move $z$ to
$b$ in the limiting equations. These deformations preserve boundary
avoidance and leave a product of two maps of nonzero degree. This
gives the simultaneous zero. In either case distinctness follows
from positive length and disjoint neighborhoods. The second pair
is ordered backwards as required.

Finally on any sufficiently small **closed positive** interval of
$s$ these zeros are compact in the open working domains, including
the scaled radius domains which vary openly with $s$. The uniform
boundary exclusions above apply on that interval. The usual
continuation argument gives a component meeting both ends. Otherwise
split the zero set into disjoint compact pieces containing the two
end fibers by equality of components and quasicomponents. Isolate
the first piece in a relatively open neighborhood with closure in
the working domain, missing the second piece. Its slice degree is
locally constant by compactness, excision into a fixed spatial open
set near each slice and homotopy invariance. This contradicts the
nonzero first degree and zero last degree. The four clocks are
continuous functions on the resulting component in both constructions.
By making the initial neighborhoods arbitrarily small we obtain the
claimed limit of the largest companion.
