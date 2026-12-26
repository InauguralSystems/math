# Lagged radial transport

This exact finite test uses the interval construction in [L230 §§2–3](notes/laggedradial.md) and the [L33 transport inequality](notes/radial.md). Run it from this directory with Python 3.10 or newer.

~~~sh
python3 laggedradial.py examples/laggedradial.json --details
python3 -B -m unittest -v test_laggedradial
~~~

Supply `knots` in the [radial profile format](RADIAL.md) and a positive `scale` $u$ within the profile. Each knot is a pair of squared radius and unwrapped turns. The lift interpolates linearly in squared radius. Use integers, decimals or quoted fractions. A dash reads JSON from standard input.

The final squared radius divided by $u$ must give $R>4$. All reported intervals are in units of $u$. The tool only uses the supplied portion of the arm from $u$ outward.

## Initial pieces and reflections

Set $N=10+\lceil\log_2 R\rceil$, take $M=2^d$ to be the least power of four at least $16N$, and put $h=1/(2000\sqrt M)$. In each of $[1,1.005]$ and $[1.01,3]$, the number of equal pieces is the ceiling of the length divided by $h$. The tool selects the leftmost piece maximizing oscillation, with zero-based index. The two selected intervals are $I$ and $J_0$.

The search checks every piece containing a knot, including both pieces at a shared endpoint. It also checks the first and last pieces of each remaining run. On each run the lift is affine and every piece has the same length, hence the same oscillation. With $s$ knots in a window this requires at most $4s+2$ candidate evaluations. The JSON fields `checked` and `pieces` give the actual and full counts.

At index $k$ stop if $\min J_k\ge R/4$. Otherwise use $I_k=I$ for $k<d$ and $I_k=J_{k-d}$ thereafter. Compute $J_{k+1}=2J_k-I_k$ by [radial.reflect](radial.py). The tool checks the gap and width bounds of L230 (6), strict separation, the angular width condition, containment and arrival within $N$ steps. For the oscillation $\Omega$ of $v\mapsto f(uv)$ it tests
$$
 \Omega(J_{k+1})\ge\min\{\Omega(I_k),\Omega(J_k)\}-4.
$$

A strict violation certifies existence of a nondegenerate square by L33. The first such reflection is recorded in `violation`, with one-based `violating_step`. The run continues to the outer band to check the step bound. Use `--details` to include every reflection. The output also compares `initial_window_minimum`, the lesser oscillation of the two full starting windows, with the upper bound $4000\sqrt M(\Omega([R/4,R])+4N)$ from L230 (3).

## Worked example

In the [example](examples/laggedradial.json), $R=20$, $N=15$, $M=256$, $d=8$ and $h=1/32000$. The first eight reflections use an anchor with oscillation 5, so they require at least 1 turn each. The ninth uses $J_0$ and $J_8$, both with oscillation 20. Its output begins at squared radius $195009$ in the input units and has oscillation 5, below the required 16. Changing the last two turn values from 190 to 201 gives equality and an inconclusive result.

Exit codes are 0 for `certified`, 1 for `inconclusive` and 2 for input or arithmetic errors. The certificate gives a sufficient condition for existence without locating the square. An inconclusive result leaves existence open. The [tests](test_laggedradial.py) compare the sparse partition search with full enumeration on small grids and replay the geometry at extreme initial positions.
