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

## Case 2 local cut

For a rational polygon already in the horizontal support frame, `height_cut(poly, x0, toward, epsilon, radius)` implements the maximal-height subcase of A135 §2. Use a simple closed vertex list, an endpoint $(x_0,0)$ and direction $+1$ at the left end or $-1$ at the right. The routine clips to the strip $-\epsilon\le u\le r$ in the coordinate $u=\mathrm{toward}\,(x-x_0)$ and uses a local box of height $r$. Its top must miss the disk and the clipped disk below it must have $u<0$ except at the endpoint. These are sufficient local conditions for the test. Supply the gap and scale so the returned foot falls within the open chord.

Among all maximal heights the routine chooses the greatest $u$. It returns the start, bend and foot in the original frame. The regression tests include a plateau cut off inside an edge, reflected cuts, a sloped edge and separated equal maxima. The local routine is independent of the convex feasibility calculation.
