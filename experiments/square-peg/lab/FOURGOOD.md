# Compare four good corners with square labelings

Status: Proof draft

[Proof, A152](notes/fourgood.md) · [Example](examples/fourgood.json)

Run from the lab directory.

```sh
python3 fourgood.py examples/fourgood.json --details
python3 -B -m unittest test_fourgood
python3 review.py --fourgoods fourgoods.pdf
```

Supply the positive rational polygon, gaps in edge units and translation directions of [A151](SIDEFAN.md). Add a nonempty list of positive `areas` below the minimum squared half-lap chord length. Use integers or quoted rationals.

The two independent gap calculations are as follows.

* Enumerate the four-edge solutions of A151, with both base poles good. Test the opposite two poles as well. Negate the sum of the four-good signs to obtain `Y`. The field `remainder` gives the signed side count less this contribution.
* Enumerate all isolated squares by [the polygon solver](SEARCH.md). Retain the orbits with four good corners. For each of the four cyclic labelings compute the forward gap and the determinant of the inward normal components of the two targets under independent base clocks. Check the alternating signs. Sum over all labelings of span below the prescribed gap and compare with `Y` in every direction.

For area, minimize squared chord length on each affine half-lap piece, including any interior critical point. Count the smaller all-good square orbits in an open half-lap by their unique short labeling. Their signed sum is `predicted_degree`. Count larger orbits and smaller spread orbits separately. This is a prediction from the square side of A152, **not an independent fixed-area root enumeration**.

Nonisolated square families, square contacts at vertices, singular determinants and prescribed values on a transition can require perturbation. These finite tests verify neither the Jordan approximation argument nor the square-free hypothesis.
