# Prescribed sides from the number of pairs of small arcs

Status: Proof draft

## 1. Result

Consider any Jordan traversal $\gamma$ of period one with diameter
$D$. Fix nested partitions of the clock into closed intervals with
disjoint interiors. At stage $j$ assume the maximum diameter of the
image of a cell is at most $\delta_j$, where $\delta_j\downarrow0$,
each interval has a bounded number of children, and
$\delta_j/\delta_{j+1}$ is bounded. Define $N_j(s)$ as the number
of ordered pairs of cells between which **some** chord has length
$s$. Endpoints may count in both neighboring cells.

There is an at most countable set of lengths $T$, independent of the
partitions, such that for each $s\in(0,D)\setminus T$,
$$
 \boxed{\displaystyle
 \sum_j N_j(s)\delta_j^2<\infty
 \quad\Longrightarrow\quad
 \text{an inscribed rectangle with one side }s.}                  \tag{1}
$$
No rectifiability assumption is made. In the rectifiable case
[L292](chordaction.md) includes every length, even those in $T$.

**Consequence.** Suppose there are $O(2^{pj})$ intervals of image
diameter at most $2^{-j}$ covering the clock at every stage, for
$1\le p<3/2$. Then the lengths in $(0,D)$ which fail to occur as
sides have Hausdorff dimension at most $2p-2$. In particular almost
every length occurs. This applies to a traversal of finite
$p$-variation, including a $1/p$-Hölder traversal, in that range.
We count small **arcs**. A cover of the trace by
arbitrary sets does not give this hypothesis.

The idea is to compare signed areas of the records of chords on
successive polygonal meshes in the **clock cylinder**. The cells
away from the level cancel. On the remaining cells the error is
quadratic in the spatial mesh size.

## 2. The exceptional topology

Use the clock cylinder $X$ of ordered pairs $(a,b)$ with $a\ne b$,
compactified to a sphere with two poles. Write
$\rho=|\gamma(b)-\gamma(a)|$ and $X_s=\{\rho=s\}$, a compact
subset away from the poles. Let $T$ consist of levels $s>0$ on which
some continuum has at least three complementary domains on this
sphere.

This set is countable. For each such level select a continuum and
three points from a fixed countable dense set in three distinct
complementary domains. Two disjoint continua cannot separate the
same triple pairwise. Indeed the second lies in just one domain of
the first, while the union of the first continuum and all its other
domains is connected and contains at least two of the three points.

Fix $0<s<D$ outside $T$. As in L292 §4 take a minimal compact subset
$K\subset X_s$ separating a diameter chord from both poles. Write
$U$ for the domain containing this chord, and $A,B$ for the polar
domains, possibly the same. Again
$$
                     K=\partial U=\partial A\cup\partial B .
$$
The boundary of every domain other than $U$ is connected. Indeed
the complement of that domain is connected because it is the union
of $\overline U$ with the other remaining domains, whose boundaries
lie in $K$. Apply unicoherence of the sphere as in L292.

If there were another domain $O$, the connected set $\partial O$
would lie in a connected component $C$ of $K$ containing at least
one of $\partial A,\partial B$, say $\partial A$. This follows since
those two connected sets cover $K$. Then $C$ separates points of
$O,A,U$ pairwise since it contains both $\partial O$ and $\partial A$.
This would put $s$ in $T$. Hence the only nonpolar domain is $U$.

## 3. The signed area limit

Use the record $F=(\theta,h)$ of L292, with angle the direction
of the chord and height the midpoint projected onto that direction.
Consider $F$ near $\overline U$ in $X$, where the base length is
bounded below. Write $F_j,\rho_j$ for the same expressions using
linear interpolation $\gamma_j$ between partition marks. The
interpolants need not be simple. Their record and length converge
uniformly there, with error $O(\delta_j)$. All sufficiently late
interpolants have nonzero displacement on a common neighborhood of
$\overline U$. The maximum widths of the clock cells go to zero
by uniform continuity of the inverse traversal.

Let $U_j$ be the oriented two-chain of product cells whose closures
lie in $U$, with the clock orientation. Integrations or degrees
over a chain add over the individual cells. Its boundary edges lie
next to cells meeting $\partial U$ and hence $X_s$. There are at
most $4N_j(s)$ such edges. The orientation signs at corners need
no smoothing. On each boundary edge the variation of each endpoint
is at most $\delta_j$, $|\rho_j-s|=O(\delta_j)$, and the variations
of the angle, height and perpendicular coordinate $z_j$ are
$O(\delta_j)$ by smoothness of the record away from collapse.

Apply the determinant identity of [L292 (1)](chordaction.md) on
the polygonal boundary. The integral of $\lambda_j$ vanishes by
Stokes on $U_j$, since the two endpoints depend on separate
clocks. The exact differential also integrates to zero. Thus
$$
 \left|s\int_{\partial U_j} h_j\,\mathrm d\theta_j\right|
 \le C N_j(s)\delta_j^2.                                        \tag{2}
