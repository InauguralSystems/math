# Many visits can miss almost every test circle in an annulus

Status: Proof draft

## 1. What this example separates

The radius in [L218](tipvisits.md) only has to approach a specified
ratio. In [L217](tipcircle.md) the **missing corner itself** must
lie on each tested circle. The difference survives even in the
presence of two continuous paths of completions.

There is a Jordan curve with a square-free open arc about $p=0$
and two distinct tangent rays there. It is locally a graph off the
tip. With $m,D$ defined in L218, there is a choice $\rho(r)$ for
every small $r>0$ such that
$$
          \rho(r)/r\to1,\qquad m(\rho(r))D(2r)^2\to\infty .
$$
There are simple paths of missing corners on both sides tending
to $p$, supplied by continuous triples on the arc. All the following
phase assertions concern triples **restricted to the local arms**.
For every sufficiently small $s$, outside a union of intervals of
total length $O(s^2)$ in $[s,2s]$, on a test circle of radius $r$
every such triple with missing corner on the circle has
$$
                       d_A(g-f(a))=O(s^2)                     \tag{1}
$$
for either arm endpoint $a$ of a circular gap. Thus no fixed positive
target works locally on all small circles. The closing arc contains
a unit square.

## 2. A wedge with insertions

Put $e=(4/5,3/5)$. Use the positive horizontal ray and the ray
in direction $e$, truncated at radius one. Close them by going
from $(1,0)$ to $(4,0),(4,1),(3,1),e$ in order. The point $(3,0)$
on the first segment completes the indicated square.

On the upper arm centered at $r_j e$, for all sufficiently large
integers $j$, place the compact module of [L72](interleaved.md)
with its real axis in direction $e$, where
$$
          r_j=1/j,\qquad \lambda_j=1/(100j^3),\qquad N_j=j^8.
$$
Here $\lambda_j$ is the length factor and $N_j$ the turn parameter.
Replace the straight interval between the two module ends. We use
the following properties proved in L72. Each module is simple,
lies within $2\lambda_j$ of its center and projects along its axis
between its endpoints, attaining the extreme projections only at
the ends. Together with the rest of its axis outside this interval
it is square-free. The pieces are regular with no opposite tangent
directions at a join, so each join has a monotone projection locally.

The projected intervals are disjoint since consecutive center
spacings are $1/(j(j+1))$. The modules stay away from the lower
arm and the closing arc. This gives an embedded curve, continuous
at the tip by the shrinking supports. The relative errors from the
two rays tend uniformly to zero there. The tip has straight interior
access along the bisector.

Each full revolution of the returning spiral in module $j$ meets
the circle of radius $r_j$ about zero at least twice, since its
two opposite axial positions have norms on different sides of
$r_j$. Thus $m(r_j)\ge2j^8$. Taking the first $r_j\le r$ gives
the visit assertion since $D(2r)\ge2r$. In particular the conclusion
(5) of L218 holds with room to spare. The relative separation of
these radii tends to zero.

## 3. Square exclusion on the arms

For a square with all corners on the upper arm, some module must
be used. Take the least index $j$ used. The width perpendicular
to $e$ is at most $4\lambda_j$. A square has equal widths in
orthogonal directions, so the width along $e$ is at most
$4\lambda_j$ too. A second module is impossible by the spacings,
and one module with its exterior axis is excluded by L72.

No square using both arms can occur sufficiently near zero.
Otherwise normalize a sequence by its greatest radius tending to
zero. A subsequence limits onto the two rays. They contain no
nonconstant square. Indeed to cover four corners with two lines
each must contain two, requiring parallel or perpendicular lines.
The normalized corners thus collapse at one point of norm one,
which would belong to both rays. This is impossible. The lower
arm alone is straight. Shorten the two arms about zero accordingly.

## 4. Explicit missing corners on both sides

