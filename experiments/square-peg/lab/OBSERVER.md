# A67 · Component degrees at an interior observer

Status: Proof draft

[Full proof](notes/observer.md) · [L90](../../../lemmas/topology/L90-observer.md) · [Example](examples/observer.json)

The checker partitions ordered boundary pairs by connectivity while the right vertex of their isosceles triangle stays strictly inside the polygon. It computes the integer degree on **each component** at two regular interior points and compares the results.

Run from the lab directory with Python 3.10 or newer.

```sh
python3 -B observer.py examples/observer.json
python3 -B observer.py - < examples/observer.json
python3 -B -m unittest -v test_observer
echo '{"polygon":[[0,0],[3,0],[0,3]]}' | python3 -B observer.py -
```

## Input and result

Provide a simple `polygon` or `xy` in either orientation. The repeated closing vertex is optional. Coordinates accept integers, decimals and quoted fractions. Arithmetic is exact, with rational output written as strings.

* `sign` is the integer $\sigma=1$ or $-1$, default $1$.
* `observer` is an optional point strictly inside the polygon. The checker starts at an interior trapezoid centroid if omitted. It reports the actual observer, whether the starting point was `adjusted`, and a distinct `control_observer`.

For $U=p(s)$ and $Q=p(t)$ compute
$$
 P(s,t)=\tfrac12(1+\sigma i)U+\tfrac12(1-\sigma i)Q.
$$
A root at $O$ has $P=O$, equivalently $Q-O=-\sigma i(U-O)$. The reported `times` use one time unit per edge, starting at zero. For example $7/4$ lies three quarters along edge 1. Each root has a component number and a local degree sign.

Each row of `components` gives the signed `degree`, ordinary root counts at the two observers, an angular index `k`, and the `winding_gcd` of loops in the first time coordinate. For the supplied traversal, the change of argument about $P$ along the forward arc $U\to Q$ is $-\sigma\pi/2+2\pi k$. The checker computes $k$ by closing that arc by the straight return and counting winding. Reversing a positive traversal subtracts one from $k$ for the corresponding ordered pair. Both time coordinates reverse, preserving the degree. Interchanging $s,t$ instead reverses the sign parameter and the degree.

**A true `certified` result** means every component has degree zero. Under A67 this suffices for a distinguished square, even if no loop of pairs in the computed set has nonzero winding. Otherwise `charged_components` gives the components of degree $+1$ or $-1$. Each of them maps onto the entire interior. The test is then inconclusive about the square. The checker does not return square coordinates. Both outcomes use exit code 0. Malformed input and file errors use exit code 2.

## Exact partition

Use the [polygon validator](components.py) and the [A64 routines](circuit.py). Each time coordinate ranges over vertices and open edges. Split the open polygonal interior into open trapezoids, allowing triangles, and open vertical intervals on their seams. A product of three of these cells contributes a node exactly when $2P-(1+\sigma i)U-(1-\sigma i)Q=0$ has a solution in that relative-open product. This is a convex test for zero in the relative interior of the hull of all vertex residuals.

Each feasible portion is convex. Link incident products when every smaller factor lies in the closure of the corresponding larger factor. A segment from a smaller solution to a larger one stays in the larger product except possibly at its starting point. Conversely these finite cells and their incidences account for every connection through admissible seams and polygon vertices. Excluding the actual boundary of the polygon keeps out all forbidden contacts. A first-time seam shift on each link gives the winding calculation by integer lift potentials, as in A64. Positive weights on the product vertices give one exact solution in each component for its angular check, even when both observers miss it.

## Degree and cycle checks

The observer must miss the vertical seams and the images of all vertex-edge products in either order. When necessary the checker tries displacements $(a,a^2)$ for successively halved positive $a$ in integer-scaled coordinates. These tend to zero inside the polygon and eventually miss every one of the finitely many exceptional segments. The same procedure supplies the second point. A rank-one image of an edge pair is already covered by images of its sides, so all roots at the chosen observers are isolated in open edge pairs.

For each edge pair solve the two affine equations exactly. Verify the quarter-turn relation and the determinant of $2P$ against $-2\sigma\,e_s\cdot e_t$ for the two forward edge vectors. Sum the resulting signs component by component. The two observers must give identical degrees of absolute value at most one, agreeing angular indices, and total degree zero separately at each index.

Finally, sort the roots by $s$. Their component numbers describe crossings of the surfaces in A67. Consecutive equal numbers traverse the same edge in reverse directions. Cancel these pairs, including across the seam. The surviving `cycle` starts at its smallest component number. It must agree for the two observers and contain the charged components exactly once each with alternating signs. A nonempty cycle also excludes nonzero winding in the time coordinates. These consistency checks stop the computation if any identity fails.

## Examples

The supplied concave pentagon has one component. The starting point $(3,2)$ is adjusted to $(7/2,9/4)$. Four roots have signs $-1,+1,+1,-1$ in the reported order. They cancel in the same component, whose time winding is zero. For the right triangle in the last command above there are four distinct components of degrees $+1,-1,+1,-1$. Their total still vanishes, but the component test is inconclusive.

The [tests](test_observer.py) compare the decision with the inside and diagonal circuit tests of A64. They include a square with a continuum of roots at its center, observers with different unsigned counts, vertical seams, collinear subdivisions, reversed orientations and invalid inputs.
