# Enclosing a winding sum at one boundary center

Status: Proof draft

The [fixed-center criterion](notes/tails.md) uses a tail sum with the same center on every scale. The tool bounds this sum at a given point of a simple polygon. All interval endpoints in the computation are rational.

~~~sh
python3 tails.py examples/tails.json
python3 tails.py examples/box.json
python3 -B -m unittest -v test_tails
~~~

Use `polygon` or `xy`, with one point per vertex, in boundary order. Repeating the first vertex at the end is optional. Use `edge` for a zero-based edge index and `parameter` for the fraction traveled along that edge. Both default to zero. The center must be on the polygon. Use `from_level` for the first positive index $m$, default 1. Accepts a file or standard input with `-`. Use integers, decimals or quoted fractions for coordinates and the edge parameter. Invalid input gives exit status 2.

For diameter $D$, $r_j=D/2^j$, the row for level $j$ gives lower and upper bounds on the oscillation $b_j(p)$ of the unwrapped angle about $p$ for all distances between $r_j$ and $2r_j$. The output `weighted_tail` encloses
$$
 \sum_{j\ge m} r_j^2 b_j(p).
$$

The [spiral polygon](examples/tails.json) has between $15/4$ and $17/4$ turns of oscillation at level 2. The last row applies from level 7 onward and gives exactly $3/4$ turn. On the unit square at a corner the sum starting at level 1 is exactly $1/6$.

## How the bounds work

Traverse the polygon starting and ending at the center. Split every edge at crossings of the coordinate axes through the center. Each resulting piece stays within a closed quadrant. Pieces along an axis have a single angle. Track quarter-turn indices continuously across the cuts, including the transition through the positive horizontal ray. Find the minimum squared radius on each piece by orthogonal projection clamped to the segment. The maximum occurs at an endpoint.

A piece contributes exactly when its squared-radius interval meets the requested closed band. Each contributing angle interval contains at least one actual reading. The largest upper endpoint minus the smallest lower endpoint bounds the oscillation from above. The largest lower endpoint minus the smallest upper endpoint, clamped at zero, bounds it from below. The final row marked `all_later` starts when only the two incident pieces can contribute and they both reach the inner radius. Their angle bounds apply at every smaller scale. The remaining squared radii have ratio $1/4$, so the final weight is $4r_j^2/3$.

The [tests](test_tails.py) check a branch cut, traversal reversal, rescaling, polygon closure, edge centers and exact geometric sums. A single center on a polygon cannot certify the uniform hypothesis for a general boundary.
