# A square of controlled size under rough changes to a polygon

Status: Proof draft

A simple polygon has a positive, computable tolerance for replacing
its edges by arbitrary arcs in their respective tubes. The arcs can
double back, even on the scale of an entire edge. We ask that their
concatenation be Jordan and that each mark stay near the corresponding
vertex. We give a lower bound on the side of a square that survives.
This also applies when a winding walk outside the whole convex hull
is impossible, as in the [open octagon](../HULLWALK.md).

## 1. A rectangular obstruction on two consecutive arcs

Give a positive Jordan traversal period $n\ge3$ and mark the integers.
All indices are cyclic. Call a square **confined** if its four clocks
belong to some single open interval $(j-1,j+1)$. Use the loop from
[L159](archull.md) with consecutive moves
$$
     (j-1,j)\ \longrightarrow\ (j-1,j+1)\
        \longrightarrow\ (j,j+1).                                \tag{1}
$$
Keep the four good tests of [L175](fourgood.md). At each vertex the
directions to the other three, lifted through the punctured closed
Jordan domain, must have range less than $\pi$.

**Claim.** At least one of the following occurs.

* There is an unconfined all-good square in positive cyclic order.
* Somewhere on (1) the corresponding points $V,R$ extend to an
  all-good inscribed rectangle
  $$
       S=V-i(1+t)(R-V),\qquad Q=R-i(1+t)(R-V),\qquad t\ge0.       \tag{2}
  $$
  The order on the curve is $V,S,Q,R$. In particular the entire
  quartet belongs to the closed two-arc piece $[j-1,j+1]$ of that
  move, and the shorter side is $|R-V|$.

To prove this, suppose both alternatives fail. They still fail on
sufficiently close smooth regular positive embeddings. Indeed the base
is uniformly separated on the compact loop, so any hits of (2) have
bounded $t$ and a subsequence would give a hit in the limit. Good
tests persist at separated configurations by their boundary lifts.
An unconfined square could only limit to such a square or to four
coincident clocks. The latter lie in some open two-arc interval and
hence cannot be a limit of unconfined quadruples. Smooth approximation
here is the uniform one in [L77 §2](suffix.md).

Fix one such smooth approximation. Use the region $U$ below (1)
from L159 §2, between the staircase and the diagonal of the ordered
clock cylinder. Above a first clock $a\in(j-1,j)$ the upper boundary
is the second clock $j+1$, with the vertical steps at integer first
clocks. Truncate from below at a sufficiently small positive gap.
No selected rectangle lies below or on this cut. Indeed the four good
tests give the order in the claim by [L174 §6](sidefan.md). A short
enough forward arc on this fixed smooth curve has a strictly increasing
linear projection. This contradicts $V+Q=S+R$ in that order.

On this truncated region times $0\le t\le T$ use the two signed
distances of $S,Q$ in (2), positive inside. Take $T$ large enough
to exclude hits there by base separation and diameter. The all-good
part of the zero set is compact and relatively open by L175. Its
mod-two boundary count is zero, by excision and degree continuation
in $t$. Only $t=0$ can contribute.

Yet this face has odd count. Each all-good square orbit on the
approximation has exactly one labeling in $U$. Indeed, for clocks
$j-1<a_1<a_2<a_3<a_4<j+1$, the labeling with base $(a_1,a_4)$ is
below the staircase. Every other start has last clock at least
$a_1+n>j+2$, above it. This remains valid across integer clocks.
There are no selected hits on the staircase. Thus the labeling picks
one chart of the cyclic quotient near each selected orbit. As in
L175 §3 one eliminates the independent clocks of $S,Q$ in smooth
tubular coordinates to identify the two-distance degree modulo two
with this orbit count, including nonisolated zeros. The full smooth
all-good orbit count is odd by L175 §4. This contradiction proves the
claim.

## 2. How thick must two rays be to carry a rectangle?

Take two rays with common origin and unit directions $u,v$ making an
angle $0<\theta\le\pi$. Write
$$
 s=\sin(\theta/2),\qquad m=\min(s,1/\sqrt2).
$$
If all four vertices of a rectangle of shorter side $y$ are within
Euclidean distance $\delta$ of the union of the two rays, then
$$
                         2\delta\ge m y .                        \tag{3}
$$
Assign each vertex to an available ray. Translate the origin to zero.

**At least three on one ray.** The triangle of those vertices needs
strip width at least its smallest altitude, $xy/\sqrt{x^2+y^2}\ge
y/\sqrt2$ for longer side $x$. Indeed a minimum width of a triangle
is attained normal to an edge, since between changes of supporting
vertices the positive width is a concave sinusoid. The ray tube fits
in width $2\delta$.

**Two opposite sides.** Suppose $2\delta<my$ and use a common unit
direction $e$ along the sides of length $l\ge y$. Project their
respective differences onto the normals to $u,v$. Each supporting
line makes an unoriented angle at most $\arcsin(2\delta/l)<\pi/4$
with $e$. Both ray directions have the same sign of projection
onto $e$. Otherwise one side projects into $[-\delta,\infty)$ and
the other into $(-\infty,\delta]$, although their projected intervals
agree and have length $l>2\delta$. Thus
$\theta\le2\arcsin(2\delta/l)$, contradicting $s>2\delta/l$.

