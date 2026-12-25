# Can the maximum traversal separation go to zero?

## Result

Yes for a simple limiting outline. The teeth construction in [the full proof](other/perimeter.md) forces the maximum below 1/k, tending to zero with either normalized perimeter time or equal time per edge. The limiting outline is a simple triangle. An inscribed square with side 1/2 survives every level.

The stronger requirement is uniform convergence in a common clock to an injective traversal of the limiting curve. The changing clocks above fail this condition. On the same polygons, with the triangle's traversal clock, the maximum is exactly 1/2 at every level.

Nine other searches kept the stronger requirement. The smallest observed maximum was 0.201268 of a lap. A computer-assisted degree argument gives a common lower bound of 79/512 ≈ 0.154297 for those nine specific 512-edge polygons and all future refinements allowed by their respective rules. This is a lower bound, potentially far from optimal. It applies after those nine specific choices, without implying the same bound for other histories.

![Clocks and maximum square gap](Square_Peg_Clocks.png)

The [tracking experiments](../tracking/README.md) give a different failure in which a selected square becomes small despite a large available square. Both archives use H for the larger opposite-corner gap. This differs from the minimum gap among all six pairs.

## Definitions

Let γ take a parameter in the circle R/Z to a point in the plane. Every complete lap has duration 1. If d is the shorter circular distance and t₁ through t₄ give a square in geometric order, define

    H = max(d(t₁,t₃), d(t₂,t₄)).
    Hmax = maximum H over all nondegenerate inscribed squares.

Only the four vertices have to lie on the curve. The order in which the curve encounters them is unconstrained. In the finite experiments we exhaust all edge locations or use an analytic all-square bound paired with a matching witness. A small square selected by one observer would be insufficient.

For uniform convergence to a continuous injective γ, if two times stay δ apart or farther then their distance in the limiting plane has a positive minimum by compactness. Conversely, shrinking time gaps force physical distances to shrink by uniform continuity. Therefore Hmax tending to zero in the stronger experiment would force all approximate squares to shrink. Even that would not exclude solutions appearing only at the limit.

## Three ways to attack the condition

1. **Wrinkles and ordinary clocks.** The triangle gains 16k² teeth of height 1/(8k) on its bottom edge. Its position error from the triangle can tend to zero while the length of that short wrinkled part diverges. At 2,097,156 edges it accounts for 99.68% of the perimeter. The script checks edge lengths, exact maximizing corners and inequalities. It uses the proof to handle all other possible squares, without listing them. See [perimeter.csv](other/perimeter.csv) and [perimeter.md](other/perimeter.md).
2. **Exact controls.** On one unmodified triangle, assigning time 1−δ to a short interval gives Hmax = 13δ/24. A positive fixed floor on δ preserves a simple limiting traversal, with arbitrarily small positive Hmax across choices of floor. Letting δ go to zero loses uniform convergence. A separate thinning triangle has uniform convergence to a retraced segment. Its maximum gap goes to zero too. See the [derivation and 320 controls](clock/README.md).
3. **Fixed-clock geometric attack.** These nine sequences change the actual boundary while keeping the same horizontal coordinate at each traversal time. The search evaluates all detected squares on each proposal and minimizes their largest gap. The observer never chooses which square counts.

## Geometry and admissible future changes

Each loop consists of two graphs over x ∈ [0,1], traversing the lower one forward and the upper one backward. The horizontal coordinate at time t is 2 min(t,1−t). At the endpoints the graphs meet. In the interior their vertical separation is constrained to be at least

    2 f min(x,1−x).

Series a, b, c have f = 1/16, 1/4, 1/2 respectively. This strict separation prevents a self-intersection. Each level starts by splitting every time interval in half and retaining the old vertices. For level j → j+1, beginning with j = 0 at eight edges, each midpoint receives a vertical change of at most A r^j relative to its parent chord. A is 1/16 in a and 1/8 in b and c. Suffixes 1, 2, 3 use r = 7/20, 11/20, 3/4 respectively.

