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

## Two outward tilts

For [A169, equation (1)](notes/strictpair.md), use the same polygon and cuts.

~~~sh
python3 endfan.py examples/endfan.json --tilt 1/8 --tilt 1 --tilt 8 --details
~~~

Each positive rational argument gives the overhang divided by height excess.
The root variable is $X=t/(1+t)$. After clearing $1-X$, the two complex
leg multipliers have real parts $-kX,kX$ and imaginary part $-1$.
This checks all four corners for those ratios. The [pair test](STRICTPAIR.md)
uses two points and an anchor and does not prescribe a ratio.

For polygons with squares, the boundary degree calculation of L185 §4
still works. On a graph piece where projections increase from $V$ to $R$,
the projected distance from $S$ to $Q$ would be $1+2kt$ times the
projected distance from $V$ to $R$, incompatible with strict order.
Thus there are no short-span contributions. The six signed sums are
$2,0,1,1,0,0$ at each of the three ratios. On the first arc the two
face counts change from $(1,1)$ to $(0,2)$. These finite checks allow
switches and make no assertion about the absence of squares.
