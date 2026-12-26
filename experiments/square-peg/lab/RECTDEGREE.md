# Compare the exterior and four-boundary counts

Status: Proof draft

[Proof, A149](notes/rectdegree.md) · [Example](examples/rectdegree.json)

Run from the lab directory.

```sh
python3 rectdegree.py examples/rectdegree.json --details
python3 -B -m unittest test_rectdegree
python3 review.py --rectdegrees rectdegrees.pdf
```

Use the polygon and gap of [A148](RAYSWEEP.md), with rational ray directions at angles from zero inclusive to $270^\circ$ exclusive in the chord frame. Give `ratios` as integers or quoted rationals in $[0,1]$. One half gives rectangles. Zero or one leaves one of the two extensions unchanged.

The checker first computes the signed exterior count using A148. The boundary calculation independently solves all four edge equations.

1. In a pair of base edges write $P-R=\ell c$ for the supplied vector $c$, with $\ell>0$. The heading gives one linear equation $fp+gr=b$ in the edge clocks. Use the direction $(-g,f)$ along that line and call its parameter $w$.
2. With $z=t\ell$ the target positions are $P+i(P-R)+uz\,ic$ and $R+i(P-R)+(1-u)z\,ic$. These are affine in $w,z$. Intersect with the two target lines and check all edge intervals and $z>0$.
3. Use the determinant of the two inward normal components in $w,z$ coordinates. The direction $(-g,f)$ followed by extension and the positive transverse heading gives positive orientation in $p,r,t$. Compute the real heading from the arc starting at $B$ and the pole defects through the boundary avoiding $R$.

The output lists unsigned contact numbers and both signed degrees for each pair. With `--details` the clocks are in order $P,S,Q,R$, starting at the first gap endpoint with one unit per edge. Fields `a` and `d` give the two extended lengths divided by the base length.

Singular auxiliary equations, selected vertex contacts and some inscribed squares at the prescribed heading require perturbation. The finite calculation does not test a continuum of parameter values.
