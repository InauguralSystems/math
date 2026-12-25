# Testing comparison paths on a boundary arc

Status: Proof draft

Run from this directory.

```sh
python3 localize.py examples/localize.json
python3 -m unittest test_localize
```

Supply a simple counterclockwise polygon with rational coordinates. An optional `arc` is a pair of distinct zero-based vertex indices in forward traversal order, allowing wraparound. To place a cut inside an edge, insert a vertex there first.

The [arc criterion](notes/localize.md) uses the same maps and component degrees as [A71](BALANCE.md). In the formula $L=B+\lambda(T-B)$ the first point is $B$ and the second is $T$. The two side maps use $\lambda=-\sigma i$ and the diagonal map uses $(1-i)/2$. The reversed projection in each case corresponds to the multiplier $1-\lambda$. Only the original degree is displayed, since reversing the coordinates flips its sign and leaves the obstruction unchanged.

* In `charges`, a component lists every cell met by each projection. For $n$ vertices the codes $0$ through $n-1$ are the vertices. The code $n+j$ represents the open edge from $j$ to the following vertex. Meeting an open edge can mean meeting just part of it.
* The `nonsupport` list covers all maximal arcs between consecutive contacts with the hull boundary that have unsupported interiors. The `requested` entry tests the optional arc.
* Under `blocks` a component appears exactly when every cell met by that projection belongs to the open arc. End vertices are excluded. For each map and projection an empty obstruction list permits a path with either interior or exterior second observer. The test leaves the side unspecified.
* The `quarter_turn_blocked` signs refer to the first projections of side components. If all such lists over nonsupport arcs are empty, A78 forces an odd origin count under the square-free hypothesis. This alone gives no contradiction.

On the example the positive sign is blocked over the full indentation, while its first edge alone has no obstruction for either sign.
