# A156 · The two endpoint degrees

Status: Proof draft

Run `python3 arcflux.py examples/arcflux.json --details` and `python3 -m unittest test_arcflux`. This standard-library tool checks (5) in [A156](notes/arcflux.md) on a polygon with squares.

Use a simple counterclockwise polygon with one clock unit per edge. Supply `anchors` as increasing, distinct clocks in open edges, with at least two entries. Use positive `gaps` strictly below half a lap. Write integer or quoted rational values. The last arc closes around clock zero.

For every arc the checker compares three computations.

* `fixed_gap` uses the fixed-gap quadratic solver of [A151](SIDEFAN.md), retaining only all-good rectangles with $S$ on that arc. The orientation includes the minus in the definition of $Y_h$.
* `squares` uses the independent rational square solver and the labeling signs of [A152](FOURGOOD.md), restricting the gap and the clock of $S$.
* `start_degree` and `end_degree` solve for $S$ at each endpoint. They enter the prediction with signs minus and plus, respectively. Details include the contacts of each starting cut, so each endpoint list occurs once per gap.

For the last computation use the reciprocal aspect $b$ and the Cramer determinant $D$ of [A153](OBSERVERBASE.md). In an ordered four-edge cell let the local clock of $S$ be $m/(bD)$. At prescribed local parameter $x$ solve the polynomial $H=m-xbD$ by exact Sturm isolation. Check all edge intervals and orders, the strict gap cut and the four good tests at each root. The coordinates $(p,t,g)$ change to the two base clocks followed by $b$ with positive orientation. The local sign is $\operatorname{sgn}(D H'/(bD))=\operatorname{sgn}(H')$.

Ill-conditioned cells with exact degeneracies can be rejected conservatively. In particular a vertex hit, selected multiple root, or a selected endpoint on the gap or square face is outside this comparison. The checker distinguishes zero degree from an empty set. The tests cover cancellation, subdivision and rational cuts on both sides of a square gap.
