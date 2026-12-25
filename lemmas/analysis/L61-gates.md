# L61 · Separating intervals and intrinsic distances on both sides

Status: Proof draft

Depends on: L51, L53

## Statement

Suppose a Jordan curve fails Liouville regularity. There are shrinking boundary arcs $C_n$ with endpoints $a_n,b_n$ tending to a common point such that, for some $c>0$,
$$
 w(C_n)\min\{D_+(a_n,b_n),D_-(a_n,b_n)\}>c .
$$
Here $w$ is the minimum width of the convex hull. Each $D$ is the lower limit of intrinsic length distances between points approaching the endpoints from the indicated domain, interior or exterior. Paths may take arbitrary detours. Both distances diverge at the same pairs.

Thus if near each boundary point at least one side has bounded diameter in its global intrinsic metric, the curve is Liouville regular and inscribes every rectangle shape. The side can vary. No assumption on the area of the trace is needed.

## Argument

The small-crosscut test of L53 extends to any trace area by enclosing the approximating loops in shrinking boxes. On a line missing the endpoints, color contacts by the two complementary boundary arcs. Only finitely many open gaps change color. The cumulative signed count of interior transitions approximates the winding of an interior crosscut closed by its chord with error at most two. Exterior transitions give the opposite count up to bounded error.

A large signed integral forces many transitions of both signs on both sides. Each one separates the endpoints in its own domain. Integrating the resulting crossing counts gives the lower bound even for the portions of the competing paths inside the convex hull.

## Scope

Separating intervals may be very short. No square has been deduced from the length obstruction alone.

[Full argument, A38](../../experiments/square-peg/lab/notes/gates.md) · [Polygonal tests](../../experiments/square-peg/lab/GATES.md)
