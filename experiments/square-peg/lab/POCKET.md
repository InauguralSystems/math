# Counting squares from one exterior pocket

Status: Proof draft

[Argument A134](notes/pocket.md) · [L157](../../../lemmas/topology/L157-pocket.md)

```
python3 pocket.py examples/pocket.json --details
python3 -m unittest -v test_pocket
python3 review.py --pockets pockets.pdf
```

## Input

Use a simple counterclockwise `polygon` and a `clock` in one lap. Times are zero-based with one unit per edge. Enter a time as an integer or a rational string. An optional later `end` in the same lap requests a direct interval check. Rotate the vertex list first for an interval across zero.

A gap is the open arc from one supporting point to the next along which the polygon is off the hull boundary. Its endpoints are vertex indices. The checker uses all gaps whose closures miss the fixed clock. In the interval check only gaps whose closures miss the **whole** interval enter the comparison.

## Computation

For fixed $V$ the three transformed polygons in the plane of $w$ are
$$
          i(\Gamma-V),\qquad (1+i)(\Gamma-V)/2,\qquad \Gamma-V .
$$
They give $S,Q,R$ on the curve, respectively. Intersect them two at a time in cyclic order. The determinant of their edge vectors gives the sign, with a minus when $R$ is in the tested pair. Check the remaining strict sign independently. All arithmetic is rational.

For each nonzero defect pair the three signed totals in `degrees` must agree. The labels `s,q,r` name the one strictly positive distance in A134 (2). On `r` hits, `line` gives the two endpoints of the visible exterior interval containing $R$. Each is a pair of a coefficient in $V+t(R-V)$ and a polygon clock. Both endpoint defects are recomputed on the boundary and must agree with the exterior defects.

With `end` given the checker independently runs [the square search](SEARCH.md). It cycles each witness through all four choices of $V$, tests the interval, pocket and angle labels, then signs the remaining squares by the determinant in A134 (3). Times in `squares` are in geometric order $V,S,Q,R$. An entry counts a square with $V$ distinguished.

## Example and scope

The [fixture](examples/pocket.json) uses the six-vertex polygon of L154. At the gap from 4 to 1 and label $(0,-1)$ all three degrees increase from zero to one. The direct signs in increasing clock order are $-1,+1,+1$. Splitting the interval at $72/25$ gives changes $-1$ and $+2$.

The checker is for regular rational examples. It can reject collinearities, selected hits at vertices, squares through the fixed point, singular squares and continuous families. It skips collapse at $w=0$. The local degree theorem permits nonregular contacts. A zero change is inconclusive even for a regular polygon.
