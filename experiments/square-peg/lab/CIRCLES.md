# Counting visits to circles on a polygon

Status: Proof draft

[The circle criterion](notes/circles.md) uses the maximum number of intersections of a Jordan curve with a circle of prescribed radius centered anywhere on the curve. Run these examples with Python 3.10 or newer from the lab directory.

~~~sh
python3 circles.py examples/circles.json
echo '{"polygon":[[0,0],[1,0],[1,1],[0,1]],"radius_squared":"9/8"}' | python3 circles.py -
python3 -B -m unittest -v test_circles
~~~

Provide a simple polygon under `polygon` or `xy`. Coordinates and squared radii can be integers, JSON decimals or quoted fractions. Set either `radius_squared` to a positive rational or `dyadic` to a positive integer $k$ for radius $D/2^k$, where $D$ is the polygon diameter. Endpoint repetition is optional. Invalid input gives exit status 2.

The [comb](examples/circles.json) has diameter 10. At radius $5/2$ the maximum is **10** at the midpoint of edge 5, whereas checking only the vertices gives 8. The witness records a zero-based edge and its parameter as three numbers $[x,y,d]$ meaning $x+y\sqrt d$. The side `at` refers to the parameter itself. The side `right` means every sufficiently small positive increase works. In the unit square example there are four visits just to the right of $\sqrt{1/2}/2$ on the bottom edge.

## Exact computation

As the center moves along one edge, the squared distance to each vertex minus the specified squared radius is quadratic. For each target edge the projection onto its line is affine in the center parameter. Its squared perpendicular distance minus the specified squared radius is again quadratic. The signs of these polynomials, including the comparisons of each projection with both endpoints, determine the entire count.

Count vertices on the circle once. On the open part of an edge, if the projection is outside or at an endpoint, count one precisely when the endpoint distances straddle the radius strictly. At an interior projection, a tangent contributes one. If the line cuts the circle, count one per endpoint strictly outside the disk. These rules handle multiple simultaneous contacts.

Every sign is constant between successive roots. The tool evaluates each event and the interval immediately to its right, using the first nonzero Taylor coefficient for the latter. It also evaluates both endpoints. This covers all parameter values without sorting algebraic numbers. A sign involving one square root is decided by comparing squares when the terms have opposite signs. The computation takes cubic time in the number of edges apart from arithmetic costs.

[Tests](test_circles.py) include isolated tangencies, an interval of maximizing centers narrower than $10^{-39}$, scaling, subdivision, and a nonsimple polygon. Each run checks one radius on a polygon. No finite number of such checks implies summability for a general Jordan curve.
