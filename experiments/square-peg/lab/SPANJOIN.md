# Compare the two arm widths at a corner

Status: Proof draft

[Proof, A146](notes/spanjoin.md) · [Example rays](examples/spanjoin.json)

Run from the lab directory.

```sh
python3 spanjoin.py examples/spanjoin.json --details
python3 -B -m unittest test_spanjoin
python3 review.py --spanjoins spanjoins.pdf
```

Give `corners` as a list of rows of four nonzero rays. Each ray is an ordered pair of integers or quoted rational coordinates in the closed upper half-plane. Supply the **actual** extreme limiting directions in this order.

1. Lower outgoing
2. Upper outgoing
3. Lower incoming
4. Upper incoming

The middle rays can occur in either angular order. The joint spread must be at most $135^\circ$. Arbitrarily enlarging a reported interval can increase the threshold, so enclosing rays alone do not suffice.

With $x,y$ the dot product and determinant of the first and last rays, the vector $(x^2+y^2+xy,y^2)$ points at angle $F(W)$ if $x\ge0$. Use $(x+y,y-x)$ otherwise. Compare with the dot product and determinant vector of each arm by a single signed determinant. Output `threshold_vs_width` gives the signs of the two differences, outgoing first. A plus sign passes. Equality does not.

In the first row the two angular intervals overlap. The joint spread is $45^\circ$ and the threshold is $\arctan(1/3)$. The outgoing width is only $\arctan(1/4)$. The second row has both widths exactly at threshold.

The tool checks the angular inequality for the supplied rows only. It cannot infer limiting directions, the gap projection hypothesis or completeness of a corner list from finite samples.
