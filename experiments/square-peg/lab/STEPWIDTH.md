# Signed circular progressions at a prescribed projection width

Status: Proof draft

~~~sh
python3 stepwidth.py examples/stepwidth.json --details
python3 -m unittest test_stepwidth
~~~

Use a positive simple polygon and a nonzero rational `normal` $n$.
Heights are $h(Z)=n\cdot Z$, with no normalization. Supply
`widths` as integers or quoted rational numbers strictly between
zero and the full height range. Vertex heights must be distinct.
A width equal to a vertex height difference is excluded.

## The square comparison

We use the entire clock circle in [L206](notes/stepwidth.md).
At the prescribed width $d$ the two height extrema cannot both occur
at interior clocks since this would put both on vertices. The proof
of L206 §3 therefore works here. Every circular hit has exactly one
type of supporting end, a minimum or a maximum. The two types have
opposite signs of $(in)\cdot w$.

Allow all-good squares away from the width cut. In coordinates
$(p,t,g)$ take $t=\pi/2-\delta$ and use the signed distances of
$S,Q$ for unit legs. The degree with third output $d-W_n$ equals
the signed all-good square count on $W_n<d$. To see this, deform
to the rectangle computation of L206 on the width level. There is
no flat hit on the level. The gap stays in a compact band since the
width tends uniformly to zero at one end and to the full range at
the other. The square face is clear **on the level** throughout.

For the rectangle system use the boundary calculation of
[L175 §3](notes/fourgood.md), counting the **positive** third axis
for $d-W_n$. At short gaps local graphs forbid ordered rectangles.
At long gaps the third output is negative, and the extension is
bounded by size on the truncated gap band. Only the square face
$t=0$ contributes, oriented by $(p,g)$. Its contribution is precisely
the signed square count below the cut. This avoids any assumption
about flat progressions below the cut.

Within an open band containing no vertex height difference, every
width level supports one of the two signs. For the unit-leg path
there are no flat hits anywhere in the band, and the signs are
separated even at square hits. Apply the boundary sum between the
two levels to each sign separately. The signed change equals the
corresponding signed square count in the band.

## Computing the faces

On each base edge pair, one end lies at height $h(T)\pm d$ for
an intermediate vertex $T$. The opposite extremum must be internal
by L206 §3. Clip the free clock to the allowed strip. Use the
[circle equations](CIRCLESTEP.md) in the rational half-angle
parameter. Let $\sigma=1$ for a maximum anchor and $-1$ for a
minimum, with $v$ the height derivative on its edge. In coordinates
$(p,t,p+g)$ expansion along the width row gives the following
multipliers for the solver's **negative** degree in free clock and
increasing $t$.

| Anchor | Multiplier |
|---|---|
| $V$ | $-\sigma\operatorname{sgn}v$ |
| $R$ | $+\sigma\operatorname{sgn}v$ |

The [example](examples/stepwidth.json) has these signed results.

| Width | Positive transverse side | Negative transverse side | Sum | Square prediction |
|---|---:|---:|---:|---:|
| 418 | 0 | 0 | 0 | 0 |
| 420 | 0 | 1 | 1 | 1 |
| 425 | 1 | 1 | 2 | 2 |

With `--details` each hit includes the supporting end, the opposite
vertex and an isolating interval. Selected roots at the boundary of
a clipped piece, including ties at both base ends, and unsupported
coincidences stop the solver. Band comparisons skip a pair of cuts
if there is a vertex height difference strictly between them.
No independence of direction is assumed.
