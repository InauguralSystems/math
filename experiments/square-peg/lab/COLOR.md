# A90 · Exchange colors on two diameter arms

Status: Proof draft

[Proof note](notes/color.md) · [L113](../../../lemmas/topology/L113-color.md) · [Example](examples/color.json)

This tool keeps the two arms separate in the [A88 farthest-point construction](FARTHEST.md). It also compares each switch to a signed [A82 split count](SPLIT.md). All geometric tests and winding computations use exact rational arithmetic.

Run from the lab directory.

```sh
python3 -B color.py examples/color.json --witness
python3 -B color.py - < examples/color.json
python3 -B -m unittest -v test_color
```

## Input

Give a simple counterclockwise `polygon` or `xy`. The closing vertex may be repeated once. Coordinates and optional cycle times accept integers, decimals and quoted fractions. The clock uses one unit per edge, starting at vertex zero.

* `pair` optionally selects two distinct vertex indices. Each must be farthest from the other on the polygon. The default is the lexicographically first diameter pair.
* `cycle` optionally supplies at least three distinct times in one lap, in the desired listing order. Every consecutive pair, including the closing pair, must be excluded in both directions as in A82. The listing need not follow the traversal.

## Arm computation

The upper envelope of squared distances to vertices partitions each pivot arm into finitely many pieces. The chosen farthest vertex on each open piece has the smallest maximizing index. At each change the second endpoint moves to the next vertex along the arc avoiding the pivot. The schedule starts at the **specified** mutually farthest pair and ends with the pair exchanged. Additional switches at either tip handle persistent and multiple ties exactly.

Each arm reports `plus` and `minus`, the signed totals for pivot-first and pivot-second sides. On a square-free traversal the two totals have different parities and the complementary arm has the same two integers in reverse order. The `changes_color` flag tests the parity. A direct hit on the switch makes the affected winding and the flag null.

The events give the pivot time, two vertex choices, all tied indices and the two switch readings. The `star` computation independently sums the degrees of the split rectangles in their moving-time-first orientation and corrects for the switch direction. Without a square on this switch, its `change` equals the minus weight less the plus weight. This local equality is checked even on a polygon with squares elsewhere.

The field `arm_reason` has four possibilities.

* `square_on_switch` gives an actual square in the corresponding event.
* `even_exchange` means that one arm has an even sum of switch totals.
* `exchange_discrepancy` means that the two arms have odd sums but fail the integer reversal test.
* `inconclusive` means these arm tests give no obstruction.

For the first three outcomes the report includes the separation bound of A90 §5. The minimum circular time gap along each step occurs at an endpoint, since one clock is stationary and the other avoids it. The calculation uses at most one quarter lap. The optional `--witness` runs the square search to exhibit a square meeting the bound. The `A88` result separately uses that tool's original envelope schedule, which may omit a tied endpoint visit.

## Cycle computation

At each pivot take its successor and predecessor as the old and new marks. The `cycle` rows give the signed changes computed using the two split rectangles. A split square is reported directly if encountered. Otherwise the sum on an odd cycle must be odd, and the alternating sum on an even cycle must be exactly zero. A failure gives `cycle_discrepancy`. This test is independent of the arm calculation and does not supply a size estimate.

## Example

At the diameter vertices 3 and 7 the example gives arm totals $(1,1)$ and $(0,0)$. The full-loop readings $(1,1)$ pass A88. Both arm sums are even, which certifies a square with squared side at least 32. The four-cycle has signed changes $0,-1,1,0$ and alternating sum two. Its parity alone would miss the discrepancy.

The program returns exit code 0 for a valid calculation, including an inconclusive result, and 2 for invalid input or file errors. Agreement with all tests does not establish square-freeness.
