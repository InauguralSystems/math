# A7 · A finite certificate for every continuous curve in a tube

Status: Proof draft

The input consists of a closed polygonal traversal $P$ with one unit of time per edge and a rational $e\ge0$. A certificate gives a positive lower bound on the side of some square for **each** continuous closed curve $\gamma$ with
$$
 \sup_t\|\gamma(t)-P(t)\|_\infty\le e.
$$
This uses the same clock, possibly after an independently justified reparametrization. The curve can cross itself. No derivative, length bound or modulus of continuity of the redraw is needed. Closeness of the two image sets alone does not imply this time bound.

The underlying topological fact is [L5 on isolated parity](https://github.com/InauguralSystems/math/blob/main/lemmas/topology/L05-isolated-parity.md). The finite tests below construct an isolating set, exclude collisions and compute the parity.

## Grid certificate

Use four time circles. Write the four image points as $A,B,C,D$ and set
$$
 F=(A-B+C-D,\ B-D-i(A-C)).
$$
The zeros are all positive counterclockwise squares and the collapsed tuples. Relabeling by one step carries $(u,v)=F$ to $(-u,-iv)$. At any positive square all four times are distinct, so the cyclic group of order four acts freely there.

Subdivide every edge into the same number of subedges, and use the resulting product grid. For each closed time cell in one factor take its axis-parallel image box enlarged by $e$ in each coordinate. Form the four scalar interval sums for $F$. Keep a four-cell if all four intervals contain zero. The retained set is cyclically invariant, since relabeling gives signed permutations of the scalar equations. Every actual zero for any loop in the tube belongs to every incident closed four-cell, which must therefore be retained.

Connect retained cells that share a facet, including across the time seams, and take components after identifying cyclic translates. Let $U$ be the union of the **closed** cells of any one such component including all translates. No zero lies on its boundary. A zero belonging to one cell lies in every incident cell, and all incident cells are connected by single-coordinate changes across facets through that point. They all belong to the component. Their union contains a neighborhood of the zero, proving the assertion even on intersections of several grid planes.

In a cell let $d_{jk}$ be the Euclidean distance between the enlarged boxes for labels $j,k$. A square zero has squared side at least
$$
 b=\max_{j<k}
 \begin{cases}
 d_{jk}^2 & k-j\text{ odd},\\
 d_{jk}^2/2 & k-j\text{ even}.
 \end{cases}
$$
Keep a component for parity only if the minimum of $b$ over its cells is positive. This excludes every collapse in $U$, including time collisions.

## Reference and parity

Pick a polygonal reference $P'$ in the same tube. The code perturbs the original knots inside their error boxes and interpolates linearly. It checks containment explicitly. Straight interpolation between $P'$ and any $\gamma$ in the tube stays there. Throughout this homotopy the zeros in $U$ form a compact subset of its interior in the distinct-time region, by the boundary and size tests.

On each closed cell the four reference equations are affine. Exact row reduction and enumeration of the vertices of the feasible polytope in a closed unit four-cube detect even a singular root confined to a face. Reject a component if **any** feasible cell in it has rank below four or a root on a grid plane. Each remaining feasible cell has one regular interior root. Such a cell cannot have a nonidentity cyclic stabilizer, since that would give two distinct roots in it. Counting feasible cells once per cyclic orbit therefore counts the reference zeros on the quotient exactly.

The parity of this count is the local mod-two zero count of the section of the associated rank-four real bundle on the distinct-time quotient. It is invariant along the homotopy. Indeed a transverse approximation near the compact zero set of a homotopy gives a compact one-manifold with an even total number of boundary points, as in [A6](directional.md). If the target loop had no such zero, its end slice would stay empty under a sufficiently close approximation. An odd reference count rules this out. Every resulting square has squared side at least the minimum computed above. Different certified components force distinct **time orbits**. An arbitrary noninjective curve can represent a geometric square more than once.

## How much can the test detect?

Suppose a continuous loop has a compact isolated group of positive square time orbits of odd local parity. In other words, in the distinct-time quotient there is a relatively compact open set containing the group, with just those zeros in its closure, and the section has odd local mod-two count there. Require the group to consist entirely of positive squares. Suppose polygonal traversals with aligned clocks enclose this loop in tubes with errors tending to zero and with maximum grid time step tending to zero, all on a common parameter circle.

For all sufficiently fine approximations the grid and size parts of the test isolate this group, possibly in pieces. To see this, lift the group to the labeled space and take two nested invariant neighborhoods with the closure of the smaller in the larger, within the isolating region. On the compact collar separating them the residual has a strictly positive minimum norm. By uniform continuity of the target and the shrinking errors, the image boxes on a cell converge uniformly in diameter to zero and contain the corresponding target positions. Hence eventually no retained cell meets the collar. The union of components meeting the group stays within the larger neighborhood, using also the shrinking grid mesh. Choose it small enough that all pairwise position separations stay uniformly positive. The cell bounds then stay uniformly positive as well. The zero count there is the sum of the component counts by excision. At least one is odd.

To compute this count by the affine test one also needs a regular reference avoiding the grid planes. For positive tube errors and sufficiently small **original knot mesh**, generic perturbations of the knots inside their open boxes suffice near the group. The four time coordinates are uniformly separated there. The distinct edge interiors involved in a cell use disjoint pairs of knots, so moving the knots varies the four plane positions independently. The map from the positions to $F$ is surjective. On each open grid stratum near the group, parametric transversality therefore gives regularity, and excludes zeros on lower dimensional strata. There are finitely many strata for each polygon. The condition on these closed cells is open by compactness and affine dependence, so rational choices suffice. A single fixed finite seed set has **no guarantee** of finding a good choice. A zero error tube may force a singular reference.

This explains a limitation of this approach to the general conjecture. It gives no proof that every Jordan curve admits a compact positive group of odd parity isolated from arbitrarily small squares.

## Running both tube checks

From the lab directory use the same [input](../examples/box.json) for both tests.

~~~sh
python3 persistence.py examples/box.json --subdivisions 2 --cells
python3 directional.py examples/box.json --sectors
~~~

Each returns a lower bound of $8/25$ on squared side for the unit box with error $1/10$. Both accept a polygon in the key `polygon` or `xy`, with rational strings, integers or JSON decimal numbers. A dash reads standard input. The last edge closes automatically. Both commands return 0 for certified, 1 for inconclusive, and 2 for input errors. An inconclusive result permits both outcomes.

- **Persistence** requires `error`. Change `--subdivisions` to refine the grid. The default is 1. Worst-case complexity includes the fourth power of the subedge count. `--seed 0` uses the exact polygon, which leaves singular cells for the box. The default seed 1 uses a deterministic rational perturbation. Change it to retry unresolved groups. The `--cells` option includes the grid indices in each group. The time corresponding to index $j$ starts at $j$ divided by the number of subdivisions. Groups with `odd` equal to null failed the reference check.
- **Directional** uses the extra `origin` field, defaulting to the origin of the plane, and defaults to error zero. It checks [A6](directional.md) on a superset of every redraw. The union of the Minkowski sums of the input edges and the coordinate error square is precisely the union of the convex hulls of the eight displaced endpoints per edge. The program requires positive distance from the observer and nonzero winding of the original polygon. Thus straight interpolation keeps the winding nonzero. Every redraw separates the observer from infinity, so its trace meets the hypotheses of the compact-set result once the angular conditions pass. The same conclusion holds for any compact separating subset of this union.

For the angular test let $v=i^q(1+it)$ where $q=0,1,2,3$ and $-1\le t\le1$. The four rays have points $av,b(1+i)v,civ,d(i-1)v$ for positive coefficients. A6 reduces to an upper bound for $b$ by the sum of lower bounds for $a,d$, or an upper bound for $c$ by the sum for $a,2d$. Divide the displaced polygons by the appropriate constant factors so all four use the chart $x(1+it)$. On a slope interval $[l,h]$, the range of $x$ on each clipped polygon is attained at vertices or edge intersections with $y=lx,hx$. The origin has been excluded. All arithmetic here is rational. Subdivide unsuccessful sectors dyadically up to `--depth` (default 10). The `--sectors` output exposes the successful cover for inspection. Equality at an isolated angle may prevent this finite test from succeeding.
