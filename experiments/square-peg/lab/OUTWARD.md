# Outward rays and ordered hits · A100

Status: Proof draft

Run in the square peg lab.

```sh
python3 outward.py examples/outward.json
python3 -B -m unittest test_outward
```

Supply a simple polygon in `polygon` or `xy` and two distinct boundary times `times`. Vertex zero has time zero and each edge takes one unit, including the closing edge. A repeated closing vertex is optional. Use numbers or quoted fractions. For standard input use `-`. The labels A and B follow the supplied pair. The traversal is put into positive orientation, reversing the clocks about vertex zero if necessary. Both corners of the left square completion must be strictly inside.

The [argument](notes/outward.md) puts A at 0 and B at 1 in the complex plane. Read the two outward rays from i and 1+i at height one. An upward crossing on the right gives R, a downward crossing on the left gives L, and the inverse crossings use lowercase. A flat run on a ray contributes once at its first point if the two ends change sides. A tangency contributes zero. Strictness keeps each run away from the punctures, so its arguments stay in the same lift class.

* `alpha` goes from A to B and `beta` returns to A. Each reports the crossing events, the reduced word and the two signed exponents in R,L order. These are checked against independent polygon windings about the right and left corners.
* `degrees` counts signed subsequences in travel order. Each selected letter contributes its sign. The checker compares the counts before and after reduction and records example hits with squared length ratios relative to the base, including the two end segments.
* `RL_sum` adds the individual right-then-left degrees. For equal exponents j and at least one supported endpoint it must equal 1 − j(1 − j).
* `lifts` gives all right-then-left crossing pairs on the return arc and the nine integer turns relative to (3), in order AY, AZ, BY, BZ, YZ, YC, YD, ZC, ZD. The degree here sums only the pairs with nine zeros. Winding along boundary subarcs or interior connectors closed by straight segments computes these corrections without numerical angles.

In the sample the return arc reads RrRL. The three pair signs are +1, −1, +1 and the restricted degree is one. The first pair gives Y = (8,4) and Z = (−3,4) in the input coordinates. The new length is 11 against a base of 4. A spiral in the tests discards two pairs with opposite signs and a nonzero YC correction. The split example has one hit on each arc and unequal indices.

This is a local calculation on a marked polygon. It cannot certify a spanning component or settle the open parity question in [A81](notes/route.md).
