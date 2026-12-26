# Three signed ray counts at a graph tip

Status: Proof draft

Run `python3 cuspray.py examples/cuspray.json --details` in this directory. The list `banks` consists of rational rows $[x,f(x),b(x)]$ with a common initial zero and increasing abscissae. Put each upper anchor in `anchors` strictly between knots. The right cut $c$ must exceed $q+b(q)-\min_{[0,q]} f$ for each anchor.

The checker compares two calculations for [L187](notes/cuspray.md).

* Split the square face at graph knots, changes of the sign of $h$ and $d$, preimages of graph knots under both shifted abscissae, and ties in each minimum. Count oriented crossings of the positive horizontal, diagonal and vertical rays on the resulting affine segments. The nonpositive half of the transverse coordinate includes ties, so a tangency at a subdivision point can contribute a cancelling pair.
* Close the strip at its right edge. Use the [four-edge polynomial solver](observerbase.py) and [fixed endpoint cuts](basecut.py) for all-good rectangles from the anchor through the tip up to the right edge. Negate the first-face sign of L185 to use increasing lower abscissa followed by increasing aspect. The right cut keeps this edge free of hits. A square on the cut, an ambiguous polynomial cell or a rectangle vertex at a knot can make an input irregular.

The nine anchors in the example give degrees $0,0,0,2,-1,0,2,-2,-1$. At $q=23$ the six rectangles cancel and only the vertical ray has any crossings. At $q=37$ eleven rectangles give degree $-1$. These finite tests allow squares elsewhere and check the signed boundary calculation. They do not verify continuation at a limiting cusp.
