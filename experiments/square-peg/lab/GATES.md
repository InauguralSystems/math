# A38 · Separating intervals on both sides

Status: Proof draft

The [A38 argument](notes/gates.md) for [L61](../../../lemmas/analysis/L61-gates.md) counts intervals separating two boundary points. This checker compares the signed counts with winding and computes how much horizontal motion two routes must make inside a common convex hull. Run it from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B gates.py examples/gates.json --summary
python3 -B gates.py examples/gates.json --details
python3 -B -m unittest -v test_gates
~~~

## Input

Use a JSON path or `-` for standard input. Coordinates and times may be integers, decimals or quoted fractions. The report writes rational quantities as strings.

* `polygon` gives a simple polygon in either orientation. An explicit closing point is optional.
* `interval` selects an arc $C$ by two times $s,t$ with $0\le s<n$ and $s<t<s+n$ for $n$ edges. Time $i+u$ means fraction $u$ along edge $i$, indexed from zero. Continue past $n$ to wrap around the first vertex. The rest of the boundary is $Q$.
* `interior` and `exterior` are simple polygonal paths from the selected start to the selected end, including the endpoints. Both must avoid the polygon except at those ends. The checker tests the two loops formed with each path and uses a winding count to identify its side, as in [A30](CROSSCUTS.md).
* Optional `axis` gives a nonzero horizontal direction, default `[1,0]`. Use `"minimum"` to choose a supporting edge of the convex hull $K$ of $C$ whose perpendicular width is least.

For an axis $(u,v)$ the program uses $X=ux+vy$, $Y=uy-vx$. Cell coordinates and detailed heights use these scaled coordinates. The program divides all areas and weighted costs by $u^2+v^2$ to report them in the original units.

## The calculation

On a generic vertical line, sort all contacts by height and label them $C$ or $Q$. A bounded gap with different labels at its ends is a transition. Its sign is positive when the lower contact is on $C$. Interior and exterior gaps alternate starting with an interior gap. The report gives four `counts` of transitions **wholly in** $K$, in the order interior positive, interior negative, exterior positive, exterior negative. Their minimum is $M$.

The signed sums $S_+$ and $S_-$ use **all** transitions on the respective sides. Each contributes its sign above its midpoint. The checker verifies that the net number of rightward crossings through each transition by its corresponding route is its sign times the polygon orientation for the interior route, and the negative of that for the exterior route. For the exterior case the loop consisting of $C$ and the reversed exterior route has constant winding throughout the polygon interior. Moving out through $C$ decreases that winding by the polygon orientation, while moving out through $Q$ leaves it unchanged. This gives the reversed crossing sign.

The interior route closed with the straight return has winding $n$. With $o=1$ for counterclockwise and $o=-1$ for clockwise, the checker tests $|n-oS_+|\le2$, $|n+oS_-|\le3$ and $|S_+|\le M+3$. It integrates $n$ over the plane and compares with the forward chord integral of $y\,dx$ minus the interior route integral. The fields `interior_sum`, `exterior_sum` and `absolute_interior_sum` integrate $S_+,S_-$ and $|S_+|$ over $K$.

Let $h(X)$ be the length of the vertical section of $K$. For each supplied route $P$ the program verifies
$$
\underbrace{\int_{P\cap K}h(X)\,|dX|}_{\text{route cost}}
\ge \underbrace{2\int h(X)M(X)\,dX}_{\text{forced cost}}
\ge \underbrace{2\int_K |S_+|-6|K|}_{\text{signed lower bound}}.
$$
Dividing the forced cost by the vertical span of $K$ gives a length lower bound. The field `distance_lower_bound_squared` reports its square, with zero for zero span. The two paths illustrate the finite inequality. The implication for limiting intrinsic distances uses the argument in A38.

Between consecutive vertex abscissas every crossing height and transition midpoint is affine. The program splits further wherever their order or position relative to the hull, chord or route heights can change. On each resulting cell all counts are fixed and the thicknesses of the bands are affine. Midpoint integration is therefore exact. By default the program lists these cells. Use `--summary` to omit them or `--details` to include the transitions on each cell's middle line.

## Example and controls

The [example](examples/gates.json) is a narrow polygonal strip winding around a square spiral. On the cell containing $X=0$ the four counts are $6,5,4,5$. The winding integral is $168240$ and the forced cost is $1470556/5$. Both routes have a length lower bound above $1400$, even though the vertical span of the hull is only $202$.

The [tests](test_gates.py) include reversal, oblique coordinates, cancellation, a zero-width arc, a concave polygon, malformed routes and an independent ray-crossing check of the transition sides. A square example needs an extra cut where the hull reaches a transition midpoint.

Exit code 0 means all checks passed, 1 means a comparison failed and 2 means invalid input or a file error. This program neither computes shortest paths nor tests for inscribed squares.
