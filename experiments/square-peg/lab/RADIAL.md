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

[The delayed iteration](LAGGEDRADIAL.md) uses a pair from earlier steps and checks the construction in [L230](notes/laggedradial.md). The example reaches a strict violation at step nine. [L231](notes/logbarrier.md) explains why passing the interval tests alone cannot certify square exclusion. [L232](notes/radiallimits.md) uses the three angular equations to classify the possible nonconstant limits after rescaling.

## Allowing the radius to reverse

Run `python3 returns.py examples/returns.json` for the finite test from [A11, section 3](notes/returns.md). The [example](examples/returns.json) gives successive pairs of squared radius and unwrapped turns. Both variables interpolate linearly in **time**, one time unit per segment. Start at zero squared radius. All later squared radii must be positive. The first hits of $u$ and $v$ delimit the middle time interval, where the key `burst` contains $[u,v]$, with $0<u<v\le 1.01u$. The outer time interval ends at the first hit of $2v$. The maximum squared radius must exceed $4u$.

For every ordered pair of segments, the checker clips their product by time ordering, earlier squared radius at least $u/2$, and later squared radius no greater than the earlier one. These are linear inequalities in two variables. The maximum absolute lift difference occurs at a vertex of that polygon, including when it degenerates to a segment or point. `maximizing_times` gives a pair realizing this maximum $C$. In the example it is $3/20$ turn, attained at times $5/2$ and $4$. Restricting the test to pairs of knots misses this value.

The necessary inequality for a square-free path in A11 is non-strict. The checker therefore requires $H$ **strictly above** the displayed threshold, here $1659/5$ turns. The sample has $H=1000$, $K=0$. The finite existence proof only needs a continuous path avoiding its origin after departure, since the completed square has unequal diagonal endpoint radii. The checker does not test simplicity. It reports total variation of the piecewise affine squared radius. That statistic plays no role in the finite inequality. It cannot establish the asymptotic conditions on an unknown continuation or verify the closed-curve corollary.

## Counting inner passages

Run `python3 crossings.py examples/crossings.json` for [A12](notes/crossings.md). It uses the A11 input format. The checker counts passages across the squared-radius band $[0.65u,0.85u]$. It records each knot on or below the lower side as low, each on or above the upper side as high, and skips all others. Each change of side supplies one passage. A linear segment visits sides in endpoint order, so the continuous profile has the same sequence of alternating visits. Every passage needs a change of side and consecutive changes can share their endpoint. Thus the count is maximal. The output `passage_knots` uses zero-based indices enclosing the passages.

The [sample](examples/crossings.json) has one passage, a later reversal with return cost $3/20$ turn and a burst of 400 turns. Its relative width is $10^{-6}$. The width times $P+1$ must be at most $1/1000$ and the burst must exceed $1959/5$ turns. Both tests pass. The A11 threshold on the same file is $15159/5$ turns. The [tests](test_crossings.py) include both boundary equalities, repeated passages and an independent count on all seven-knot sequences with three possible levels. The status and exit conventions above apply.

## Locating a burst

Run `python3 concentrate.py examples/concentrate.json` for the subdivision in [A13 §2](notes/summation.md). Supply time-ordered `knots` as above and a positive `scale` $u$ with maximum squared radius greater than $4.04u$. The search starts with $[u,1.01u]$. It retains the high children of each eight-way split, choosing one with maximum oscillation when none are high. Separated high children trigger the [A11 transport test](notes/returns.md) instead. The tool tries the A12 comparison at every depth with the original inner band and return allowance. It stops early on success.

Each row of `retained` gives the interval endpoints and first-hit oscillation. In the [sample](examples/concentrate.json) four subdivisions reduce the width from $1/100$ to $1/409600$ while keeping all 400 turns. The [controls](test_concentrate.py) include separated bursts where the first or the second transport step succeeds, adjacent high children, and a flat profile which stays inconclusive. These finite checks do not certify convergence of the infinite series.

## Equal radii

Run `python3 fibres.py examples/fibres.json` for [A14](notes/fibres.md), using the same input as A11. For every squared radius at or above $u/2$ compare the turns at visits to that **same** level. On any pair of nonconstant radial segments, the difference is affine in the level, so the largest absolute difference occurs at the cutoff or at a knot level. For segments of constant radius include both endpoint angles. The result gives the maximum $B$, the level, and witnessing times.

The first-visit angle on $[u,v]$ can have jumps. The tool takes the first value at $u$ and then follows only segments on which the squared radius exceeds all previous values. Each newly attained interval is open on the left, so the oscillation includes the right-hand limit there. Its value at the first hit is still used. The [tests](test_fibres.py) cover jumps, constant radii, a maximum at the cutoff, and a reversal invisible in the first-visit profile.

In the [example](examples/fibres.json) an inward trip spans $9999.9$ turns. The maximum discrepancy on a common circle is only $1/5$ turn. The burst of 51 turns exceeds the A14 threshold of $254/5$. The same profile is inconclusive under A12. This comparison tests the finite inequality only.

## Signed area on returns

Run `python3 signedcoarea.py examples/signedcoarea.json` for
[the pairing argument](notes/fibres.md#pairing-the-crossings).
The [exact checker](SIGNEDCOAREA.md) compares direct integration
with the signed level sum. At time $7/3$ the two corrections
are $+1/16$ and $-1/16$. The first-hit term accounts for the
whole signed integral even though both pairs have nonzero cost.
The check applies to finite profiles. The convergence criterion
for an infinite tail is in [A204](notes/signedcoarea.md).
