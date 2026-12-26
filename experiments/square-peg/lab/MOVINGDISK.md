# A154 · Checking a moving disk certificate

Status: Proof draft

Run `python3 movingdisk.py examples/movingdisk.json --details` for an exact test of the hypotheses in [A154](notes/movingdisk.md). Run `python3 -m unittest test_movingdisk` for regression tests. Only the standard library is required.

Supply a simple polygon in either orientation, an array `disks` with one `[x, y, radius]` entry per vertex before any closing repeat, and a positive target `side`. Use integers or quoted fractions. Each polygon edge, center and radius are interpolated with the same affine parameter. All geometric comparisons use rational arithmetic.

* Check that the center starts inside. On each center span and each boundary edge minimize the squared distance minus the squared radius on the unit parameter square. Check the four corners, stationary points on each edge and the interior stationary point if unique. A singular interior minimum extends along a null line to the boundary. Nonnegativity and positive radii keep the entire center path inside, including at disk tangencies.
* Use the least assigned radius for $r$, the greatest for a lower bound on $\max_E\rho$, and the center path diameter for $d$. For $s\le2r$, the diameter test in (2) is $d\ge s-\sqrt{4r^2-s^2}$. The alternative is $s^2\le2\max u^2$.
* At each vertex set $z=s^2/u^2$ and $q^2=|X-h|^2/u^2$. Up to $z=2+\sqrt2$ test $q^2\le3+2\sqrt2$. Above the cut test $q^2\le1+z+\sqrt{z(4-z)}$. Only square comparisons after checking signs. Concavity in A154 §6 gives the bound between vertices.

With `--details` the output includes each vertex ratio squared and the minimum margin for every center span, together with the corresponding zero-based boundary edge and parameter pair. A negative result concerns this certificate only. The tool verifies sufficient inequalities and does not locate square vertices.
