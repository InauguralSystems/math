# Matching points on two arms

Status: Proof draft

[Proof A107](notes/armmatch.md) · [L130](../../../lemmas/geometry/L130-armmatch.md)

Run from this directory with Python 3.10 or newer.

```sh
python3 armmatch.py examples/armmatch.json --squares
```

Supply a simple polygon under `polygon` or `xy` and two distinct zero-based vertex indices under `tips`. An optional repeated closing vertex has no index. The tool reads the polygon counterclockwise starting at the first tip and reports the original indices in `vertex_order`. Use integers or strings such as `"7/4"` for exact rational data. Use `-` as the input name to read standard input.

## Choosing the two cuts

Give one object per tip under `cuts` in the same order as `tips`. At each tip start both clocks there at zero and advance by one per edge until the opposite tip. The outgoing clock moves counterclockwise and the incoming clock moves clockwise. Use exactly one key per cut.

| Object | Test |
|:--|:--|
| `{"out": 2}` | Fix outgoing clock 2 and sweep the entire other arm. |
| `{"in": "3/2"}` | Fix incoming clock 1.5 and sweep the entire other arm. |
| `{"path": [[0,1],[1,1],[1,0]]}` | Follow the indicated piecewise linear path of outgoing and incoming clock pairs. |

Fixed clocks must be interior. A path starts on the left edge and ends on the bottom edge of the closed clock box. It must avoid the starting and finishing diagonal corners. The tool tests both endpoints of each piece. The other two corners and nonmonotone paths are allowed.

## Interpreting the result

- `excluded` means the full path contains no matching pair. A `rectangle` gives one match. On the reported `piece` interpolate the two clocks with parameter `t` between zero and one. The numbers `t` and `s` use triples `[h,u,r]` representing $h+u\sqrt r$. The two `earlier_edges` are local indices on their respective arms starting at that tip. Translate both points by $si(Y-B)$ to recover the earlier points.
- Each `support` first tests the whole polygon against a closed right sector. When that fails the tool requires strict projection of all other vertices between the tips, which gives (6) of A107 for polygons. For each pair of opposite edges it excludes perpendicular nonzero rays by vertex dot products of one strict sign, or proves (7) by adding the two minimum squared distances. It can bisect each edge five times, alternating between the two. An unresolved edge pair leaves the support test inconclusive.
- `verified` requires a successful support test and a full exclusion at **each** tip. By A107 this guarantees a positive square in the given closed order. A false result is inconclusive. The optional `--squares` runs the separate [closed-arm square search](SHORTSIDE.md) with no size requirement. The example passes both cuts and has one square in this order with squared side $1/49$.
- Exit codes are 0 for a certificate, 1 for an inconclusive test and 2 for invalid input. The program tests polygon data. It does not verify the topological argument.

## Why a finite path test is exact

Split the path at integer clocks so $B,Y$ are affine in the piece parameter $t$. For each pair of candidate earlier edges require $B+si(Y-B)$ and $Y+si(Y-B)$ to be collinear with the corresponding edges. Dot products with the edge vectors bound their positions along the edges and require strictly earlier clocks. Add $s>1$. All rows have the form $a(t)+b(t)s$ equal to zero, nonnegative or positive, with affine coefficients.

The determinant of the two equality rows must vanish. If nonzero as a polynomial, test all its roots on the closed piece, including double roots. On an identity, the signs of all coefficients and pairwise row determinants determine which rows give bounds and the weak ordering of these bounds. Test every attained sign vector using the quadratic sampler from [A103](SHAPEARCS.md). At each candidate intersect the exact half-lines in $s$, including any singleton equalities. A nonzero translation direction and bounded edges give a finite upper bound. A free interval can be witnessed by its midpoint.

This calculation handles degenerate equations and uses no numerical tolerance. The optional square search can be substantially more expensive than the path test.
