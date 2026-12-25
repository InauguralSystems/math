# L40 · Uniform tails of winding at a fixed center

Status: Proof draft

Depends on: L38

## Statement

For a Jordan curve $\Gamma$ of diameter $D$, let $r_j=2^{-j}D$. Write $b_j(p)$ for the oscillation in turns of one angular lift about $p$ over all boundary visits to the annulus of radii $r_j,2r_j$. If
$$
 \lim_{m\to\infty}\sup_{p\in\Gamma}\sum_{j\ge m}r_j^2 b_j(p)=0,
$$
then the curve is Liouville regular and inscribes every rectangle shape, including a square. This places the supremum outside the sum in L38.

## Argument

Normalize a conformal map so its value at zero is one endpoint of a chord. The segment to a nearest boundary point has a preimage joining zero to the disk boundary. If the preimage of a more distant circular arc winds many times, every ray meets points of that arc separated by points on the preimage of the segment. The resulting Dirichlet energy bound limits the angular cost of moving the other endpoint to the boundary.

For each endpoint of a short arc of a smooth conformal approximation we can therefore use a single nearest boundary point to control all the lifted chord angles in L38. Sum the resulting area bounds over scales before taking the supremum over centers. Uniform convergence of the tails makes the primitives equicontinuous.

## Scope

The condition requires uniform convergence. A possible counterexample would require arbitrarily late finite blocks with one center and total weighted oscillation bounded below. The center could vary between blocks.

[Full argument, A17](../../experiments/square-peg/lab/notes/tails.md) · [Tool for one polygonal center](../../experiments/square-peg/lab/TAILS.md)
