# Testing radial arcs

Status: Proof draft

Run these examples with Python 3.10 or newer from the lab directory.

~~~sh
python3 radial.py examples/burst.json
python3 radial.py examples/transport.json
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

## Iterated intervals

Provide `"pair": [[a,b],[c,d]]` with $0<a<b<c<d$. This check uses only the supplied part of the profile. For each pair $I,J$ the output interval is $T=J+J-I$. If $|J|^2<\min I\min T$, then by [A10, section 1](notes/radial.md) a square-free arm must satisfy
$$
 \operatorname{osc}_{T}f\ge \min(\operatorname{osc}_If,\operatorname{osc}_Jf)-4 .
$$
The tool checks the actual oscillations at each step. Within a block it replaces $J$ by $T$. After the block the last input $J$ and its output $T$ become the next pair. Set `block_size` to a positive integer, default 4. The process stops as soon as a test forces a square or the left endpoint of $J$ reaches one quarter of the final squared radius.

The [transport example](examples/transport.json) starts with two oscillations of 20. The first output has oscillation 17, satisfying the required 16. The next has oscillation 0 where at least 13 would be required. Thus the second step gives a certificate. A control in [the tests](test_radial.py) makes that last oscillation exactly 13. The tests also replay the interval endpoints, squared width inequalities and step limits for 32 choices of the initial data in the growth argument, reaching ratios as large as $2^{576}$. They do not enumerate all the pieces in its theoretical partition.

## Interpretation

The output is JSON. Status 0 means the data satisfy a sufficient condition in the linked proof draft. It gives an existence argument without coordinates for a particular square. Status 1 is inconclusive. Status 2 includes invalid parameters, insufficient domain and requests for an iteration outside the width condition. Try smaller starting intervals for a width failure. The finite checker does not certify that a general input curve is radial, establish convergence of any infinite tail, or verify the proof drafts.
