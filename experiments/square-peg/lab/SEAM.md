# Testing collapse times in the ordered chord strip

Status: Proof draft · [A97](notes/seam.md) · [L120](../../../lemmas/topology/L120-seam.md)

```sh
python3 seam.py examples/seam.json
python3 seam.py - < examples/seam.json
python3 -m unittest test_seam
```

Give a nonempty `families` array. Each entry describes a **different connected component** of the noncollapsed contact space on one hypothetical square-free curve. Do not split a component into separate entries. Use one bad vertex per component.

* `order` is the chronological order of `U`, `P`, `Q` starting at that bad vertex, with geometric names as in [A81](notes/route.md).
* `limits` is an array of three lists of rational times, for the successive forward gaps in that order. Supply a time in list $i$ when gap $i$ tends to one and the starting clock tends to that time. The last gap wraps to the start. Use at least two nonempty lists. Use one fixed real lift of the bad clock into an interval of length less than one per entry. Times in different entries may differ by whole laps. Fraction strings, integers and decimals work.

The output lists all lower-to-upper `readings` and same-edge `arches`. Coordinates are the second time of the ordered pair. `compatible` means these data pass the strip tests. A `reversal` gives two readings that have opposite strict orders on the two edges. An `alternating` witness gives an arch whose ends separate another pair on the strip boundary. In both witnesses add `shift_second` to the horizontal coordinates of the second reading. Family indices start at zero.

In the example, the two `UP` readings have lower times $9/8<5/4$ but upper times $3/2>11/8$. These are different components and a geometric side determines the square. Their projections cannot meet, so this order is impossible.

For each comparison only integer shifts strictly between two rational differences matter. For an arch the interval has length less than one after the order tests, so at most one translate of a given terminal is strictly inside. The code compares different side readings with each other, and different diagonal readings with each other, including comparisons within one component when the two ordered roles differ. It does not require disjointness of a side and a diagonal. It uses quadratic time in the number of output readings and arches, ignoring arithmetic cost.

The tests cover both chronological orientations and all three choices of bad vertex. They check the span criterion against the two interval orders including ties, then test the additional arch restrictions on all 324 pairs of names and omitted gaps with strictly interlacing times. Passing these necessary tests says nothing about realizability on a Jordan curve.
