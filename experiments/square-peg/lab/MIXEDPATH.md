# Following a square along a diagonal

Status: Proof draft

[A131 / L154](notes/mixedpath.md) pairs inside and outside switches. This checker uses the [A128 input](SIDELOOPS.md), requiring a positive simple polygon, a positive length below $\sqrt2$ times the observer clearance and an interior observer. Give rational strings or integers. Use `-` for standard input.

```sh
python3 mixedpath.py examples/mixedpath.json --compare --details
python3 mixedpath.py examples/mixedpath.json --length 70 --compare
python3 -m unittest -v test_mixedpath test_sideloops
```

## Two independent traversals

First use the side circuits in A128. At each switch the [A126 angle routine](TYPETABLE.md) gives the two active integers $E_{AB},E_{BC}$. The checker verifies their sum against the diagonal arc winding. It verifies constancy along each portion of a circuit and compares the signed diagonal sum with twice the difference of the two turns.

Then traverse the diagonals. Divide the polygon by $1+i$, so diagonals of the prescribed square have rational length equal to the input side length. Split the ordered chord at polygon vertices. At a triangle $ABC$ with $D$ inside register the directed pair $C,A$, and with $D$ outside register $A,C$. The reversed diagonal at each triangle has the wrong strict sign at the fourth corner. In particular a sample at that reversed contact is harmless. For an open piece with diagonal vector $z$, test the two remaining points from its first end with displacements $z/(1+i)$ and $iz/(1+i)$. Keep the piece exactly when the first is inside and the second outside.

The retained graph has valence one at the registered triangle nodes and two at its other nodes. Every path is checked for agreement of the mixed labels at its endpoints. The angle labels use the two different disks and the L133 pole test. The checker also records closed components separately. Irregular cuts can return `regular=false` with a reason. With `--compare` direct enumeration of the larger squares supplies an additional parity check when regular.

## Reading the output

* `visits` gives signed one-based switch numbers in each circuit, as in A128. The signed sum `diagonal` must equal twice `heading` minus twice `position`.
* Each interval gives one-based `ends` in the same numbering. Its signs `sides` are $+1$ for the interior switch and $-1$ for the exterior switch. The fields `gap` and `mark` are the integers $p_0,M$. The four entries of `defects` follow equation (4) in order and `pole` gives $(h,j)$.
* `selected_joins` counts intervals with distinct end types and weight one. Its parity must be one minus `larger_parity`.
* `short_table` gives parity for opposite-end intervals with $p_0=0$, by mark parity and whether the pole pair is nonzero. The interpretation as the table for $S,D$ needs global square exclusion. It does not apply to the example polygon.
* With `--details` each interval lists signed one-based steps in `arcs`. Each arc lists two zero-based nodes. The map `terminals` sends a terminal node to its one-based switch number.

For the seeded stress test use the generator in [A128](SIDELOOPS.md), importing `check` from `mixedpath`. After skipping invalid inputs count the results with `regular` true and a nonempty `catalog`. There were 65 such cases and 15 had an odd number of selected joins. No parity mismatch occurred.
