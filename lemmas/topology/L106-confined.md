# L106 · One charged component over two buried arcs

Status: Proof draft

Depends on: L91, L94, L101, L102, L104

## Statement

Assume the square-free hypothesis of L104. Consider a class with two specified bad vertices and a nonzero count. Write $B,X$ for the bad vertices and $B+\lambda(X-B)$ for the third vertex. Among ordered boundary pairs $(B,T)$ for which $B+\lambda(T-B)$ is an interior point, there is a connected component on which the map $(B,T)\mapsto B+\lambda(T-B)$ has nonzero degree. Both coordinate projections of this same component lie in the respective open nonsupport arcs of the bad vertices. Those arcs are equal or adjacent. At least one has diameter strictly greater than $(\sqrt2-1)$ times the curve diameter.

## Argument

In the tree of L101 allow crossings wherever the second point avoids its prescribed closed arc. A separating edge then gives both projection restrictions. If instead a path exists, compare arguments along the second arc, choosing the branches to agree at collapse. This isolates a nonzero end count. For the diameter test, the one good vertex of a spanning family approaches every support point. Equality in the triangle inequality at a diameter would put the fourth corners at opposite diameter ends while one must be strictly interior.

## Scope

The result restricts the two-bad contributions. A diagonal count with only the right vertex bad and the zero-defect side count remain possible.

[Full argument, A83](../../experiments/square-peg/lab/notes/confined.md) · [Exact checker](../../experiments/square-peg/lab/CONFINED.md)
