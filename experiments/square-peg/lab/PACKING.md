# Opposing falls over an interval

Status: Proof draft

[Full argument](notes/packing.md) · [L100](../../../lemmas/geometry/L100-packing.md) · [Example](examples/packing.json)

Run from the lab directory with Python 3.10 or later, using its standard library and the [two-tip](TIPS.md) and [single-match](SECANT.md) utilities.

```sh
python3 packing.py examples/packing.json --witness
python3 packing.py - < examples/packing.json
python3 -m unittest -v test_packing
```

## Input

Use the [two-tip format](TIPS.md). Supply a simple `polygon` or `xy` and two vertex indices in `tips`. The two open arms must lie strictly on opposite sides of the chord. At both tips a sector of aperture at most a right angle must contain the curve, with no two equal-radius perpendicular contacts. The checker validates these hypotheses on the whole polygon. Either orientation works. An optional closing repetition of the first vertex is allowed.

Indices start at zero. The optional nonempty `probes` list uses polygon times $i+t$, where $0\le t<1$ is the fraction along edge $i$. Tip times are excluded. The default probes are all other vertices. For each probe the checker uses the entire opposing arm and the full prefix through the probe on its own arm. All numeric inputs can be integers, decimals or rational strings.

* `cutoff_fraction` defaults to `"2/5"` and must be strictly between zero and one. Multiply by the height of the current probe to get the cutoff $a$.
* `lambda` defaults to zero and can be any nonnegative rational. It specifies a slope to deduct from each measured fall.

## Reading the output

The ordered tips are sent by a direct similarity to $(0,0),(1,0)$. Both upper and lower probes work. Distances $r$ are horizontal distances from the tip under test and heights are absolute distances to the chord line. Lengths are measured in chord units. For a probe of distance $R$ and height $h$, $H$ is the greatest height on the prefix up to the probe with $r\le R$. This restriction includes partial edges on folds, even when a preceding vertex is farther from the tip than the probe.

Read the opposing arm away from the same tip. For each ordered pair $Z,B$ on it put $w=r_B-r_Z$, $d=v_Z-v_B$, $c=w-v_B$ with $v$ denoting its height. Use the inequalities
$$
 0<r_Z<r_B<1,\qquad w<R,\qquad a<c\le H,\qquad d>0,\qquad r_B<R+\min(c,d).
$$
The tool implements the weight $f(w)=w$ in A77. At each real $t$, take the greatest possible contribution $(d-\lambda w)_+$ with empty supremum zero.

| Envelope | Allowed values of $t$ for a secant | Range of integration |
| --- | --- | --- |
| `F` | $r_Z<t<r_B$ | $[0,R+H]$ |
| `G` | $r_Z-d<t<r_B$ | $[0,R]$ |

The threshold is $T=(h^2-a^2)/2-\lambda RW$, with $W=\min(R,H+\max v)$. When $T>0$ the necessary bounds are $2\int F>T$ and $\int G>T$. Each failed strict bound appears in `failures`. Nonpositive thresholds give no exclusion. Each envelope reports the exact integral and its `pieces`, rows of the form `[left,right,left_height,right_height]`. Interpolate the heights linearly on the open interval and use zero in omitted intervals. Values at individual breakpoints need not agree with the limiting heights and do not affect the integrals.

The `contributing_secant` is an exact example with $d>\lambda w$ when one exists. Edges are oriented away from the tested tip, and the fraction is measured in the reported direction. This example need not maximize an envelope. With `--witness` the program additionally checks the initial A75 match at each probe. A `single_match` with different endpoints is possible since the initial contact need not be a retained step of the proof.

A probe failure excludes that tip. If `both_excluded` is true the draft implies a positive cyclic square. With `--witness` the tool also seeks one by exact cell enumeration in the original input coordinates. Other outcomes are inconclusive for this particular integral test. The program does not optimize over unlisted probes, weights or cutoff parameters. Both outcomes give exit code 0, and invalid inputs give exit code 2.

## Exact envelopes

On two fixed ordered polygon edges each point is affine in its edge fraction. All the inequalities are therefore affine in a square of fractions. In a single edge require the earlier fraction to be smaller. Add $d-\lambda w>0$ to keep only positive contributions.

First clip the square by the closed versions of the inequalities. The arithmetic mean of the resulting vertices tests simultaneous strict feasibility. If a strict constraint vanishes at this mean, it vanishes throughout the closed polygon. Otherwise the mean is a witness and the strict feasible part is dense by drawing segments toward that witness. This works also for a segment or a point.

For every vertex of this polygon evaluate the contribution $d-\lambda w$ and place it at **both** horizontal endpoints of its interval in the table. The convex hull of these planar points is the closure of the attainable pairs $(t,d-\lambda w)$ for this edge pair. In fact the left and right endpoint functions are affine and their graphs over the clipped polygon are convex hulls of their vertex values. The region between those graphs is the convex hull of the two graphs. Projection to the displayed coordinates preserves convex hulls. Strict endpoints and strict parameter constraints do not change the upper boundary over the interior of the projected horizontal interval, in the sense of a supremum. At a fixed interior $t$, a strict point at that level exists by interpolating strict points on opposite sides. Mixing with this point approximates every feasible closure value at the same level.

The program extracts each upper boundary and merges them by taking the higher affine function between successive endpoints, splitting at exact rational intersections. Trapezoidal integration is then exact, without sampling a horizontal grid.

## Controls

In the example the upper probe has $R=1/2$, $h=H=1/20$. Each tip admits the initial equal-width match of A75, with $w=11/200$ and strict excess $1/2000$. But $T=21/20000$, $\int F=1341/3872000$ and $\int G=333/1000000$. Both integral tests exclude both tips.

As a threshold control, center the two bumps at input abscissas 890 and 1110, preserving their half-width 10, and set both peak depths to 40. The second integral equals its threshold while the first comparison passes. Raising each depth to $40.000000000001$ makes the integral tests inconclusive. The unit tests also cover same-edge secants, a closed equality face, fold clipping, nonzero slopes and ordered square recovery.
