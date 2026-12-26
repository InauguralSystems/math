# Checking hull projections and corner angles

Status: Proof draft

[Proof A137](notes/slabglue.md) · [L160](../../../lemmas/topology/L160-slabglue.md)

```
python3 slabglue.py examples/slabglue.json --details
python3 -m unittest -v test_slabglue
python3 review.py --slabglues slabglues.pdf
```

Supply a simple counterclockwise polygon of rational coordinates under `polygon`. The checker takes **all** supported input vertices as marks, retaining collinear subdivisions. The [example](examples/slabglue.json) has two gaps and five marks. A pass certifies the positive cyclic square and the localization of [L159](notes/archull.md).

## Reading the result

A `slab_failure` gives a vertex whose projection fraction lies outside $[0,1]$. An `unresolved` join gives a possible obstruction to the corner argument. Neither is evidence against an inscribed square. Try [the full hull check](ARCHULL.md) on the same polygon with the returned marks.

A small turn passes by A137 §1. Two straight edges pass by the triangle argument. Otherwise the checker applies (3) to each leg, reflecting and reversing one leg. The result reports which inequality sufficed to finish that leg. A `suffix bound` example satisfies the first two strict tests. An `unresolved` example satisfies all three. Edge indices count from zero within the corresponding incoming or outgoing piece in the original traversal.

## Exact arithmetic

Use the full vectors $U=O-A$ and $V=D-O$ in place of the unit vectors. Multiply each inequality by the corresponding positive length. For example, the first two tests become
$$
        V\cdot(X-D)>0,\qquad \det(U,C-O)>0.
$$
The third uses $x_Z=U\cdot(O-Z)$. On one edge the maximum over the remaining arc equals the larger of $x_X$ and the maximum over remaining vertices. Test both alternatives for the upper bound on $x_B$. Each produces three affine strict inequalities in the same edge parameter. Their common solution exists exactly when the clipped interval has positive length, by relative openness. All quantities and witnesses are rational.
