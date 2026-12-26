# Counting rectangles with one end fixed

Status: Proof draft

Run from this directory.

```sh
python3 basecut.py examples/basecut.json --details
python3 -m unittest test_basecut
```

Supply a counterclockwise simple `polygon` and `arcs` as pairs of distinct rational clocks inside edges, with one unit per edge and positive wrap. Use fraction strings. This checks [A162 §4](notes/basecut.md) on polygons with squares.

The solver in [A153](OBSERVERBASE.md) gives the four ordered edge clocks as rational functions of reciprocal aspect $X$. Set the first or last clock to its cut and isolate real roots in $(0,1)$. Filter by positive cyclic order, gap shorter than the prescribed arc and all four angular tests. Degeneracies such as a rectangle using both cuts, a square at a cut or a selected multiple root are rejected.

For the signs, let the numerator of the clock difference be $E$, with denominator $X$ times the determinant of the two base equations. The determinant of the two outputs in base clocks has the sign of this same determinant. Implicit differentiation in the increasing extension parameter reverses the sign of differentiation in $X$. With the minus of (3) included, fixing the first clock gives the sign of $E'$ and fixing the last gives its negative. The two reported signed contributions must sum to the independently enumerated signed square count in the open arc. Details include the rational root intervals and defining polynomials in ascending coefficient order.
