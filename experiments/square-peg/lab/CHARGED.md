# A79 · Which angular sheets can carry degree?

Status: Proof draft

[Argument](notes/charged.md) · [L102](../../../lemmas/topology/L102-charged.md) · [Example](examples/charged.json)

A winding larger than one in absolute value can occur on the boundary of a polygon with a deep indentation. This tool checks which such windings can contribute to the observer degrees. It also computes the exact open arcs covered by both endpoint times of each component.

Run from the lab directory with Python 3.10 or newer.

```sh
python3 -B charged.py examples/charged.json
python3 -B charged.py - < examples/charged.json
echo '{"polygon":[[0,0],[3,0],[0,3]]}' | python3 -B charged.py -
python3 -B -m unittest -v test_charged
```

## Input

Supply a simple `polygon` or `xy`, optionally repeating the first vertex once at the end. Coordinates and multipliers accept integers, decimals and quoted fractions. The input `orientation` is reported. The computations use counterclockwise order starting at the original vertex zero. Times have one unit per edge and `period` is the number of edges.

* `multiplier` is an optional pair of real and imaginary parts of a non-real complex number $\lambda$. If omitted, the tests use $(1-i)/2,-i,i$ in order, the diagonal and two sides of [A71](BALANCE.md).
* `observer` is an optional interior starting point. Each test uses a regular interior point nearby if necessary, with `adjusted` indicating a change. The default starts at an interior cell centroid.

## Results

Take ordered boundary pairs $U,Q$ with $P=U+\lambda(Q-U)$ interior. Each row in `components` describes one connected component of these pairs. Rational values may be printed as strings.

* `sample` gives one pair of times in edge units. The integer `k` gives the winding of the forward arc $UQ$ with straight return about $P$. The integers `a,c` are the angular defects based at $U,Q$ in A79 §2.
* `hits` counts observer preimages and `degree` sums their signs. The `roots` list includes the individual signs and times. The `cycle` lists the charged components in cyclic order. A charged component has nonzero degree. The indices in `off_sheet` have $k$ outside $\{0,1\}$. All such components must have degree zero.
* `U` and `Q` give the projections. Each is either the full circle or the **open** forward arc from `start` to `end`, wrapping through zero if necessary. Equal endpoints with `full` false mean the circle with one point removed. The flag `supported` means some point in this projection lies on a support line. The squared diameter of its physical image is a supremum.
* `gap_range` gives the infimum and supremum of the forward time from $U$ to $Q$. It is an open interval. A charged component approaches at least one of 0 and the period. If either endpoint defect is nonzero, it approaches the end indexed by $k$.
* `missing_support` is a support time missing both projections and at least one of their closures, or null if there is none. Whenever present on a charged component, the opposite end of the gap interval must stay a positive distance away. The checker also verifies the diameter inequality of A79 §3 by rational squaring.

The example has $k=2$ on component 2, with four positive and four negative roots at $(9/4,-15/8)$. Component 20 has $k=-1$. The right triangle in the command above has four charged components in each list. In its diagonal test, component 1 has a missing support at time $3/2$ and gap range $(2,3)$. Component 0 approaches both ends. The tests check necessary conditions on observer components and do not search for squares. Input and file errors exit with code 2.

## Computation

Use the open product cells of [A67](OBSERVER.md) for the two clocks and the interior coordinate. Feasibility tests zero in the relative interior of the residual hull. Incidences join feasible cells through actual allowed points. Use positive weights to get one sample per component. An interior path from $Q$ to $P$ starts from $Q$ into an adjacent trapezoid, then follows the cell means through interior seams as in A71. Closing this path by a chord and counting winding about $U$ computes $a$. Interchanging endpoints gives $c$. Check $k=\mathbf 1_{\Im\lambda<0}+c-a$ independently. Determine support by incidence with convex hull faces. For the signed observer roots use the determinant on each open edge pair after avoiding all vertex-edge image segments and seams, as in A67.

For projections use the clipping routine of [A72](PRISM.md). In every feasible open edge pair clip the closed parameter square by the affine inverse image of the closed interior cell. A segment from any point of that closed solution set toward a relative-interior witness lies in the open product except possibly at its start. Thus the clipping gives precisely the closure needed for extrema, also on a seam. The directed gap has a single affine lift on each piece since a strict pair cannot be on the time diagonal. Open edge pairs suffice for its extrema by density.

Each time projection of a feasible piece is the open interval between its extrema or the included singleton for a constant coordinate. Add all feasible clock vertices separately. At a fixed nonvertex time the other time can be chosen off vertices by openness. The resulting finite union therefore covers the projection exactly. A scan of the endpoints and intervening intervals recovers the connected open arc. Testing those cuts together with vertex times and interval midpoints decides the missing-support condition. The squared diameter uses vertices of the projected closed polygonal path, including its two cut endpoints.
