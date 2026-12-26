# Six chord areas at a near-square

Status: Proof draft

~~~sh
python3 chordphase.py examples/chordphase.json
python3 -m unittest test_chordphase
~~~

Supply a simple rational polygon, four distinct edge clocks under
`times` and a positive area threshold. Use integers or rational strings.
Clocks run one unit per edge modulo the number of edges. The first clock
marks P. The checker names the other three in counterclockwise geometric
order. The four points must be in strictly convex position.

The fit minimizes the sum of squared distances to an oriented square.
The reported relative error squared is the **maximum** squared distance
to the fitted corners divided by the fitted side squared. For each pair
use the shorter clock arc, oriented from the first named point to the
second. A half-lap tie uses the arc avoiding the seam in its interior.
The output flags whether all four clocks lie in a common interval shorter
than half a lap, as in [L210](notes/chordphase.md).

Each row gives the signed shoelace area closed by the return chord,
its distance from a multiple of the total polygon area, the convex hull
area of the arc and all contacts with the open chord. Isolated contacts
are counted once per point. Overlap intervals give an infinite count.
The finite bound in that case counts each merged interval as one cut,
since its own contribution to signed area is zero. The two opposite
sums use signed areas before reducing modulo the total area.

The star and four-side flags test the distance modulo area against
the threshold. This implies the absolute-area test in L210. It can be
stricter and the polygon period can differ from the contour period
of that lemma. The tool does not estimate intrinsic distances.

The [example](examples/chordphase.json) fits with relative error squared
$34/5104017$. The arc PQ meets its open chord once. Its signed area
$21021$ exceeds its hull area $10972$. At threshold $3/4$ the selected
pairs include stars at P and S. At $1/2$ they include all four sides.
These are finite measurements. The example does not give shrinking
configurations with a persistent nonzero phase.
