# Two marked tips and reversals on the opposite arm

Status: Proof draft

[Full argument](notes/tips.md) · [L89](../../../lemmas/geometry/L89-tips.md) · [Example](examples/tips.json)

Run from the lab directory with Python 3 and the local polygon utilities.

```sh
python3 tips.py examples/tips.json --witness
python3 tips.py - < examples/tips.json
python3 -m unittest -v test_tips
```

## Input

Give a simple closed `polygon` or `xy` and two distinct vertex indices in `tips`. Indices start at zero and a repeated closing vertex is optional. Either orientation works. Integers, decimal numbers and rational strings such as `"27/2"` are accepted. The checker uses rational arithmetic throughout.

The optional nonempty `probes` list selects points on the arms. A probe time $i+t$ with $0\le t<1$ means the fraction $t$ along the edge from vertex $i$ to its successor, including the closing edge. Tip times are excluded. The default probes are all the other vertices. For each probe the checker considers **every point** of the opposite arm as a possible response, including points inside edges.

The checker sends the two tips to $(0,0),(1,0)$ by a direct similarity, dividing displacements by the complex chord. All lengths in the tests are in units of the chord length. The two open arms must be strictly on opposite sides of the line through the tips, with horizontal projections strictly between them. The labels upper and lower refer to these normalized coordinates for both tip tests.

At each tip, the product of the maximum upper and lower absolute slopes must be at most 1. If it is exactly 1, perpendicular rays are possible only at the two extreme slopes. The checker obtains the squared distance intervals on both extreme rays, including isolated vertices and complete segments on a ray. Any overlap at positive squared distance violates the equal-radius hypothesis. Invalid input or a violation of these geometric hypotheses gives exit code 2.

## Reading the report

The proof draft gives necessary conditions at **one common tip** in the absence of a positive cyclic square. Each probe tests both possible choices of that tip. A single failed condition excludes that choice. If `both_excluded` is true, the tested conditions force a positive cyclic square. The two exclusions may use different probes. Otherwise these probes are inconclusive. Both outcomes give exit code 0. With `--witness` the checker also searches for an exact ordered square on success using [components.py](COMPONENTS.md) and [sectors.py](SECTORS.md). Its coordinates and squared side are in the original input units.

For a probe write $r$ for its horizontal distance from the tested tip and $u$ for its absolute height. Let $s=u/r$. At a point $B$ on the opposite arm write $d$ for its horizontal distance and $v$ for its absolute height. Let $\Delta(B)$ be the maximum absolute height on the subarc from the tip to $B$, minus $v$.

| Failure | Necessary condition at the tested tip |
| --- | --- |
| `inclination` | $u<r$ |
| `series` | $r>\sum_{j\ge0}(u-jE)_+$, where $E=\sup_{d\le 2r}\Delta(B)$ |
| `ratios` | One $B$ with $d<2r$ satisfies **both** $\Delta(B)/d>s^2/(1+s^2)$ and maximum absolute slope on its subarc $>s^2/(1-s+s^2)$ |

The ratio witness gives an edge oriented **away from the tested tip**, a fraction along that directed edge and exact values for the two checks. This witness only tests the necessary inequalities. It need not extend to a contact triangle. The tests cover the displayed bounds at the selected probes. They do not exhaust all possible probe locations or test a continuum of tilted linear functionals.

## Exact edge calculations

On an edge going away from a tip in parameter order let $M$ be the maximum height through its initial vertex. At fraction $t$, $\Delta=\max(0,M-v(t))$. For the series, clip the edge to $d(t)\le2r$. The maximum of this convex function occurs at a clipped endpoint. The far tip may be included for this supremum by continuity when the window reaches it. For positive $E$ put $n=\lceil u/E\rceil$. The sum is $nu-n(n-1)E/2$. Zero $E$ gives `infinite`.

For the ratios, the reversal inequality is a strict affine inequality in $t$. The slope along an edge is a ratio of affine functions with positive denominator away from the tip and has no strict interior maximum. Thus the slope threshold either was already exceeded at a previous vertex, or must be exceeded at $B$ itself. In the latter case add another strict affine inequality. Clip these and $d(t)<2r$ together and take a midpoint whenever feasible. Restricting the search to vertices would miss feasible intervals.

## Controls

Both arms in the example reverse their horizontal direction. The probe at vertex 4 has $r=1/2$, $u=1/5$ at both tips. The opposite depth reaches $1/25$, and the reversals give $E=1/25$. The five terms sum to $3/5$, excluding both tips even though both the inclination and joint ratio checks admit the probe.

Change the ordinates at vertices 9 and 15 to $-5$. The sum becomes exactly $1/2$, still excluding both. With $-6$ instead the selected probe becomes inconclusive. The tests also use a polygon on which only the joint ratio test excludes the tips, and a right-angle sector with unequal contact radii.
