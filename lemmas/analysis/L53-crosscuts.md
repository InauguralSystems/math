# L53 · A countable crosscut test for Liouville regularity

Status: Proof draft

Depends on: L51

## Statement

Let $\Gamma$ be a Jordan curve of trace area zero. An interior crosscut is a simple polygonal path $\beta$ with distinct endpoints on $\Gamma$ and open part inside. Then $\Gamma$ is Liouville regular if and only if $\int_\beta y\,dx$ tends uniformly to zero with the diameter of the crosscut.

For each rational interior point select one nearest boundary point. It suffices to test one crosscut of diameter below $1/k$ whenever available, for every pair of distinct selected endpoints and every positive integer $k$.

## Argument

On a boundary arc $C$ whose ends admit straight access from inside, close by the reverse of a crosscut between those ends. The loop is Jordan. Subtracting its signed area from the crosscut integral gives a canonical increment $J(C)$ equal to the straight chord integral minus the area of the chord closure counted with winding. On a regular curve, approximating the two pieces and closing gives exactly the increment of the limiting primitive by dominated convergence of the simple loop windings.

Small crosscuts exist between close accessible points by uniform continuity of a disk parametrization and its inverse. A point on a straight access segment can be approximated by rational interior points with short connections to their chosen nearest boundary points. Additivity of $J$ extends the countable test to all such accessible endpoints. Failure of regularity in the proof of L51 already gives shrinking arcs between accessible points with increments bounded away from zero.

## Scope

For a square-free curve this would force arbitrarily close pairs with a common positive lower bound on the absolute integral of every small crosscut joining them. The test does not exclude these domains.

[Full argument, A30](../../experiments/square-peg/lab/notes/crosscuts.md) · [Polygonal crosscut test](../../experiments/square-peg/lab/CROSSCUTS.md)
