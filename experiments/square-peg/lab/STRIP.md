# A half-gap test for ordered alignment

**Proof draft** · [A69](notes/strip.md) · [L92](../../../lemmas/topology/L92-strip.md)

[strip.py](strip.py) tests a necessary condition in A69 §3 by mapping a polygonal domain onto the plane. It finds every strict half-gap chord satisfying an oriented parallelism test, then compares the two winding indices. Its arithmetic is exact, including the real roots of cubic polynomials. The test uses a polygonal chart followed by radial expansion. It requires no numerical estimates of harmonic measure.

~~~sh
python3 -B strip.py examples/strip.json
python3 -B strip.py - < examples/strip.json
python3 -B -m unittest -v test_strip
~~~

## Example

The [seven-edge polygon](examples/strip.json) has strict half-gap chords. For example at time $4/7$ the base runs from $A=(-1,-1)$ to $B=(1,1/2)$. Its two targets
$$
 D=(-5/2,1),\qquad C=(-1/2,5/2)
$$
are interior with both winding indices zero. Across the entire lap, the checker finds eight open subintervals of strict chords after splitting at chart changes. None of their chords or the subdivision points has the required alignment. The square conclusion of A69 therefore applies. An independent [segment search](SEARCH.md) finds exactly one square.

For a control try the pentagon below. It gives three positively aligned chords with equal indices. The checker returns `inconclusive`. The [circuit test](CIRCUIT.md) succeeds on this same polygon.

~~~json
{"polygon":[[0,0],[8,0],[8,6],[5,3],[0,6]]}
~~~

## Input and output

Use a simple counterclockwise polygon under `polygon` or `xy`. Each edge takes the same time. An extra copy of the first point at the end is allowed. Coordinates may be integers, decimal numbers or quoted rational strings. The only optional field is `status`, with value `Proof draft`.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` because no strict half-gap chord passes both tests |
| 1 | `inconclusive` because at least one chord passes |
| 2 | Invalid input or file error |

The program prints exact rationals as strings. Times are in laps in $[0,1)$. Each entry in `alignments` includes the two winding numbers in order $k_D,k_C$, taken about the targets along the forward arc from $A$ to $B$ closed by the segment $BA$. The field `equal_index_pieces` counts entries where these agree. It counts pieces, which may meet at their ends.

* A `point` gives an exact rational `time`.
* A `root` gives a polynomial in time by coefficients in increasing powers. Its unique real root in `open_interval` specifies the time.
* For `all` every time in `open_interval` is aligned.

## The chart

For an odd number of edges, bisect every edge, preserving the clock. With $2m$ resulting vertices, the target body $H$ has first $m$ vertices
$$
 \frac{(x^2-y^2,2xy)}{x^2+y^2},\qquad (x,y)=(m-j,j),\quad 0\le j<m .
$$
The other half consists of their negatives in the same order. The vertices lie on the unit circle and are in strictly convex position. The field `body` lists them. The field `triangles` records a triangulation of the **source** polygon using zero-based indices after any bisection. The checker successively clips strictly convex ears containing no other vertex even on their boundaries. The corresponding diagonals in the convex target do not cross. Affine interpolation on the triangles gives an orientation-preserving homeomorphism $g$ onto $H$ with antipodal boundary times.

The gauge $N$ of $H$ is the maximum of the linear support functions normalized to equal one on their corresponding sides. For $Z$ interior set
$$
 F(Z)=\frac{g(Z)}{1-N(g(Z))}.
$$
For $A=p(t), B=p(t+1/2)$ form $D=A+i(B-A), C=B+i(B-A)$. Retain only chords for which both targets are interior. The required condition is that $F(C)-F(D)$ be a **positive** multiple of $g(B)$. Changing the starting vertex can change the chart and the result. The proof permits any such chart.

## Finding every alignment

Split time at base vertices and where either affine target meets a triangulation side. Include changes of gauge at the lines through the origin and the image vertices. Collinear motions have the same affine formulas on shared edges, and transitions at a vertex are also seen on nonparallel incident edges. Test every resulting knot separately.

On each open strict interval write $c=g(C), d=g(D), b=g(B)$. Clearing the positive denominators gives
$$
 V=(1-N(d))c-(1-N(c))d.
$$
Test $\det(b,V)=0$ and $b\cdot V>0$. Both polynomials have degree at most three. They never vanish together here since $b\ne0$ and $F$ is injective. One-sided Sturm counts in open intervals include multiple roots once and exclude interval endpoints. Bisection separates the determinant roots from one another and from the dot-product roots. If the determinant vanishes identically, the dot product has constant strict sign. The winding indices are constant on each strict interval by continuity and are evaluated at its midpoint.

The [tests](test_strip.py) include the independent square search, exact alignment polynomials, collinear chart edges, multiple roots, a whole interval of roots and a strict chord with unequal indices. The checker searches this one necessary condition. It does not construct the spanning family or test its full lifted angle class.
