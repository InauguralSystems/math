# Why the interval comparison stops at power five halves

Status: Proof draft

## 1. Sharpness for the two inequalities

The bound in [L230](laggedradial.md) is optimal for its numerical
inputs. There is a single continuous angular lift satisfying
**all** the necessary inequalities in [L32](recurrence.md) and
[L33 §1](radial.md) at all admissible scales, with growth exactly
of order $(1+\log(1/u))^{5/2}$. Nevertheless its arm inscribes
squares on every tail. Thus this is a limit on those particular
tests. The actual square-free growth rate could be lower.

Use natural logarithms and put
$$
                 f(u)=\frac1{100}(1+\log(1/u))^{5/2},
                           \qquad 0<u\le1.                     \tag{1}
$$
The angular density in absolute value per unit of log radius
in the squared variable is $(1+\log(1/u))^{3/2}/40$.
On the L32 bands $[s,s(1+d)]$ and $[s(1+d),2s(1+d)]$ the
maximum density on the inner divided by the minimum on the
outer is at most $(1+\log(2.02))^{3/2}<3$. The log lengths are
at most $.01$ and exactly $\log 2$ respectively. Hence $H<K$
throughout the L32 tests.

For the other inequality write $J=[z,z(1+d)]$, $t=\max I/z<1$,
$T=2J-I$. The width hypothesis implies $d^2<t(2-t)\le1$.
Use just the portion
$$
                    T_0=[z(2-t),z(2-t+2d)]\subset T .
$$
It has log length $L'=\log(1+2d/(2-t))$, against
$L=\log(1+d)$ for $J$. In particular
$$
 L'-L=\log\left(1+\frac{td}{(2-t)(1+d)}\right)
      \ge td/6,\qquad L'\le2d .
$$
The lower bound follows from $\log(1+x)\ge x/(1+x)$ and
$(2-t)(1+d)+td\le 4$.

Put $N=1+\log(1/z)$. On $J$ the density is at most
$N^{3/2}/40$. On $T_0$ it is at least
$(N^{3/2}-\tfrac32\sqrt N\log4)/40$ by convexity.
With $x=\sqrt N\,d$ and $t>d^2/2$,
$$
 40(\omega(J)-\omega(T))
   \le 3\log(4)\sqrt N\,d-N^{3/2}td/6
   \le 5x-x^3/12 < 160 .
$$
For instance the cubic on the nonnegative axis has maximum
at $\sqrt{20}$. This proves the L33 inequality with loss four
even without taking the minimum with $\omega(I)$. The
oscillation of (1) on $[u,1.005u]$ is of order
$(1+\log(1/u))^{3/2}$ as well.

## 2. Using the three angular equations together

Here is a direct square test excluding (1). It also permits
angular reversals. Set $F(s)=f(e^{-s})$ and $D(s)=F(s+1)-F(s)$.
There is an absolute $\delta>0$ with the following property.
Suppose for every sufficiently large $|D(s)|$ one has
$$
 \sup_{0\le v\le1}|F(s+v)-F(s)-vD(s)|\le\delta|D(s)|.          \tag{2}
$$
If the radial arm is square-free, $D$ is bounded. Hence
$F(s)=O(1+s)$ by summing unit increments from the fractional
part of $s$. No control of small increments is required.

To prove the test, suppose $D$ is unbounded, reflecting the arm
to use positive large values if necessary. Put $y=e^{-s}$ and
prescribe the other squared radii
$$
                 x=ty,\qquad a=uy,\qquad b=(1+t-u)y .
$$
Work near $(t,u)=(1/2,3/4)$, where all three ratios are strictly
between $e^{-1}$ and one, $x<y$ and $|a-b|<\sqrt{xy}$.
Use the bounded continuous angles $p_X,p_Z,p_W$ of L33 §1,
which depend only on these ratios. We need the vector
$$
  V(t,u,s)=(f(x)-f(y)-p_X,\ f(a)-f(y)-p_Z,\ f(b)-f(y)-p_W)
$$
to have three integral coordinates.

For large $H$ and $D(s)/H=w$ near $3/2$, $V/H$ is within
$2\delta+1/H$ in maximum norm of
$$
       \Psi(t,u,w)=-w(\log t,\log u,\log(1+t-u)).
$$
This map is a local diffeomorphism at $(1/2,3/4,3/2)$.
Indeed up to a nonzero factor the determinant is
$t\log t-u\log u-(1+t-u)\log(1+t-u)$, which there is
$\tfrac12\log(32/27)>0$. This is the additional information
lost in the scalar comparison of oscillations.

Take a small closed cube of half-width $\rho$ about this point,
strictly inside an inverse chart, with $1<w<2$ throughout.
Choose $\delta>0$ so small that any perturbation by $3\delta$
of a point in the image of the cube is still in the chart
and changes its inverse by less than $\rho/4$. This is possible
by compactness. Take $H$ large enough for (2) at the indicated
values and for $1/H<\delta$. By continuity and unboundedness
choose an interval of $s$ on which $D(s)/H$ goes from
$3/2-\rho$ to $3/2+\rho$ staying in between. For example take
the first hit of the upper level after zero and the last hit
of the lower one before it. Both endpoints tend to infinity
with $H$.

For each lattice point $k/H$, $k\in\mathbb Z^3$, in the image
of the concentric cube of half-width $\rho/4$, apply
Poincaré–Miranda to
$$
              \Psi^{-1}(V/H)-\Psi^{-1}(k/H)
$$
on the two shape intervals and the chosen interval of $s$.
The first term differs from $(t,u,D(s)/H)$ by less than
$\rho/4$. Thus each coordinate has strict opposite signs on its
own faces. At a common zero $V=k$, giving a nondegenerate square
by the L33 completion. Neither monotonicity nor differentiability
of $F$ was used.

The smaller image has interior and contains at least $c H^3$
such lattice points for large $H$, with $c>0$ fixed. Distinct
points supply distinct squares, since the smallest and largest
squared radii identify $X,Y$ and determine the other two labels
by the completion convention. In particular (1) has squares
on every tail. Its positive $D(s)$ tends to infinity and the
left side of (2) divided by $D(s)$ tends to zero by Taylor's
formula. This also holds for all powers $(1+s)^p$, $p>1$,
even with an additive continuous error $o((1+s)^{p-1})$.
Such an error may introduce arbitrarily many reversals.

The method does not treat unbounded increments whose unit
interval profiles fail the small relative deviation condition.
The [finite spiral test](spiral.md) gives a different sufficient
condition based on an angular clock.
