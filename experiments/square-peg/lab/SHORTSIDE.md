# A106 · Angular separation at two tips

Status: Proof draft

[Mathematical note](notes/shortside.md) · [L129](../../../lemmas/geometry/L129-shortside.md)

Use Python 3.10 or later and the standard library from the lab directory.

```sh
python3 shortside.py examples/shortside.json
python3 shortside.py --squares - < examples/shortside.json
python3 shortside.py --closed --squares examples/shortside.json
python3 -m unittest -v test_shortside
```

By default the checker verifies the global sector assumptions and the single-radius condition (1) of A106 at both tips. Under those assumptions the note forces a positive cyclic square with two consecutive vertices on each open arm. The optional `--squares` search independently checks this order. A failed angular test leaves the square question open. The checker does not test the alternative cusp or arm-hull conditions.

With `--closed` use §5 of the note. The sector can include a pair of perpendicular rays. A square vertex may then lie at a tip. All four points must still be distinct.

## Input

* Give a simple polygon under `polygon` or `xy`, with an optional repeated final vertex. Coordinates and other rational values may be integers, finite JSON decimals or strings such as `"1/10"`.
* `tips` gives two distinct zero-based vertex indices for $P,Q$ in the input, excluding a repeated closing point. The checker starts at $P$ and traverses counterclockwise. The array `vertex_order` converts these new indices to the original ones. The first open arm $I$ runs from vertex 0 to the normalized index $q$ of $Q$. The second $J$ returns to vertex 0.
* `radii` gives $R_P,R_Q$ in the same order. Each must be positive and strictly less than $|P-Q|$.
* Optional `cotangents` gives the two nonnegative rational values $\cot\alpha_T$ of the chosen sector apertures. Use zero for a right angle. If omitted, the checker uses the smallest containing sector at each tip.

## Sector and radius checks

At a fixed tip $T$ subtract $T$ from all vertices. In the default test every pair of nonzero vertex vectors must have strictly positive dot product. With `--closed` allow zero as well. This suffices for the whole polygon, by bilinearity on each pair of edges. Relative to any one vertex ray all directions lie within a single open half-circle. Hence the largest angle between vertex rays is the tight sector aperture, and positive combinations stay in that sector. Its cotangent is the minimum of $x\cdot y/|\det(x,y)|$ over nonparallel pairs. The sector result records a pair of vertex indices attaining that bound or witnessing failure. A requested cotangent above the tight value gives a sector too narrow. When the sector fails, `angle_pass` is null for that tip.

On each arm the checker finds **every** intersection with the circle of radius $R=R_T$. For a fixed such vector $x$ it tests the opposite arm clipped to the closed annulus $R/\sqrt5\le |y|\le R$. The angle requirement is
$$
                  x\cdot y\le (1+\cot\alpha_T)\,|\det(x,y)|.
$$
For the default test it suffices to check the endpoints of each clipped segment. Indeed, with $\delta=\operatorname{arccot}(1+\cot\alpha_T)$,
$$
      \cot(\alpha_T/2)=\cot\alpha_T+\csc\alpha_T\ge 1+\cot\alpha_T .
$$
Thus the separation of any two rays is strictly below $2\delta$, using strictness of the inequality when $\alpha_T<\pi/2$ and the prohibition of perpendicular rays otherwise. Two passing ends cannot be on opposite sides of the fixed ray. Their determinant signs therefore agree, making the test affine along the intervening segment. The possible endpoints comprise vertices in the annulus and crossings or tangencies with either circle. Testing both assignments of the outer point covers (1) without assuming radial monotonicity.

With `--closed` a right sector can instead have a clipped segment with endpoints on opposite sides of the fixed ray, both passing at $45^\circ$. In this case the segment meets the ray and the test fails. The checker therefore includes intersections with that ray in the closed annulus. A collinear segment already fails at an endpoint. Interpolation uses the same quadratic field as the fixed outer point.

The implementation uses [halfturn.py](halfturn.py) for exact quadratic roots and [forbidden.py](forbidden.py) for signs involving two square roots. A failure returns `violation` with points `X` on $I$, `Y` on $J$ and the name of the arm supplying the outer point. A clock $[j,h,s,r]$ means fraction $h+s\sqrt r$ of normalized edge $j$. Interpolate from vertex $j$ to $j+1$ with indices taken modulo the period. Equality at the angular threshold passes.

## Independent square search

With `--squares`, [components.py](components.py) solves the square equations in each edge box, pruning with [search.py](search.py). The default search keeps only clocks
$$
                 0<t_A<t_B<q<t_Y<t_Z<n
$$
on an $n$-edge polygon. Each positive square cell has distinct vertices throughout, so the time order cannot change. The tips are polygon vertices and each clock stays in its own edge interval. A strict arm assignment exists in a cell precisely when it holds at the average of the cell's clock vertices, taken in the lifted edge intervals before reducing modulo $n$. This handles families whose extreme configurations touch the tips.

In closed mode allow $t_A=0$, $t_B=q$ or $t_Y=q$, and $t_Z=n$ (stored as zero). Clock assignments sharing a tip are still excluded. A square on a face meeting an arm constraint is included by choosing its incident edge on the permitted arm, so the same average test on all edge boxes decides the closed order. The result `order_exists` uses the requested convention. The field `open_order_exists` always tests strict order. Each exact witness records the clocks, edge fractions, points, squared side, and the largest squared distance from each tip. Its `localized` flag checks those two maxima against $R_P^2,R_Q^2$ separately. If `finite_list_complete` is true, the list is exhaustive. Otherwise the search samples the average and admissible vertices of every positive-dimensional cell. For a family, `localized_exists` is null if none of the samples passes the cutoffs. The angular test is independent of these samples. The square search is intended for small polygons and may visit order $n^4$ segment combinations.

## Demo and exit status

The [example](examples/shortside.json) uses the backtracking polygon and radii $1/10$ of A106. Both tight cotangents are $20/9$. The supplied value $2$ gives threshold cotangent $3$. Both angular tests pass. The independent search finds one square in the requested order on edges $2,3,6,7$, at fractions
$$
             (2962519,928710,2831364,930325)/3759139 .
$$
Its squared side is $1242913134321/56524504085284$. The unrestricted polygon search has two additional squares.

Exit code 0 means the sector and angular tests pass at both tips. Code 1 means that criterion was inconclusive, even if the optional search found a square. Code 2 indicates invalid input or an unreadable file.
