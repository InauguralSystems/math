# A63 · Translating a nonsupport arc

Status: Proof draft

[Proof](notes/transfer.md) · [L86](../../../lemmas/topology/L86-transfer.md) · [Example](examples/transfer.json)

This checker finds exact translations of a rotated and scaled boundary arc into the **open** polygonal interior. It tests every nonsupport component and both choices of fixed comparison point. It also decides when no translation of the specified type exists.

Run from the lab directory with Python 3.10 or newer.

```sh
python3 -B transfer.py examples/transfer.json
python3 -B transfer.py - < examples/transfer.json
python3 -B -m unittest -v test_transfer
```

## Data and interpretation

Supply one simple polygon as `polygon` or `xy`. The first vertex may be repeated at the end. Supply `lambda` as the real and imaginary parts of a nonreal coefficient $\lambda$. Coordinates accept integers, decimals and quoted fractions. The checker uses rational arithmetic and writes rational values as strings. Either polygon orientation works. To reflect the geometric configuration as well as the polygon, conjugate $\lambda$.

The [polygon validator](components.py) checks simplicity. As in [A61](SUPPORTARC.md), the checker marks all vertices on the boundary of the convex hull, including vertices inside flat faces. Between successive marks it skips edges lying on a supporting line. Each remaining run, including both endpoints, is one closed arc $J$. Its zero-based `indices` follow the supplied order and may wrap through zero.

The transfer argument uses three chronological contacts $U,V,X$ with $U\in J$ and $V-U=\lambda(X-U)$. Look for comparison points $L,R$ satisfying $R-U=\lambda(L-U)$. For each choice of the constant point, the other point must be strictly inside the polygon for **all** $U\in J$. The vector $z$ in the table is the reported `translation`.

| Test | Moving path | Fixed point | Gap excluded if fixed point inside | Gap excluded if fixed point outside |
| --- | --- | --- | --- | --- |
| `fixed_R` | $L=z+(1-1/\lambda)U$ | $R=\lambda z$ | $VX$ | $XU$ |
| `fixed_L` | $R=z+(1-\lambda)U$ | $L=z/\lambda$ | $VX$ | $UV$ |

For each test, `fits` says whether the moving path can be strictly inside. The `witnesses` dictionary contains one placement for each possible strict location of the fixed point. If the fixed point lies on the boundary at a strict fit, arbitrarily small translations preserve the fit and move the point to either side. Such placements therefore require no separate output.

The reported `excluded_gaps` are direct consequences of the table under the hypotheses on the contact class in A63. Two exclusions imply the third by the three-end degree identity, recorded as `all_degrees_zero`. An interior pair alone forces the two incident degrees to be opposite. A missing witness rules out that choice of constant point and multiplier. Other continuous comparison pairs may still exist. The checker does not count triangle or square solutions on the input polygon.

## Exhaustive test in the translation plane

Write $m$ for the multiplier of $U$ in the moving path. For each polygon edge $[a,b]$ and each edge $[c,d]$ of $mJ$, the closed set of translations making those edges meet is
$$
 [a,b]-[c,d]=\operatorname{conv}\{a-c,b-c,b-d,a-d\}.
$$
This is a parallelogram or a segment. Excluding its entirety removes all contacts, including tangencies and overlaps. After excluding every such obstacle it suffices to put the first moving point inside, since the path is connected.

Add two more polygons to the arrangement of obstacle edges. Subtract the first vertex of $mJ$ from the polygon to test that moving endpoint. Divide the polygon by the coefficient of $z$ in the fixed point to test its location. Cut the horizontal axis at all segment endpoints and all pairwise intersection abscissas. Overlapping collinear edges need only their endpoints. Between consecutive cuts the order of the edge heights is constant, allowing ties.

At the midpoint of each slab, sweep upwards. Track the two interior parities and the number of active obstacle intervals. Between consecutive heights a fit requires the first parity to be odd and the active count zero. A degenerate obstacle may exclude just one height. Midpoints avoid all event heights. Every strict placement of a specified type has an open neighborhood, so one sample in such a band detects it. The search stops early if both types have been found. Each witness is checked again by direct segment intersections and polygon winding using [A15](endpoint.py). The arrangement is intended for small examples. With $n$ polygon edges and $k$ arc edges there are $O(nk)$ segments before deduplication and potentially quadratically many slabs in that segment count.

## Controls

The example uses $\lambda=(1+i)/2$. On the lower arc $[1,2,3]$ both tests allow both fixed-point locations. For instance, in `fixed_R` the translation $(9/7,0)$ produces the interior point $(9/14,9/14)$. On the upper arc $[6,7,8]$, the quarter-turned endpoints are eight units apart vertically while the polygon is only six units high. The checker rejects `fixed_R` and finds both placements for `fixed_L`. The two direct exclusions there suffice to force the third degree to vanish.

Changing the same example to `"lambda": [0,1]` leaves the upper arc with no fit in either test. The following polygon admits only an interior fixed $R$, giving just the exclusion of $VX$.

```sh
echo '{"polygon":[[0,0],[1,0],[1,4],[4,0],[8,0],[8,5],[0,5]],"lambda":[0,1]}' | python3 -B transfer.py -
```

The [tests](test_transfer.py) also include an exterior-only witness, reflections, reversed traversal, boundary contacts, crossing a concavity with both endpoints inside, and a width increase of $10^{-9}$ that changes a strict fit from impossible to possible. Exit code 0 means the search completed, including no-fit cases. Invalid input or file errors give exit code 2.
