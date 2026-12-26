# Read the signed degree from a prescribed observer

Status: Proof draft

[Proof, A150](notes/axisread.md) · [Example](examples/axisread.json)

Run from the lab directory.

```sh
python3 axisread.py examples/axisread.json --details
python3 -B -m unittest test_axisread
python3 review.py --axisreads axisreads.pdf
```

Use the positive polygon and gap convention of [A148](RAYSWEEP.md). The chord frame places $A$ at zero and $B$ at one. Each entry of `observers` gives $[x,y,b]$ with integer or quoted rational coordinates. Use $y<0$ or $y=0,x<1$ and $0\le b<1$. The midpoint case uses `"1/2"`. The limiting existence assertion at $b=1$ does not provide a degree at that endpoint.

The checker evaluates the correction in A150 (4), using the actual lifted heading at every selected inscribed square. The second calculation directly counts the **exterior** roots. The transfer to rectangles is analytical.

* Use the affine triangle segments of A148 with $S,Q,R$ on three polygon edges. Split where $P$ crosses the filled boundary or its downward rays, and at $v_x=0$. Only $v_x<0$ can contribute. On each remaining open segment the location, lifted half-turn and defects are constant as discrete tests.
* For the observer heading use $\widetilde M=(1-b)R+b(P_x,\max(P_y,0))$. The sign of $\theta-\gamma$ is the opposite of the sign of $v\cdot(\widetilde M-Z)$ on the selected half-turn. Thus the signed contribution in increasing segment parameter is the final indicator of a negative dot product minus the initial one. This counts the net degree even if the dot product has two roots.
* Orient by the determinant of the two inward normal rows of the distance equations followed by the segment tangent, in positive $R$ clock and planar $P$ coordinates. This uses no angular derivative.

The output compares `predicted` and `direct` for each nonzero pair. The `--details` option lists nonzero terms with edge indices in $S,Q,R$ order starting at $A$, and endpoint pairs $(R,v)$ under `bounds`. These are signed segment contributions, not unsigned contact counts. Degenerate auxiliary systems, equality at a selected segment end and square contacts at the observer heading can require perturbation.