The computation uses a 2²⁰ integer coordinate grid through j = 6. The infinite continuation is mathematical. Use exact dyadic horizontal coordinates and real vertical offsets within the stated bounds, retain every previous knot, and preserve the gap envelope. No rounding rule is needed after level 6. Zero perturbations are always allowed, and sufficiently small equal shifts to both graphs also preserve the envelope. The tent lower bound is piecewise linear with its midpoint among the original knots. Linear interpolation therefore preserves it. Summability gives uniform convergence and the envelope gives injectivity, including in the limit.

### Search budget

The three widths use 2,000 initial proposals each. Each starting pool is replayed for the three rates. At 16, 32, 64, 128, 256 and 512 edges the nine sequences each try 320, 128, 64, 32, 12 and 5 fresh proposals. There were 11,049 proposal draws after counting each shared starting pool once. Including replays there were 23,049 evaluations plus reruns for witness export. Eighteen evaluations were excluded by the conservative screening rule for singular systems, empty lists or odd counts of diagonal records. This limits claims of optimality. Metadata are in [attack.csv](data/attack.csv).

The C++ filter works on continuous edge pairs, solving linear constraints for all possible partner edges. It computes edge fractions with integer arithmetic, then ranks by floating-point Hmax with physical diagonal and order as tie breakers. Every selected polygon was rechecked by the separate Python rational enumerator, including singular systems and the simple polygon property. Both use the opposite-diagonal reduction. See [audit.json](data/audit.json). The nine trajectories contain 63 retained levels with 383 squares counted with shared starting levels included. The audit covers selected levels, without claiming an exhaustive search of possible curves.

### Observed maximum and certified lower bounds

| Series | Hmax at 8 edges | Hmax at 512 edges | Guaranteed lower bound from 512 onward | Roots in proof box | Signed degree |
|---|---:|---:|---:|---:|---:|
| a1 | 0.223934 | 0.205390 | 13/64 | 1 | −1 |
| a2 | 0.223934 | 0.201268 | 101/512 | 1 | −1 |
| a3 | 0.223934 | 0.219531 | 21/128 | 5 | −1 |
| b1 | 0.259896 | 0.241113 | 61/256 | 1 | −1 |
| b2 | 0.259896 | 0.250964 | 63/256 | 1 | −1 |
| b3 | 0.259896 | 0.254133 | 79/512 | 1 | −1 |
| c1 | 0.316416 | 0.307508 | 39/128 | 1 | −1 |
| c2 | 0.316416 | 0.302647 | 75/256 | 1 | −1 |
| c3 | 0.316416 | 0.337809 | 51/256 | 13 | −1 |

The strongest measured attack and the weakest proven lower bound occur in different series. A search can increase the maximum on refinement because none of the proposals need improve the parent. The boxes were selected after seeing the data and then checked for each specific polygon. See [the certificate proof](proof.md).

## Reproduction

Use a Linux shell with Python 3.10+ and g++ supporting C++17 and signed 128-bit integers. Keep assertions enabled. Run the commands from a disposable copy of this directory because even the individual checks rewrite reports. NumPy and Matplotlib are required only for the chart. The local run used Python 3.12.16 and GCC 14.2.0.

- Run `bash run.sh` from an extracted copy for the entire experiment. This replaces its generated files.
- Run `python3 check.py` to verify the retained polygons and independently re-enumerate the square lists.
- Run `python3 replay.py` to check the signed degrees, tail bounds and eight faces of each recorded four-dimensional box. Use both check.py and replay.py to verify a certificate completely.
- Run `python3 clock/triangle_controls.py` and `python3 other/perimeter.py` to reproduce the separate controls.

Each data/a1.json through data/c3.json includes all knots, edge positions of every square, and search metadata. An edge position [i,t] means the point at fraction t of the edge from vertex i to vertex i+1 modulo the vertex count. Times and edge fractions are rational strings. Coordinates must be divided by the file's scale. The adapted search includes a local copy of the earlier polygon enumerator in [search.cpp](search.cpp). The [protocol](protocol.md) and [replay table](data/replay.csv) record the design and certificate outputs. Only screen.cpp is the entry point for this experiment.
