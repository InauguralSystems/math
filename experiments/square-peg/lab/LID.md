# Strict hull tests including both ends of a chord

Status: Proof draft

[Proof A135](notes/lid.md) · [L158](../../../lemmas/topology/L158-lid.md)

```
python3 lid.py examples/lid.json --details
python3 -m unittest -v test_lid
python3 review.py --lids lids.pdf
```

Use a simple counterclockwise rational `polygon`. For each open gap off the hull boundary the checker tests both the original and reflected orientations. Gap endpoints in the output are zero-based original indices. For reflection it replaces $y$ by $-y$ and reverses traversal, including the two endpoints.

For fixed $V$ solve strict half-plane inequalities on $w=(x,y)$ using
$$
         R=V+w,\qquad S=V-iw,\qquad Q=V+(1-i)w .
$$
The general test puts $R$ strictly in the convex hull of the gap and $S,Q$ strictly in the full hull. Apply it at every extreme point and both endpoints. At the final endpoint additionally require at least one of $S,Q$ to be strictly in the convex hull of the gap. Either option suffices for this necessary test.

With `--details` each feasible case gives the two rational coordinates of $w$. Each obstruction gives a positive combination of rows $ax+by+c>0$. The variable coefficients cancel and the resulting constant is nonpositive. In particular **zero is an obstruction**. The elimination uses the half-plane routines of [A61](SUPPORTARC.md) with strict comparisons. Every certificate and witness is rechecked.

The [example](examples/lid.json) fails in both orientations with a zero constant. The tests include a nearby polygon that passes. An empty list of survivors excludes odd $D$ assuming no square. A survivor only passes these convex restrictions. The checker makes no determination of the actual count and does not look for inscribed squares.
