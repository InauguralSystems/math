# The quarter-turn test on both sides

Status: Proof draft

The checker tests formula (1) of [A127 / L150](notes/quartercut.md) at a specified length. It needs no reference point. It does not trace the connected conformal family or compute the separate equal-value degrees of §3.

```sh
python3 quartercut.py examples/quartercut.json --compare --details
python3 quartercut.py examples/quartercut.json --length 60 --compare
python3 -m unittest -v test_quartercut
```

Use a positive simple `polygon` without a repeated last vertex, positive `length` and optional `directions`, a list of rational unit vectors giving the initial direction of $AB$. The default is $[(1,0)]$. Use integers or rational strings. A filename of `-` reads standard input.

The shared [triangle enumerator](smallturn.py) works in an exact quadratic field on each edge triple. For each chosen direction $u$ the checker keeps triangles with side direction strictly between $u$ and $iu$ in the positive sense. For the pair count it intersects two polygon edges after translation by $i\ell u$ and tests the two remaining corners. Pairs with opposite open signs contribute to neither count. Use `--details` for the boundary clocks, measured in edges from vertex zero.

| Side length | Initial direction | Inside triangles + pairs | Outside triangles + pairs | Larger squares by search |
| ---: | --- | --- | --- | ---: |
| 60 | $(1,0)$ | $3+1$ | $4+2$ | 12 |
| 90 | $(1,0)$ | $3+2$ | $3+2$ | 11 |
| 90 | $(-3,4)/5$ | $1+0$ | $5+4$ | 11 |
| 90 | $(5,12)/13$ | $2+1$ | $1+0$ | 11 |

A nonzero `larger_parity` forces a square of strictly greater side length. An even result is inconclusive. At length 60 [L149](TYPETABLE.md) distinguishes two odd classes even though their total is even.

Use `--compare` for independent enumeration and local degrees via [search.py](search.py) and [orders.py](orders.py). A continuous family may give `comparison=null`. A length or direction with degenerate intersections, seam contacts or a square at the cut can return `regular=false`. A regular direction still gives a result when another direction fails. The checker does not implement the common perturbation permitted in the proof.
