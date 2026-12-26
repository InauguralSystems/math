# Testing for larger squares from three vertices

Status: Proof draft A123 / L146

[Proof](notes/lengthbins.md) · [L146](../../../lemmas/topology/L146-lengthbins.md) · [Example](examples/lengthbins.json)

Run in the lab directory.

```sh
python3 lengthbins.py examples/lengthbins.json
python3 lengthbins.py examples/lengthbins.json --compare --details
python3 lengthbins.py examples/lengthbins.json --length 8/5 --compare
python3 lengthbins.py examples/smallturn.json --compare
python3 -m unittest -v test_lengthbins
python3 review.py --graphends graphends.pdf
```

Supply a simple counterclockwise `polygon` with rational coordinates, an interior point `observer` and a positive rational `length`. The squared length must be strictly less than twice the squared distance of the point from the polygon. The option `--length` overrides the file value.

## What the tool computes

The default run uses only three polygon vertices of a moving square of the specified side length. It uses the [L141 solver](SMALLTURN.md) for each triple of polygon edges. This solves the two real triangle equations followed by the length quadratic. The computation uses rational or real quadratic arithmetic. A dependent system, an inscribed square at this length, a relevant vertex hit or a singular contact may give `regular: false`. No degree prediction is made in that case.

The [L145 exterior test](MIXEDPAIR.md) subtracts two windings to find the angular defects. In the order $A,B,C,D$ with $D$ exterior the rays tested at $A,B,C$ go from $B$ to $D$, from $C$ to $A$, and from $D$ to $B$, respectively. The last pair uses the reverse path. With `--details` the output includes the four coordinates and three clock times in edge units for every hit.

| Field | Interpretation |
|---|---|
| `degrees` | The signed table indexed by the first and second exterior defects modulo two |
| `cyclic_odd` | Parity of the larger cyclic squares with both opposite sums in A123 (2) odd |
| `noncyclic` | Parity of all larger noncyclic squares |
| `signed` | Nonzero rows of $(P_r/2,Q_r)$, named `half` and `moment` |
| `larger_square_forced` | A sufficient test. A false value is inconclusive. |

With `--compare` the tool also runs [the four-edge search](SEARCH.md). It uses only squares strictly larger than the cut, restores positive geometric order and computes the interior defects, number of laps and oriented local degrees. [orders.py](orders.py) handles isolated vertex roots by a common generic displacement on all incident cones. A continuous family in the search leaves comparison unavailable. In that case the independent triangle calculation still applies.

## Two controls

The six-vertex polygon at length $6/5$ has 16 exterior triangles. Its table is
$$
              \begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
This forces both kinds. The independent search finds seven larger cyclic squares in the specified class and seven larger noncyclic squares, all transverse. At $8/5$ the table is zero, which still forces the cyclic class.

The twelve-vertex [L141 input](examples/smallturn.json) at length $1/2$ gives
$$
              \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
All signed rows vanish and the prediction is inconclusive. The independent search finds 76 larger squares. This is a finite example of the cancellation possible in the test.