$$
The constant can depend on the fixed length and domain. Under the
summability hypothesis this tends to zero.

The signed integral alone does not permit passing to the limit.
We give the needed absolute estimate. Write $d_j$ for the degree
function of $F_j$ on $U_j$ off the images of boundary edges,
using $\mathrm dh\wedge\mathrm d\theta$ in the record cylinder.
The signed area formula and Stokes give
$\int d_j=\int_{\partial U_j}h_j\,\mathrm d\theta_j$. Moreover
$$
                     \|d_{j+1}-d_j\|_1\le C' N_j(s)\delta_j^2.    \tag{3}
$$

First change $F_j$ to $F_{j+1}$ on $U_j$. Interpolate the two
polygonal endpoint maps linearly in a new time in $[0,1]$. This
is allowed by their uniform closeness to the original and separation
from collapse. The degree change is the signed image count on the
swept boundary, up to a global sign. Indeed use the prisms of the
homotopy on the old cells. Their oriented boundary maps have zero
total degree at regular values, since they extend over the prisms.
Equivalently count the ends of the inverse one-manifolds cell by
cell after subdividing at the new marks. Shared walls cancel.
Every boundary edge splits into a bounded number of child edges.
On each swept child edge, parametrized by a unit square, both
partial derivatives of the record are $O(\delta_j)$ in local
angular charts. Thus the integral of the absolute count is bounded
by $O(\delta_j^2)$ per swept piece, by the ordinary area formula.

Then add the new cells of $U_{j+1}$ not already in $U_j$. Each
has a parent meeting $\partial U$, so there are $O(N_j(s))$ of
them by bounded subdivision. Their absolute counts have the same
area bound per cell, proving (3).

The degrees converge in $L^1$. Their limit agrees almost everywhere
with $\deg(F,U,\cdot)$. Indeed $F(K)$ has measure zero by covering
it by $N_j(s)$ sets of diameter $O(\delta_j)$. Off $F(K)$, the
preimage in $\overline U$ is a compact subset of $U$, captured in
the interior of $U_j$ for all large $j$. Uniform convergence and
a short homotopy there give the same degree by excision, since the
remaining collar maps away from the given target. By (2) the limit
has integral zero.

If no rectangle of side $s$ exists, $F$ is injective on $X_s$.
The Alexander duality and extension argument of L292 §2 now
applies unchanged. The compact set $F(K)$ has exactly one nonpolar
domain. The degree is nonzero on it and zero on all polar domains.
This contradicts the zero integral and proves (1).

## 4. Size of the exceptional set

First take a $1/q$-Hölder clock with $1\le q<3/2$. Use dyadic
partitions with $2^j$ cells and $\delta_j=C2^{-j/q}$. For each
ordered cell pair its set of lengths is a closed interval of length
at most $2\delta_j$. Thus $N_j$ is a sum of $2^{2j}$ interval
indicators. Cover the real length axis by a grid of mesh $\delta_j$.
Each interval meets at most four grid cells.

The cells containing a point with $N_j(s)\delta_j^2\ge j^{-2}$
therefore number at most $4j^2 2^{2j}\delta_j^2$, by adding the
incidences. If the sum in (1) diverges, such a cell covers $s$ at
infinitely many stages. For any $t>2q-2$ the total $t$-content of
these covers over the tail is bounded by
$$
              4\sum_{j\ge J} j^2 2^{2j}\delta_j^{2+t}\to0 .
$$
Adding the countable set $T$ proves the dimension bound $2q-2$.

Finally suppose only the arc covering hypothesis of §1 holds.
Cut at all endpoints of the stage-$j$ cover to get $O(2^{pj})$
partition cells of image diameter at most $2^{-j}$. For any
$p<q<3/2$ distribute mass $2^{-qj}$ uniformly on each cell at
that stage, and add these measures over the stages. Add Lebesgue
measure and normalize. The measure is finite, nonatomic and positive
on intervals. Use its cumulative mass as clock. A subinterval of
image diameter greater than $2\cdot2^{-j}$ contains an entire
stage-$j$ cell and therefore has clock length at least a constant
times $2^{-qj}$. Choosing the first such stage gives the required
$1/q$-Hölder bound. Let $q\downarrow p$ in the dimension conclusion.
For finite $p$-variation, cut each successive arc at first distance
$2^{-j-1}$ from its start or the end of the traversal. The
variation bound gives $O(2^{pj})$ such arcs of diameter at most
$2^{-j}$.

## 5. What the estimate does not give

Finer grids alone do not force (1) at a single prescribed length.
They also do not give a lower bound for the second side along a
sequence of varying lengths. For arbitrary Jordan traversals neither
the arc covering rate nor the summability assumption is automatic.
