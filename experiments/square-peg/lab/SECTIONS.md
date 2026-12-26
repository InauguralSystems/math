# A29 · Winding on vertical sections

Status: Proof draft

This checker tests the polygonal section identity in [A29](notes/sections.md) for [L52](../../../lemmas/analysis/L52-sections.md). Run it from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B sections.py examples/sections.json
python3 -B -m unittest -v test_sections
echo '{"arc":[[0,0],[3,3],[0,6],[-1,7]],"interval":["1/3","5/3"]}' | python3 -B sections.py -
~~~

Use a JSON file or `-` for standard input. Give a simple open polygonal `arc` as an ordered list of vertices. Coordinates may be integers, decimals or quoted fractions. The optional `interval` selects a subarc, where time $i+t$ means fraction $t$ along edge $i$ starting at zero. Both ends of the selected arc must have the same abscissa $a$. The checker validates the entire arc. The vertical closing chord may cross or overlap the arc. Rational outputs are strings.

## What the integrals measure

Write $n(s,y)$ for the winding after closing the selected arc by its vertical chord, with counterclockwise positive. Put $N(s)=\int n(s,y)\,dy$.

| Field | Quantity |
| --- | --- |
| `jump_integral` | $\int N(s)\,ds$ from signed height jumps |
| `winding_integral` | $\iint n(s,y)\,dy\,ds$ from direct winding counts |
| `path_integral` | $\int y\,dx$ from the edges, equal to the negative of either preceding integral |
| `absolute_section` | $\int \lvert N(s)\rvert\,ds$ |
| `absolute_winding` | $\iint \lvert n(s,y)\rvert\,dy\,ds$ |
| `integrated_discrepancy` | $\int D(s)\,ds$ from [A27](CANCELLATION.md) |
| `integrated_variation` | $\int V(s)\,ds$ from [A26](SLICES.md) |

## Exact integration

The [slice routines](slices.py) split the projection into open cells between successive vertex abscissas. Inside a cell, list the crossings in traversal order and pair the first with the second, the third with the fourth, and so on. For $s>a$ the pairs enclose right excursions. For $s<a$ they enclose left excursions. A pair with heights $u,v$ contributes
$$
\operatorname{sgn}(s-a)\big(\mathbf 1_{u<y<v}-\mathbf 1_{v<y<u}\big)
$$
to the winding at height $y$ off the trace. Its contribution to $N(s)$ is $\operatorname{sgn}(s-a)(v-u)$. The finite sum is affine in the cell. The checker records the two one-sided `density_limits` and splits at any strict sign change before integrating the absolute value. The field `interior_zero` is null for a constant zero density or an endpoint zero.

Independently, sort the crossings by height. Simplicity keeps this order fixed throughout the cell. Each band between consecutive heights has affine thickness and constant winding. At the cell midpoint the checker samples each band using [a ray-crossing count](endpoint.py) and compares it with the sum of the oriented indicators. Multiplying each count or its absolute value by the midpoint thickness and cell width gives the exact integral over the band. The signed band sums must agree with the jump calculation in both value and slope.

The [A27 envelope calculation](cancellation.py) gives the integral of $D$, the largest absolute alternating sum on an even consecutive block of crossings. The full crossing list is such a block. The triangle inequality bounds the absolute winding integral by the sum of absolute paired jumps, hence by the full visit variation. On each cell $I$ the checker verifies
$$
\left|\int_I N\right|\le\int_I |N|\le
\min\left(\int_I D,\int_I\int |n|\,dy\,ds\right)
\le\max\left(\int_I D,\int_I\int |n|\,dy\,ds\right)\le\int_I V.
$$

## Example and controls

In the [example](examples/sections.json) the right excursions on $0<s<2$ give $N(s)=-2+3s/2$. This changes sign at $4/3$. The signed integral on this cell is $-1$, while the integral of its absolute value is $5/3$. Across all cells the winding integral is $-5/2$, the absolute section integral is $31/6$, the absolute winding integral is $21/2$ and the integrated discrepancy is $12$.

The [tests](test_sections.py) also include two right rectangles with opposite orientations. Their section sums cancel on the entire right cell, where the absolute winding integral is still 2. For that example the integrated discrepancy $11/5$ is smaller than the absolute winding integral $31/10$. The two examples illustrate both orderings. Other controls cover reversal, reflection, nested domains with winding 2, and comparisons with independent horizontal area calculations on arcs of increasing height.

Exit code 0 means all comparisons passed, 1 indicates a failed check and 2 indicates invalid input or a file error. This tool checks finite polygonal computations. It does not justify interchanging an infinite sum with an integral, certify a condition on a rough trace or locate an inscribed square.
