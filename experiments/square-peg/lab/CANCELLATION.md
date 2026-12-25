# Signed sums on each side of a line

Status: Proof draft

[The A27 argument](notes/cancellation.md) uses jumps between consecutive visits to a vertical line. A right jump starts with a crossing heading right and ends at the following crossing heading left. A left jump is defined with the directions reversed. For each side take the largest absolute sum over consecutive jumps **on that side**, skipping the intervening jumps on the opposite side. Write $D$ for the larger of the two results.

~~~sh
python3 cancellation.py examples/cancellation.json
python3 -B -m unittest test_cancellation
~~~

Use the same `arc` and optional `interval` as in [the A26 checker](SLICES.md). Specify a JSON file or `-` for standard input. Coordinates may be integers, decimals or quoted fractions. Every calculation uses rational arithmetic. The program checks the unshifted ordinate.

## Exact integration

Outside the finitely many vertex levels, visits alternate in direction. Pair consecutive visits starting with either direction. A run of jumps on one side then gives an alternating sum on an even consecutive block of visits, up to sign. Conversely every such block describes a run of jumps on one side.

Between consecutive vertex abscissas all crossing heights are affine functions of the level. The program generates both signs of every even block sum, along with the constant zero. Their pointwise maximum is $D$. This maximum can change slope in the interior of the cell. The code sorts by slope, keeps the largest intercept for each slope and computes the breakpoints of the upper envelope. For each affine piece the trapezoid rule is exact. The work on a cell with $m$ visits takes $O(m^2\log(m+1))$ rational operations after finding the visits.

The output lists the cells, number of visits, number of affine pieces used, and contributions to both integral tests. `integrated_discrepancy` gives the integral of $D$, while `integrated_variation` gives the integral of the absolute changes in A26. A polygonal trace has zero area, so no contact term is needed. The `bound` on the absolute signed integral of $y\,dx$ also includes the endpoint term from (1) in A27. The checker compares this bound with the direct edge integral and verifies $0\le\int D\le\int V$ on each cell.

## Example and controls

The [example](examples/cancellation.json) is the four-step block in A27 §5. Both endpoints are on the same line. Its signed integral is $-49/64$, the bound is $35/16$, and the absolute variation integral is $867/128$. Reversing the path changes only the sign of the integral and the visit order. The [tests](test_cancellation.py) also compare the envelope calculation against exhaustive enumeration of line intersections and independent runs of same-side jumps.

Exit 0 means the comparisons passed, 1 means a check failed and 2 indicates invalid input. The example illustrates one finite block. It cannot verify the estimates on an infinite stack.
