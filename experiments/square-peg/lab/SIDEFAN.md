# Check outward translations of a prescribed base

Status: Proof draft

[Argument, A151](notes/sidefan.md) · [Example](examples/sidefan.json)

Run from the lab directory.

```sh
python3 sidefan.py examples/sidefan.json --details
python3 -B -m unittest test_sidefan
python3 review.py --sidefans sidefans.pdf
```

Use a simple counterclockwise rational polygon. Enter `gaps` in **edge units**, strictly between zero and the number of edges. Enter a nonempty list of `directions` as pairs $[c,d]$ with $d\ge0$, excluding the zero pair. Use integers or quoted rationals. With $w=R-V$ the translated side vector is $W=(-i+t(c-id))w$, $t>0$. The direction $[0,1]$ produces rectangles. The two horizontal directions shear at constant height.

1. Read the signed entries of the side contact at $t=0$ using [A133](CLOCKTRAP.md), keeping both base endpoint pairs zero.
2. Split the base clock where either endpoint changes edge. On fixed edges solve $Q-S=R-V$ in the base and two target clocks. This gives an affine line. The determinant of $S-V+iw$ and $(c-id)w$ vanishes at a solution. It is at most quadratic along the line.
3. Keep positive parameters and the two good base endpoint tests. Sign by the determinant of the inward normal components of the two velocities in base clock and translation parameter. Verify the negative of the side count, and compare signed contributions separately by cyclic order across directions.
4. For each rectangle use its actual area to send the base to the opposite side and back. Tests also check the differential identity on separate off-curve inputs.

The `--details` output gives clock positions in $V,S,Q,R$ order, $t$, area, traversal order and sign. Irrational values are written as exact quadratic expressions, using the arithmetic of [A111](SIGHT.md). Degenerate linear systems, identical equations, vertex contacts and squares on the prescribed loop can require perturbation. The code checks individual rectangles against the inversion formula. It does not solve the global fixed-area problem or verify square exclusion.
