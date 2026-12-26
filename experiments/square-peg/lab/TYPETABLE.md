# Recovering angular types from triangles

Status: Proof draft

[A126 / L149](notes/typetable.md) reconstructs the signed degrees of larger squares from the inside contacts at a chosen side length. A second calculation using exterior contacts also resolves the symmetric types under the clearance bound.

```sh
python3 typetable.py examples/typetable.json --details --compare
python3 typetable.py examples/typetable.json --length 10 --compare
python3 typetable.py examples/typetable.json --length 90 --compare
python3 -m unittest -v test_typetable
```

Use a simple counterclockwise `polygon`, without a repeated final vertex, and a positive `length`. The optional `observer` must be strictly interior. Use integers or rational strings. A filename of `-` reads standard input. The checker shares the fixed-length triangle enumerator with [L141](SMALLTURN.md) and uses exact arithmetic in the quadratic field of each hit.

| Length | Inside | Outside | Larger squares by enumeration | Nonzero larger signed entries | Odd larger orbits detected |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 10 | 14 | 13 | 0 | 1 |
| 60 | 10 | 14 | 12 | 4 | 2 |
| 90 | 6 | 10 | 11 | 0 | 0, partial test |

## Reading the report

The entries of `signed_larger` use the four chronological order bits, four right-angle defects `alpha`, four diagonal defects `beta` and the signed degree `value`. Entries of `odd_larger` are representatives of geometric type orbits, with value one. Only nonzero entries are printed. When `all_parities` is false, the parities of quarter-turn invariant types are unknown. In particular a false `larger_square_forced` is inconclusive.

With an observer of sufficient clearance the report includes `signed_smaller_exterior`. Its order bits are complemented. The proof defines these counts on a sufficiently close smooth approximation. For the polygon comparison the following argument justifies counting smaller polygon squares directly.

A sufficiently small triangle on a polygon lies on two incident edges. Its right corner and two other corners must occupy both rays, with two points sharing a ray. Such triangles can occur at arbitrarily small scales. To compare the full exterior signed table to direct enumeration one can round each vertex in a smaller neighborhood by a circular arc tangent to its incident edges. No new infinitesimal **square** is possible there. The rounded local piece bounds one side of a convex set and its supporting normals lie in a fixed open semicircle since the turn is strictly less than a half turn. Four square vertices on this piece would require supporting normals in all four closed normal quadrants of the square, impossible in an open semicircle. Away from vertices the same argument uses a straight line. By compactness, for sufficiently small rounding all squares stay away from collapse, and the signed table agrees by stability. The argument applies also at a reflex corner by taking the convex side locally.

Use `--details` to include the input degree tables. Both use the three positive output signs of A126, including on the exterior side. Use `--compare` to enumerate squares independently by [the polygon search](search.py) with local degrees from [orders.py](orders.py). A continuous family can give `comparison=null`. Degenerate length cuts, including a square at the chosen length, can give `regular=false`. The numerical checks certify the stated finite examples only.
