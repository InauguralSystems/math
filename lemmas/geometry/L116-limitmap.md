# L116 · Graph arms at the closed 45-degree bound

Status: Proof draft

Depends on: L115

## Statement

Suppose there are two distinct marks on a Jordan curve. At each mark require that the curve and its quarter-turn about that mark meet only there. Also require that one incident arm, read away from the mark, initially has all forward secant directions in a closed interval of width at most $45^\circ$. Then the curve inscribes a square.

This includes a graph with Lipschitz constant exactly $\sqrt2-1$ in a suitable frame. The other arm at each mark can fold arbitrarily.

## Argument

At equality the two graph maps of L115 can collapse intervals. Each has connected fibers, and both send the same measure to planar area. Applying this to a small piece of the closed Jordan disk gives the necessary side for all inverse images. A limit of the strict inverse estimates supplies one preimage with the required inequalities. The final comparison works with weak inequalities because this preimage maps to an interior point.

## Scope

The weakened incident chord and exterior ray assumptions of L115 also suffice. The argument imposes no tangent assumption. It still needs suitable marked points.

[Full argument, A93](../../experiments/square-peg/lab/notes/limitmap.md) · [Exact checker](../../experiments/square-peg/lab/LIMITMAP.md)