Let $(x,y)$ traverse the altered upper arm near zero. Both $x-y$
and $y$ are positive. With $Y=(x,0)$ use the two choices
$$
 \begin{array}{c|c|c}
 X&Z&Q=X+Z-Y\\ \hline
 (x-y,0)&(x,y)&(x-y,y)\\
 (x,y)&(x+y,0)&(x+y,y).
 \end{array}
$$
In both cases $Z-Y=i(Y-X)$. The two missing-corner maps are
invertible linear shears and give simple paths. On the unaltered
upper ray their directions are $(1,3)$ and $(7,3)$ respectively,
strictly outside and inside the wedge. The relative perturbations
tend to zero. The altered arm stays arbitrarily close in angle to
the upper ray, so the first path is exterior and the second is
interior on a sufficiently short tail. For instance the exterior
sector can be joined to the negative horizontal axis, and the
interior sector to the inward side of the straight lower arm,
without meeting the trace.

## 5. Radii reached by triples using a module

Use the two rays as the model of L218 §2 with $\omega=0$.
The angle has tangent $3/4$, so (4) there holds. For missing
corners $Q\to0$ from the two arms all three old vertices tend
to zero. To justify compactness here, restrict the arms to a still
smaller **closed** subarc in the square-free neighborhood. A positive
limiting square containing zero would lie in that neighborhood.
The normalization of L218 §3 therefore applies, with all four radii
comparable. In particular an old vertex in module $j$ requires
$|Q|$ comparable to $1/j$.

In fact there is a fixed finite set $B\subset(0,\infty)$ such that
for every such hit involving module $j$,
$$
                  \min_{b\in B}\big||Q|-b/j\big|=O(j^{-3}).     \tag{2}
$$
To see this, assign the old vertices to their two underlying rays
and project each onto its own ray. Write the three projections as
$u_X v_X,u_Y v_Y,u_Z v_Z$ with $v_i\in\{1,e\}$ in complex
notation. Each position error is $O(j^{-3})$, since any other
module involved has comparable index. Thus
$$
             i v_X u_X-(1+i)v_Y u_Y+v_Z u_Z=O(j^{-3}).
$$
The real linear map on the three abscissae has rank two by the
repeated ray argument of L218 §2. The distance to its kernel
line is $O(j^{-3})$ by a fixed linear inverse on the orthogonal
complement. The coordinate belonging to module $j$ is
$1/j+O(j^{-3})$, so the kernel has a nonzero component there.
Normalize a generator of this line to have that component one.
The vector of abscissae is $1/j$ times this generator up to
$O(j^{-3})$. Apply the linear missing-corner map to get (2), taking
the norms of the resulting model corners for the finitely many ray
and coordinate choices. Zero values can be discarded by comparability.
All constants are uniform since the choices are finite.

For $s\le |Q|\le2s$, there are $O(1/s)$ relevant indices, each
comparable to $1/s$. Formula (2) confines all such radii to
intervals of total length $O(s^2)$. Also remove the radii of the
modules themselves using $[r_j-2\lambda_j,r_j+2\lambda_j]$,
at the same order of total length.

## 6. Phase outside those intervals

Use $f(0)=0$ in the chord formula of [L216](collarphase.md).
Every untouched point of the lower arm has primitive zero.
At an untouched point $te$ of the upper arm the primitive has
distance $O(t^2)$ from zero modulo the enclosed area. Indeed
join $0$ to $t(e+ie)$ and then to $te$ by two segments.
The first segment misses the arm away from zero by angular
separation and the second misses its open part by the projection
bounds in §2. This simple return and the upper subarc form a Jordan
loop in a disk of radius $2t$ for all small $t$. Its area and the
two-segment integral are $O(t^2)$, giving the assertion by chord
cancellation. No summation of absolute areas of the individual
spiral turns is used.

Outside the removed intervals all old vertices are untouched,
with radii comparable to $s$. The endpoints on the circle are
untouched too. All these points are in graph charts with unique
primitive values. Consequently (1) follows by the circle triangle
inequality. The example allows many visits near any requested
radius, but the exceptional intervals occupy a vanishing fraction
of each annulus. No assertion about the global phase selected by
L209 on the closed curve is needed.
