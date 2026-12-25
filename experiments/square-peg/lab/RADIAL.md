# Testing radial arcs

Status: Proof draft

Run these examples with Python 3.10 or newer from the lab directory.

~~~sh
python3 radial.py examples/burst.json
python3 -B -m unittest -v test_radial
~~~

The input gives `knots` as pairs of **squared radius** and **turns**. The lift is real valued. Moving from 2 to 3 turns winds once, even though the endpoint directions agree. Values are interpolated linearly in squared radius. The actual path is
$$
 z(u)=\sqrt{u}\,e^{2\pi i f(u)} .
$$
The path between knots generally curves and may wind many times. The checker uses exact fractions for the lift and the squared radii. Supply integers, JSON decimals or quoted rational numbers in strictly increasing order of squared radius. Use a file path or a dash for standard input.

## Isolated burst

Provide `"burst": [a,b]` with $0<a<b\le 1.01a$. The [burst example](examples/burst.json) rises and falls by 418 turns in the middle interval and spans 100 turns farther out. The [A9 test](notes/recurrence.md) is
$$
 \operatorname{osc}_{[a,b]} f\ge4\operatorname{osc}_{[b,2b]} f+18.
$$
The example meets equality. Changing 418 to 417 makes the result inconclusive. This test requires the arc all the way to the origin. Either start the knot list at squared radius zero, or set `"extends_to_zero": true` to assert that the omitted part continues radially with a continuous angle on the positive radii. In the latter case the conclusion holds for every such continuation. It may use a vertex on the omitted part. The value of the lift at zero itself has no effect on the point at zero.

## Interpretation

The output is JSON. Status 0 means the data satisfy a sufficient condition in the linked proof draft. It gives an existence argument without coordinates for a particular square. Status 1 is inconclusive. Status 2 includes invalid parameters or insufficient domain. The finite checker does not certify that a general input curve is radial, establish convergence of any infinite tail, or verify the proof drafts.
