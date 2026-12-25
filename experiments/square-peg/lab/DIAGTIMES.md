# Two common times for six observer cycles

Status: Proof draft · [A99](notes/diagtimes.md) · [L122](../../../lemmas/topology/L122-diagtimes.md)

```sh
python3 diagtimes.py examples/diagtimes.json
python3 diagtimes.py - < examples/diagtimes.json
python3 -m unittest test_diagtimes
```

Supply a simple polygon under `polygon` or `xy`. Use integers, decimals or fraction strings for coordinates. The closing vertex may be repeated. Vertex indices in the output are zero-based in the input order, with the initial point numbered zero even when the traversal is reversed for computation.

## Reading the test

For the right isosceles triangle in the example, each of the six cycles has four charged components. Only the pair of vertices 1 and 2 covers all six lists. It also allows the two consecutive blocks. This polygon contains an inscribed square. Passing the test leaves existence undecided.

* `lists` gives each multiplier as its real and imaginary parts. Each cyclic list records the component identifier, signed degree, angular labels $k,a,c$ of [A79](notes/charged.md) and the vertices $v$ with $(v,v)$ in the component closure. Component identifiers are local to a multiplier and its transposed partner.
* `covers` gives all unordered vertex pairs meeting every diagonal limit set. Repeated indices are allowed.
* `ordered` keeps the pairs allowing two consecutive blocks in every cycle. For a pair $u,v$ and a block entry $[j,m]$, start at zero-based position $j$ in that list. Assign the first $m$ entries to $u$ and the rest to $v$, wrapping as needed. The same two times work for all lists. Each list may use different blocks.
* `passes` says whether `ordered` is nonempty. Empty cycles impose no conditions. Failure would exclude every component of strict pairs spanning all gaps as in A99. The program also verifies the defect adjacency and balance laws, reporting an arithmetic error on inconsistency.

## Why vertex tests suffice

Use the relative-open products of two boundary cells and one interior cell from [charged.py](charged.py). On each product the observer equation is affine and the feasible part is convex. A nonempty product approaches the triple $(v,v,v)$ exactly when the three cell closures contain the vertex. For sufficiency, interpolate toward the triple from a feasible point. For necessity, use finiteness of the partition to keep one product on a subsequence. This checks a **joint** limit in one product.

For a limit based strictly inside a polygon edge, both boundary points eventually lie on that edge. Of the two possible orders, exactly one puts the observer on the interior side, by the nonzero imaginary part of the multiplier. On each compact subsegment of the open edge all sufficiently close pairs in that order are feasible and connected by varying the first point and the small separation. Therefore a component approaching one interior point also approaches both endpoints. Any proposed time in an open edge can be replaced by an endpoint for every list simultaneously, preserving the block assignments.

The code computes one list from each transposed pair. Swapping the inputs replaces $\lambda$ by $1-\lambda$ and reverses degree. To recover the partner's cyclic order, sort the roots at the same regular observer by **second** clock before cyclic reduction. The algorithm uses exact rational arithmetic and is intended for small polygons.
