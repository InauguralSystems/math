# L108 · Sweeping opposite faces of the hull

Status: Proof draft

Depends on: L83

## Statement

Suppose a Jordan curve has no inscribed square. Some open arc off the boundary of the convex hull has a subarc with the following property. Hold an extreme point $B$ on the opposite supporting line fixed. As $P$ moves along the open subarc, both $B+\epsilon i(P-B)$ and $P+\epsilon i(P-B)$ are interior to the Jordan domain for a fixed sign. At the two ends they take turns reaching the boundary, with the other still interior.

In direct coordinates with $B=0$ and the moving hull face at $y=h$, every open point $(x,y)$ of this subarc satisfies $0<\epsilon x=|x|$ and $y+|x|<\min(h,b)$, where $b$ is the horizontal width of the hull.

## Argument

Follow opposite supporting points of the hull through one turn, moving across flat faces one at a time. Transfer the resulting two clocks to the curve by the circular order of common points. The two signed distances of the completed corners have odd winding by L83. Both cannot be positive on opposite supports, so each positive-quadrant interval belongs to one gap with a fixed opposite point. Only intervals with a switch of axes contribute to winding.

## Scope

The full argument gives a depth inequality, independent choices at parallel faces and a square size bound when a sweep fails the odd-winding test. If interchanging the order at just one pause changes the signed sum, a square has a side joining the two prescribed face arcs. An odd sum of switches remains possible in this argument.

[Full argument, A85](../../experiments/square-peg/lab/notes/faces.md) · [Exact checker](../../experiments/square-peg/lab/FACES.md)
