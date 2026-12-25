# Simultaneous prefix comparisons at two pointed ends

Status: Proof draft

[Full argument](notes/tandem.md) · [L93](../../../lemmas/geometry/L93-tandem.md) · [Example](examples/tandem.json)

Run from the lab directory with Python 3 and the local polygon utilities.

```sh
python3 tandem.py examples/tandem.json --witness
python3 tandem.py - < examples/tandem.json
python3 -m unittest -v test_tandem
```

## Inputs

Use the [two-tip format](TIPS.md). Supply a simple polygon under `polygon` or `xy` and a pair of zero-based vertex indices under `tips`. The open arms must be strictly on opposite sides of the chord. At both tips the sector aperture must be at most $90^\circ$ with no two equal-radius perpendicular contacts. Either orientation works and the final repetition of the first point is optional. Rational strings, integers and decimals are accepted.

Add a nonempty `cuts` list. Each entry gives a closed `range` $[a,b]$ with $0<a\le b<1$ and optional nonnegative `lambda` and `mu`, both defaulting to zero. A singleton range tests one level. The checker examines **every real level** of each supplied range for the indicated pair of tilts. The `probes` field from TIPS is unused.

Normalize the ordered tips to $(0,0),(1,0)$ by a direct similarity. At the tested tip, $r$ is the horizontal distance from that tip, $u$ the upper absolute height and $v$ the lower absolute height. These lengths are in units of the chord. The upper and lower labels stay fixed in the input frame for both tips. Since the proof allows the two tilts independently, rotating to exchange the tips just exchanges the roles of the tilts and arms.

## Conditions

For each level $t$ and tilts $\lambda,\mu$ take the **first** hit of $r-\mu u=t$ on the upper arm and of $r-\lambda v=t$ on the lower, starting at the tested tip. A prefix consists of the entire arm from the tip up to and including that hit.

| Output | Applied when | Necessary condition on at least one arm, shown for the upper |
| --- | --- | --- |
| `reversal` | Always | $\max_{\rm prefix}(u-\lambda r)-(u_{\rm hit}-\lambda r_{\rm hit})>(\lambda+\mu)u_{\rm hit}$ |
| `horizontal` | $\lambda=\mu=0$ | The reversal succeeds and $u_{\rm hit}/r_{\rm hit}<h/(1+h)$, where $h$ is the maximum slope $u/r$ on the prefix away from the tip |
| `peaks` | $\lambda=\mu=1$ | $\max_{\rm prefix} u<t/2$ |

For the lower arm exchange $u,v$ and $\lambda,\mu$. The two requirements in `horizontal` have to hold on the **same** arm.

## Output

For each tip, `failures` gives all intervals where neither arm satisfies the indicated condition. Right endpoints are included. A flag `left_closed` specifies inclusion on the left. A singleton denotes a single failed equality. When some test fails, `sample` records a level and both first hits, specifying a directed edge away from the tested tip, the fraction along it, the prefix height maximum `peak`, the maximum slope `slope_bound` and the comparison values for `reversal`.

Any failure excludes that choice of tip. If `both_excluded` is true, the proof draft implies a positive cyclic square. The exclusions at the two tips can use different levels and tests. Otherwise the supplied tests are inconclusive. The checker does not optimize over unsupplied tilts or ranges. With `--witness` and both tips excluded, it also searches for a traversal-ordered square by the exact cell enumeration in [components.py](COMPONENTS.md), returning coordinates and squared side in the input units. Both outcomes give exit code 0. Invalid inputs give exit code 2.

## Why the intervals are exact

Read the upper arm from the tested tip. Let $L$ be the largest previously reached value of $r-\mu u$ through the initial endpoint of an edge. If the final value $H$ exceeds $L$, the first hits on the edge are exactly the levels $(L,H]$. An earlier attainment owns level $L$, even when it occurred on a different edge or along a constant segment. The first-hit coordinates depend affinely on $t$ on each such interval.

Let $M$ be the prior maximum of $u-\lambda r$ through the initial endpoint. Along the partial edge the prefix maximum is $\max(M,u_{\rm hit}-\lambda r_{\rm hit})$. Since the threshold is nonnegative, the strict reversal inequality is equivalent to positivity of
$$
 M+\lambda r_{\rm hit}-(1+\lambda+\mu)u_{\rm hit}.
$$
For the horizontal test let $h_0$ be the prior maximum slope, or zero initially. A ratio of affine functions with positive denominator has no strict interior maximum. The hit slope itself cannot be the maximum supplying the strict deficit. Thus the required additional margin is $h_0r_{\rm hit}-(1+h_0)u_{\rm hit}$. For the peak test both the prior maximum and the current height must be below $t/2$.

These are affine margins. Intersect their nonpositive sets with $(L,H]$ and the supplied closed range. Merge the resulting failure intervals separately for each arm, then intersect the two lists. This also handles a change of arm at an isolated common equality.

## Example

Both arms fold back in the horizontal direction. On $[1/4,31/100]$ the horizontal tests find no failure at either tip. At unit tilts the first-hit heights are $1/50,3/100$, and the two earlier peaks are $7/50,3/20$. The reversal succeeds, but the peak condition fails on the whole closed subinterval $[1/4,7/25]$ at each tip. The optional witness has squared side $25$. Moving the left endpoint strictly above $7/25$ makes these tests inconclusive.
