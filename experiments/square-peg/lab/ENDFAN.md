# Seven shape paths on the two ends of a contact arc

Status: Proof draft

Run from this directory.

```sh
python3 endfan.py examples/endfan.json --details
python3 -m unittest test_endfan
```

The input is the polygon and list of positive clock arcs in [A162](BASECUT.md). The first face fixes the starting clock and the last face fixes the final clock. The free clock increases in each case.

For each shape in [A157](RHOMBFAN.md), the two target line equations are affine in that free clock on each edge. Eliminate it, isolate all shape roots exactly, recover the clock, then check edge bounds, order and the four angular tests. The two signs include the minus in the path formula. The solver rejects degeneracies including contacts simultaneously on both faces at a tested shape. See [A163](notes/endfan.md) for why the proof allows those contacts on the continuous path.

The script compares all seven signed totals with an independent square enumeration. It also checks the two signed rectangle contributions and their unsigned counts against [A162](BASECUT.md). The examples allow squares and test the boundary formula on polygons.
