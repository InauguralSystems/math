# A31 §6 · Chain tests with local separation

Status: Proof draft

The [local test](notes/chains.md) for [L54](../../../lemmas/analysis/L54-chains.md) allows overlapping vertical projections. The [global checker](CHAINS.md) includes alternative estimates. Run these commands in the lab with Python 3.10 or later.

~~~sh
python3 -B localchains.py examples/localchains.json
python3 -B -m unittest -v test_localchains
~~~

Pass a JSON file or use a single hyphen for standard input. Give two polygonal paths as vertex arrays named **lower** and **upper**, a pair **band** of abscissas strictly inside the upper projection, and a nonnegative number **e**. Use integers, decimals or quoted fractions. The lower path must reach strictly beyond both ends of the upper projection enlarged by $e$. One may restrict it to the portion between its leftmost and rightmost points, reversing if necessary. All estimates use the entire given path, so this restriction can only help.

## Method

For two segments with independently varying parameters, the horizontal and vertical differences are affine on the parameter square. Restricting the horizontal difference to a closed interval cuts the square by a strip. Every vertex of the intersection is on the boundary of the square because the two cut lines are parallel. This holds also for a segment or point intersection and for a constant horizontal difference. It suffices to fix a vertex of one path and take vertical extrema on the corresponding closed slab of the other. The routine uses both orders.

The checker takes the exact smallest and largest vertical differences $g,G$ for points on the two paths within horizontal distance $e$. It checks the upper bound $e$ on vertical differences along the lower path for horizontal steps in $[g,G]$. Each mismatch is bounded by the largest absolute vertical difference on the lower path at horizontal distance at most $2e$. There are at most $n_\pm-1$ intermediate steps on each side. The margins are the strict differences in (4) and (5) after these charges. A positive margin suffices.

In the [example](examples/localchains.json) the paths have overlapping ranges of heights. The local gaps are between $1.99$ and $3.01$. The middle gap exceeds the end upper bounds plus the charges by $23/50$. The tests check all four vertices of the example square by exact substitution.

Exit code 0 indicates a sufficient inequality, 1 an inconclusive test and 2 invalid input. An inconclusive result leaves the existence of a square undecided. All computations use rational arithmetic.
