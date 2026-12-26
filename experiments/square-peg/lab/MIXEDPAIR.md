# Squares using both curves of a nested pair

Status: Proof draft A122 / L145

[Argument](notes/mixedpair.md) · [L145](../../../lemmas/topology/L145-mixedpair.md) · [Example](examples/mixedpair.json)

Run in the lab directory.

```sh
python3 mixedpair.py examples/mixedpair.json --details
python3 mixedpair.py examples/levelgap.json
python3 -m unittest -v test_mixedpair
python3 review.py --graphends graphends.pdf
```

Give two simple counterclockwise polygons named `outer` and `inner`, each as a list of rational points. The outer polygon must strictly enclose the inner. Use one time unit per edge, then divide by the number of edges. Optionally give `side_cuts` as two fractions of a lap strictly between zero and one. Both default to half a lap. All other tables cut at half a lap.

## Reading the report

Use positive square order $A,B,C,D$. Rows and columns are indexed by the forward gaps below, with index zero below the cut and one above. The entries of `degrees` are signed integers in the geometric clock orientation of A122.

| Table | Outer vertices | Inner vertices | Row | Column | Geometric squares in the example |
|---|---|---|---|---|---:|
| `side` | $A,B$ | $C,D$ | $AB$ | $CD$ | 8 |
| `diagonal` | $A,C$ | $B,D$ | $AC$ | $BD$ | 2 |
| `outer_three` | $A,B,C$ | $D$ | $AB$ | $AC$ | 8 |
| `inner_three` | $D$ | $A,B,C$ | $AB$ | $AC$ | 12 |

The two diagonal labelings of one geometric square count separately in the table. A hit exactly on a cut leaves just that table uncertified. A table reports a geometric count only for transverse hits in open edges. The `occupied` list includes sectors of degree zero with actual solutions. With `--details` each nonempty closed edge cell lists its zero-based edges, the vertices of its solution polytope in laps and its signed contribution. A clock seam may read zero or one.

For the side table the example gives
$$
 N=\begin{pmatrix}-2&1\\1&0\end{pmatrix},\qquad (W_O,W_I)=(1,1).
$$
Changing the cuts to `["1/3","2/3"]` gives
$$
 N=\begin{pmatrix}-2&2\\0&0\end{pmatrix},\qquad (W_O,W_I)=(0,2).
$$
The independent windings must match the long row and column. For the diagonal table a half-turn exchanges complementary sectors with no sign change.

The long outer side row splits according to whether the four endpoint defects of A119 vanish. For three outer vertices the report gives the long $AB$ contribution with both endpoints good and the long $AC$ contribution with $B$ bad. These finite inputs have squares on the individual polygons. The identifications with $S,D$ and the twelve-square lower bound require the additional hypotheses in A122.

## Degeneracies and verification

[search.py](search.py) enumerates candidate cells and solves the linear system over the rationals. Its two complex residuals in order `XWYZ` have the same kernel as the geometric equations. The invertible complex linear change preserves orientation. Each nonempty cell has a convex solution polytope. Each tested pair of times is distinct modulo one throughout it by disjointness. Thus each gap is affine there, and vertex values detect all cut hits. The angle labels are constant on the polytope by continuity.

For local degree use one common small target $\epsilon(1,t,t^2,t^3)$ for positive $t$ sufficiently small, then positive $\epsilon$ sufficiently small. This misses every rank-deficient cell image through zero. Cells missing zero remain empty by finiteness and compactness. At a full-rank hit on a wall, the first nonzero entry of the corresponding inverse row determines whether the perturbed root moves into its cell. Sum determinant signs on the accepted cells. This also handles a continuum of unperturbed roots. Individual wall contributions can depend on the perturbation.

Independently, [suffix.py](suffix.py) locates the contact times of both completed corners on a fixed gap loop, including entire overlaps. Use the two distance signs at all breakpoints and contact endpoints. On each intervening interval the signs are fixed, including possible zeros. Joining the endpoint sign vectors stays in the same closed quadrant and avoids the origin since opposite axis values would require another contact. Straight interpolation from the actual distance path preserves winding. The checker also tests the table signs and multiplicities on explicit polygons.

## Exterior angle check

An optional `reference` gives a point $o$ strictly inside the inner polygon. For a pole on that polygon choose an exterior path from the first target to the second. If both targets are on the inner curve, use the boundary path avoiding the pole. If the second is outside, go along the boundary to the first point seen from that target toward the first, then use the straight segment. This cannot pass through the pole since three square corners are noncollinear. Close the path by a straight return and subtract its winding at $o$ from its winding at the pole. This computes the corrected lift of A122 §4.

For the side assignment `exterior.degrees` has rows $00,11$ and columns $B_0+B_2^*$ even and odd. With three inner vertices its rows and columns are the parities of $A_0^*,A_1^*$ respectively. This refinement alone is skipped for a family of roots or if a corrected pair of rays at $o$ is antipodal. The example uses $o=(460,160)$ and gives
$$
 \begin{pmatrix}-1&-1\\0&0\end{pmatrix},\qquad
 \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
Changing the point to $(800,200)$ gives different tables on exactly the same polygons. These squares need not lie in a short angular interval from both points. For the limiting argument one may fix any interior point and then shrink the collar. Any two such choices agree sufficiently far down the collar by joining the points by a compact path in the interior and using uniform clustering along it.