**Two diagonals.** Put $n_0=(u-v)/|u-v|$, so $n_0\cdot u=s$ and
$n_0\cdot v=-s$. By interchanging the rays if necessary the common
midpoint has nonpositive projection onto $n_0$. Write the diagonal
assigned to $u$ as $\alpha u+E,\beta u+F$ with nonnegative scalars
and $|E|,|F|\le\delta$. Then $(\alpha+\beta)s\le|E+F|$. The diagonal
length satisfies
$$
 \sqrt2\,y\le\sqrt{x^2+y^2}
 \le |E+F|/s+|E-F|
 \le 2\delta\sqrt{1+s^{-2}}
 \le 2\sqrt2\,\delta/s .
$$
The penultimate step uses Cauchy–Schwarz and the parallelogram law.
This proves (3) in all cases.

For each $j$ let $b_j$ be the smaller distance from either end mark
of $[j-1,j+1]$ to the opposite closed arc of that pair. This is the
minimum base length during those two moves of (1). If each such
two-arc piece lies in a tube of radius $\delta_j$ about some pair
of rays with $2\delta_j<m_j b_j$, (3) excludes (2) on every move.
The first alternative of §1 follows. No assignment to individual
rays or monotonicity along them is required.

## 3. Explicit tolerance and size for a simple polygon

Let the polygon have vertices $P_j$ in cyclic order. Let $f$ be the
least distance from a vertex to a **nonincident** closed edge. For
each consecutive triple put
$$
 h_j=\min\{d(P_{j-1},[P_j,P_{j+1}]),\
            d(P_{j+1},[P_{j-1},P_j])\}.
$$
Use the two rays from $P_j$ to the adjacent vertices and the angle
$\theta_j$ between them. Set
$$
 q_j^2=\begin{cases}
   \sin^2(\theta_j)/4 & \theta_j<\pi/2,\\
   1/2 & \theta_j\ge\pi/2,
 \end{cases}
 \qquad
 r^2=\min\left\{\frac{f^2}{16},\ \min_j\frac{h_j^2 q_j^2}{12}\right\}.
                                                               \tag{4}
$$
All these squared quantities are positive and rational for a rational
simple polygon. Straight continuations are allowed.

**Theorem.** Take any Jordan curve with cyclic marks $M_j$ satisfying
$|M_j-P_j|\le r$. Require that the entire arc from $M_j$ to $M_{j+1}$
in the marked traversal lie within Euclidean distance $r$ of the
segment $[P_j,P_{j+1}]$. Then the curve has an unconfined all-good
square in positive cyclic order. Its squared side length is at least
$$
             \begin{cases}
              f^2/8 & n\ge4,\\
              f^2/72 & n=3 .
             \end{cases}                                       \tag{5}
$$
Either orientation of the marked traversal is allowed. Reverse the
indices and clock together if needed.

Indeed $q_j\le m_j$ in §2, $2+2m_j\le2+\sqrt2<\sqrt{12}$, and
$b_j\ge h_j-2r$. Thus
$$
          (2+2m_j)r < m_j h_j,\qquad 2r<m_j b_j .
$$
Each two-arc piece lies in the required tube of the two rays, giving
the unconfined square.

Assign its four clocks to half-open cells $[j,j+1)$. If all lie
in two consecutive cells they must include the leftmost mark of
the pair, by nonconfinement. There must also be a point in the
second cell. Those two vertices have separation at least
$f-2r\ge f/2$. If two occupied cells correspond to nonadjacent
edges, the same bound follows from the distance between the edges.
Indeed the minimum distance of two disjoint planar segments occurs
with at least one endpoint, also for parallel segments. These cases
exhaust $n\ge4$, since a cycle of that length has no triangle of
pairwise adjacent cells.

For $n=3$ it remains to handle all three cells occupied. If the square
has circumradius $R$, its center is within $R+r$ of all three side
lines of the triangle. At least one such distance is at least the
inradius, by adding the three signed triangle areas from that center.
The inradius is at least a third of the smallest altitude, which is
$f$ since the altitude to a longest side lands on that side. Thus
$R\ge f/3-r\ge f/12$. The squared side is $2R^2$, proving (5).

## 4. Computing the bounds

From the lab directory use

~~~sh
python3 -B raytubes.py examples/openhull.json
python3 -B -m unittest -v test_raytubes
~~~

On the open octagon the output gives $r^2=1/120$ and squared side
at least $1/8$. This is the same polygon that blocks every global
hull walk at zero error.

The [calculator](../raytubes.py) takes a simple polygon, computes the
squared Euclidean tolerance (4) and size guarantee (5), and reports the
local data. It uses the reference vertices alone. In particular any
separate coordinate error field used by [the hull walk](../HULLWALK.md)
is ignored. The input can be traversed in either direction.

The result allows arbitrary oscillation within a tube, subject to
simplicity and the marked arc conditions. A general Jordan curve has
polygonal approximations, but the required radius depends on the
polygon. No estimate here puts the approximation error below that
radius on some approximation of every curve.
