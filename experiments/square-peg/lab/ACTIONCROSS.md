# Equal action can still force a change of rectangle

Status: Proof draft

~~~sh
python3 -B actioncross.py examples/actioncross.json
python3 -B -m unittest -v test_actioncross test_anglecross
~~~

The [angle crossing](ANGLECROSS.md) uses two different phases at one
angle and scale. Here the **actions agree** at a common scale, with
two different angles. Even a positive, increasing, concave Lipschitz
selection of actions may have no continuous choice of realizing
angles. The entire example lies above the largest square scale.

Use the clockwise convention of [L229](notes/angledetour.md).
Write $r=J>0$ for the squared half-diagonal, $\Theta=\pi/2$,
$A$ for the polygon area and $f$ for the primitive of
$(x\,dy-y\,dx)/2$. For an acute rectangle define
$$
 B=f(W)+f(Y)-f(X)-f(Z),\qquad
 C=-B+(\Theta-\beta)r\pmod A.
$$
On any smooth labeled family with the edges fixed,
$dB=-r\,d\beta$. Indeed if the half-diagonals are $v$ and
$w=e^{-i\beta}v$, the midpoint terms cancel and
$dB=\det(w,dw)-\det(v,dv)$. Thus $dC=(\Theta-\beta)\,dr$
on a real lift.

## Two families on a rational polygon

The [input](examples/actioncross.json) gives a positive piecewise
affine graph $F$ by its vertices in increasing abscissa. Follow
the lower graph $-F$ to the right, the upper graph $F$ to the
left, and join their ends vertically. This simple counterclockwise
polygon has area $1986/25$. Its vertical extent is $13/2$, so
each inscribed square has side at most $13/2$ and $J\le169/8$.

Each pair in `ramps` specifies two ascending graph segments
related by horizontal translation through a width $w=2a$. Segment
indices start at zero. Let $h=\sqrt{r-a^2}$ lie strictly between
their endpoint heights, with $0<h<a$. Write $x$ and $x+w$ for
the abscissae at height $h$. Take
$$
 X=(x,-h),\quad Z=(x+w,h),\quad W=(x,h),\quad Y=(x+w,-h).
$$
This family is locally unique at fixed $r$ on its four edges.
In a nearby parallelogram, changes of the lower corners are
parallel to one direction and changes of the upper corners to
a different direction. The common midpoint equation therefore
forces the two lower changes to agree and the two upper changes
to agree. The lower and upper sides stay horizontal with length
$w$. Equal diagonals force the left corners to have the same
abscissa. Then $r$ fixes $h$ and the corners.

The integral $K=2\int_x^{x+w} F(s)\,ds$ is independent of
$x$ on the first segment since the endpoint heights agree.
Integrating along the lower and upper arcs gives
$$
 B=K-wh,\qquad
 \delta=\Theta-\beta=2\arctan\frac{a-h}{a+h},\qquad
 C=wh-K+r\delta .
$$
Use this real lift on both families. The example gives

| Family | Segments | $w$ | $K$ | $B$ at $r=25$ |
|---|---|---:|---:|---:|
| Left | 0, 3 | $8$ | $61/2$ | $13/2$ |
| Right | 5, 8 | $48/5$ | $1897/50$ | $49/2$ |

The [tests](test_actioncross.py) independently check both
clock Jacobians, phases and derivatives at $r=25$ with the
[angle checker](anglecross.py).

## A unique crossing

On $[25.020,25.021]$ the program certifies strict interior
contacts, $0.599<C_i<0.602$ and
$\beta_L-\beta_R=\delta_R-\delta_L>0.7175$ radians. For
$D=C_L-C_R$ it gives
$$
 0.000278<D(25.020)<0.000279,\qquad
 -0.000440<D(25.021)<-0.000439.
$$
Each derivative $C_i'=\delta_i$ is positive and decreasing.
Consequently $D$ is strictly decreasing and vanishes once, at
$r_*$. The equality is already on the real lifts. The bound
$|D|<A/2$ excludes other meetings modulo $A$ in this interval.

The tool encloses each square root by integer square root on
a grid of mesh $10^{-10}$. For $0\le t\le1$, partial sums of
the alternating arctangent series with 48 and 49 terms enclose
$\arctan t$. The checker rounds these rational bounds outward
on the same grid. It uses monotonicity in $h$ and endpoint
bounds on $\delta_i$ to enclose the derivative gap throughout.
A `certified` result requires a positive gap bound and the strict
sign and period tests. An `inconclusive` result leaves existence
open.

Now take $c=\min(C_L,C_R)$. It is increasing, concave and
$\Theta$-Lipschitz. It uses the right family below $r_*$ and
the left family above it. On both open sides it satisfies
$c'=\Theta-\beta$ at the chosen rectangle. Any continuous
angle satisfying this derivative condition almost everywhere
would agree with the respective branch on each side, which
the angle gap forbids. In fact the action condition alone
rules out a continuous realization, even allowing every other
rectangle on the polygon.

## Why other rectangles cannot repair this choice

**Algebraic scales.** On a polygon with real algebraic vertices,
at any positive real algebraic $r$, all acute rectangles realizing
a given $C$ modulo $A$ have the same $\beta$.

First suppose their vertices are algebraic. Then $A,B_1,B_2$
are algebraic, as are the two sines and cosines from the
diagonals. Equality of actions implies
$$
 r(\beta_1-\beta_2)= B_2-B_1+kA
$$
for an integer $k$. Both $i(\beta_1-\beta_2)$ and its
exponential are algebraic. By the Hermite–Lindemann theorem
the exponent must be zero.

For general vertices fix each edge assignment. At the fixed
scale its rectangles form a semialgebraic set over the real
algebraic numbers. The equations are common midpoint and two
squared diagonal lengths, with the clockwise and acute conditions
given by determinant and dot product signs. Each connected
component admits piecewise smooth semialgebraic paths and has
dense algebraic points. For density one may isolate the component
locally from the finitely many other relatively closed components
by a rational box and apply real closed field transfer. On each
component the action is constant by $dC=(\Theta-\beta)\,dr$.
Approximate both rectangles within their respective components by
algebraic ones and pass to the limit.

In particular $r_*$ is necessarily transcendental. At every
rational scale on either side, any angle realizing $c$ equals
that side's prescribed angle. Density and the strict jump
exclude continuous selection even of the angle, hence also
of the unordered rectangle vertices.

## A finite consequence for polygons

On any compact interval of positive scales a continuous real
selection of actions modulo $A$ on a fixed polygon is piecewise
smooth with only finitely many changes of formula. To see this,
use semialgebraic cylindrical cell decomposition of the rectangle
conditions above with $r$ first, separately on every edge
assignment. Over each open base interval each cell has connected
fibers. Choose a semialgebraic section of each cell and subdivide
finitely so the sections are smooth. The action is constant on
each fixed-scale fiber of a cell, so these sections list all
possible actions. Only finitely many shifts by $A$ are relevant
because the selection, primitive and angular term are bounded.

For two listed lifts their derivative difference is the
difference of their angles up to sign. Its sign is semialgebraic
by comparing the cosines. Subdivide at finitely many points so
every difference of lifts is constant or strictly monotone on
each open piece. There are only finitely many further isolated
equalities. Between them a continuous choice follows one formula
throughout, identifying identical formulas.

The crossing example demonstrates a limitation of the two action
conditions alone. It does not identify a particular spectral
selection, force every possible selection to switch, or provide
a square-free polygon.
