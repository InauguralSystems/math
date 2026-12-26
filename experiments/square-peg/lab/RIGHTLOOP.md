# Interior quarter turns and the two leg counts

Status: Proof draft

Run from this directory.

```sh
python3 rightloop.py examples/rightloop.json
python3 -m unittest test_rightloop
```

Use a simple counterclockwise polygon with rational coordinates and a directed gap strictly between zero and one. The clock gives each edge the same time. See [A76](notes/rightloop.md).

The program uses the [circuit graph](CIRCUIT.md) with **both** comparison cells interior and the quarter-turn equation. A nonzero winding generator produces a rational loop. Each row in the sample gives the lifted boundary time and the two comparison points in Cartesian coordinates. The verifier checks the equation at the endpoints of each affine piece, the absence of any intervening polygon breakpoint, closure with nonzero winding, and strict interior membership along each piece. The reported squared clearance is in the input units.

For a winding loop and regular contacts the program applies the [angle checker](BRIDGE.md), collecting signed counts separately by component and label. It flags nonzero diagonal counts, leg sums, an even origin count and failures of the off-origin pairing. The example gives winding $-1$ and diagonal counts $+1,-1$ on distinct components. A violation contradicts the square-free hypothesis. Passing these checks gives no existence or nonexistence conclusion. If the loop is absent or the gap is irregular the report explains why the test was skipped.
