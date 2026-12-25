# Tracking a square across refinements

## What broke

On a 512-edge sawtooth polygon, an observer retaining four boundary times selected a square whose diagonal was 1.80% of the largest available. It had selected a small square on the previous polygon. The same polygon admits 249 squares. Adding a physical size check and one earlier restart raised the 512-edge result to 99.91%. The selected square can shrink even when a much larger square remains available.

These are local C++ and Python experiments. Every reported square has four distinct vertices on the boundary. Edges of the square may cross the boundary. This experiment tests the selection rule on finitely many polygons. The result concerns the selection rule. It provides no counterexample to square existence.

![Selected square compared with the available maximum on the sawtooth series](Square_Peg_Failure.png)

The [clock experiments](../clocks/README.md) test what happens when the measured maximum itself goes to zero. Both archives use H for the larger opposite-corner gap. This differs from the minimum gap among all six pairs.

## Test set and results

Three series per family. Each series goes through 32, 64, 128, 256 and 512 edges, except the affine Koch snowflakes, which use 12, 48, 192 and 768. The smooth inputs sample an ellipse and rippled ovals. Distorted inputs are eight-point radial stars with increasingly deep notches. Sawtooth inputs are trapezoids with increasingly fine teeth, whose amplitudes fall inversely with the edge count. All inputs are rounded to integers at a scale that doubles each level from 50,000, then dithered deterministically by up to 3 integer units per coordinate to avoid symmetries. The exact claims apply to these recorded polygons.

Let D be a square's diagonal, Dmax the largest on its polygon and L the polygon diameter. Each edge takes an equal fraction of a lap, regardless of length. H is the larger of the two shorter circular distances between opposite corners in units of a lap. Hmax and Dmax can come from different squares. All minima below are over polygons within the row. The final two columns compare a selected diagonal against Dmax.

| Family | Polygons | Squares | Min Dmax/L | Min Hmax | Worst history | Worst with size check |
|---|---:|---:|---:|---:|---:|---:|
| Smooth samples | 15 | 15 | 64.76% | 0.4720 | 100% | 100% |
| Distorted stars | 15 | 1,023 | 64.62% | 0.4939 | 63.03% | 81.46% |
| Koch approximations | 12 | 878 | 61.72% | 0.4990 | 79.18% | 79.18% |
| Sawtooth | 15 | 2,109 | 50.14% | 0.3279 | 1.80% | 90.20% |
| Extra sawtooth series | 30 | 5,768 | 44.88% | 0.3444 | 86.11% | 86.11% |

The first 57 cases follow [the original protocol](protocol.md). The last 30 are six additional related combs created after devising a gap-based restart. Those cases informed the later size check, so they are exploratory for that method. Refinement levels are related. Counts measure coverage of this set and cannot be read as population success rates.

## Enumeration and checking

Given opposite corners A and C on a pair of edges, the other corners are (A+C ± R(A−C))/2, with R a 90-degree rotation. They are affine in two edge parameters. Test every unordered pair of edges including a repeated edge. Filter possible partners using bounding boxes and linear constraints. Solve the remaining two-variable systems. Each corner has an edge index and a rational fraction in [0,1). No order along the curve is assumed. The exact coordinates are the interpolated integer endpoints divided by scale.

The C++ search uses 64-bit coordinates and coefficients with signed 128-bit determinant and parameter arithmetic. Keep the input limits of 768 edges and absolute integer coordinates at most 1,200,000. It skips singular systems and is accepted here only after an independent check. Each full-search square had exactly two records, one per diagonal. The separate Python implementation shares the diagonal reduction and uses unbounded integers and rational arithmetic. It checks simplicity, square validity, and complete equality of the two sets. It also checks rank-deficient feasible regions by their boundary intersections and flags positive continuous families. See [the checker](audit.py) and the [eight self-tests](selftest_audit.py) including continuous families and missing witnesses.

The primary C++ run tested 2,521,026 edge pairs and 166,195 candidate systems with 23 singular cases. The extra set used 1,050,528 pairs and 144,621 candidate systems with 56 singular cases. Both enumerations agreed on all 9,793 squares, counted separately on each input.

## What the observer retains

The seed on every first level is the first hit when ranking edge pairs by their maximum possible endpoint distance. At the next level the clock tracker retains only the four previous corner times. It ranks possible opposite edges by the sum of the squared circular distances from their midpoints to the two stored times of either diagonal, considering both assignments. A lazy heap streams the lowest scores. The physical tracker substitutes the four planar positions. Both require access to the current polygon for feasibility tests and working memory for the search. The four times are the persistent state between levels.

The first benchmark compares random ordering, maximum possible spatial distance, maximum possible clock gap and a changed clock t → t⁴ at the knots. For the changed clock, reported warped gaps use the exact fourth power at each corner. The other three methods in first.csv transfer time, transfer positions, or apply the exploratory gap warning. The edge-pair count measures search work. A first hit may be a very small square.

In the primary set, ranking by clock gap from scratch cost 177,911 pairs and ranking by spatial distance cost 418,643. Transferring time cost 33,548 pairs and transferring positions cost 27,799. Implementation and queue construction differ. This comparison does not isolate the effect of memory alone. Even choosing the exact maximum H from the full list yielded only 41.21% of Dmax in the worst case. Changing the clock changed the selected maximum-gap index on 42 of 57 polygons, using the first maximum in canonical order.

### Exploratory gap warning

Restart once in global clock-gap order if H falls below half its previous high. Keep whichever result has the larger H. This rule was chosen after seeing the failure. It fired on teeth-2-256, adding 10,166 tests there. The selected fractions at 256 and 512 edges became 99.43% and 99.39%. No extra-series trajectory triggered the warning.

Then try every previous square as an independent starting point for one refinement. In this test the earlier H is the only prior value. Of 2,033 primary starts, 822 were at least half the preceding Dmax. Of those, 29 led to a square below half the new Dmax. The warning caught and repaired six. All 23 misses were on stars. From distorted-3-128, seed index 47, to distorted-3-256, index 82, the ratio fell from 59.21% to 41.34% while H rose from 0.4447 to 0.4795. In the extra set, 902 of 2,956 starts were large and none of those 902 fell below half. These are dependent stress tests, weighted toward polygons with many squares.

### Exploratory physical size certificate

The half-size cutoff is an operational target, chosen in the follow-up. Let w be the smaller of the curve's horizontal and vertical spans. A square of side s has projected width s(|cos θ|+|sin θ|) on either axis, which is at least s. Therefore Dmax ≤ √2 w. Any genuine square satisfying 2D² ≥ w² has D ≥ Dmax/2. The search can check this without knowing Dmax.

In an offline replay the test certified 52 of 57 original clock selections. It withheld approval on both small results and three acceptable results. Of the 822 large starting squares in the stress test, it certified 541 outputs and left 281 unresolved, including all 29 small outputs. More projection directions gave no additional acceptances on these inputs. The certificate is one-sided.

In the live matched benchmark, apply the test at every level. If it fails, use one geometry-first restart and check again. If the second candidate also fails, report inconclusive. Rounding displacement components toward zero in integer units keeps the runtime check conservative. Python verifies the accepted results exactly. Only distorted-2-128 and teeth-2-256 restarted. Their new states carried forward. This differs from testing a fixed list of prior outputs.

| Matched benchmark | Pair tests | Sum of per-case median ms | Worst D/Dmax |
|---|---:|---:|---:|
| Original 57, clock only | 33,548 | 26.43 | 1.80% |
| Original 57, clock and size check | 45,350 | 31.41 | 79.18% |
| Extra 30, clock only | 54,566 | 28.35 | 86.11% |
| Extra 30, clock and size check | 54,566 | 26.28 | 86.11% |

The primary check added 35.2% in pair tests and 18.8% in measured time. It used 98.2% fewer pairs than listing every square, a more demanding output. It used 89.2% fewer pair tests than geometry-first first-hit search. A pair test can entail different numbers of partner checks. Both the bound and the two restarts are included. Working memory and energy were not measured.

The [matched run](results/certified.csv) used 10 timed repetitions and one warm-up, alternating order on each polygon. The original seven-method study used seven timed repetitions and a warm-up, with a separate timing run for the three trackers. All query times include search structures and ordering, excluding file access, offline enumeration and independent auditing. Repetitions have fixed tie seeds. The order and host load can change timings. Compare timings within a run. The extra set had identical pair counts and no restarts, so its timing reversal is a warning against overinterpreting milliseconds. The host reported Intel Xeon Platinum 8573C, GCC 14.2.0 and Python 3.12.16.

## What the limiting argument requires

Suppose continuous parameterizations γₙ converge uniformly to an injective γ on the parameter circle. Let ηₙ be the uniform error. For any fixed δ in (0, 1/2], define m(δ) as the minimum distance between γ(s) and γ(t) over pairs whose circular separation is at least δ. Compactness and injectivity give m(δ) > 0. If H ≥ δ then D ≥ m(δ) − 2ηₙ. Conversely, H tending to zero forces D to zero by uniform continuity. A uniformly positive gap on a subsequence would give a nondegenerate limiting square by compactness. The missing step is proving that such a subsequence exists for every Jordan curve. A finite sample and a rule that can abstain cannot supply that step.

These controls are separate from the enumerated families. See [control cases](controls.py) and [exact values](results/controls.csv).

- A unit square with a square tab of width ε keeps its four original corners. The tab's own four corners form a square with D = √2 ε. A selected square can collapse while a large one remains.
- On a 1 by ε rectangle, the centered ε-square has H = 1/2 under a perimeter clock. Every square has D ≤ √2 ε. The limiting boundary retraces a segment and loses injectivity.
- Rotating that narrow rectangle by 45 degrees makes both axis spans (1+ε)/√2. The certificate then requires D ≥ (1+ε)/2 and may accept nothing. A refusal to certify is inconclusive.
- On the fixed right triangle with corners (0,0), (1,0) and (0,1), put 1−ε of the traversal on the bottom edge from x = 1/8 to 1/4. Neither of its two inscribed squares has a vertex there. All H are at most ε while Dmax stays 1/√2. The parameterizations lose a common injective limit.

## Reproduce

Use Linux, g++ with C++17 and signed 128-bit integers, and Python 3.10 or newer. Only figure.py needs NumPy and Matplotlib. Keep assertions enabled. Run these commands from a disposable copy of this directory. The parallel checks rewrite the audit reports.

- Run `python3 verify.py` for a fast check of the stored reports.
- Run `python3 selftest_audit.py` for the eight checker controls.
- Run `python3 controls.py` for the independent geometric examples.
- Run `python3 parallel_check.py` to independently enumerate and check the main set. Run `(cd check && python3 ../parallel_check.py)` for the extra set.
- Run `bash run.sh` in a fresh copy to rebuild the inputs, executables, all outputs and figure. This replaces recorded timings. Different C++ libraries can break tied priorities in another order.

The [main data](results/) and [additional series](check/results/) share the same layout. The polygon order and rational boundary coordinates are in inputs.json and witnesses.json. Indices in CSV files start at zero. coverage.csv and audit.json summarize enumeration. curves.csv contains per-polygon extrema. first.csv, summary.csv and warnings.csv cover the original comparisons. seed_sweep.csv records one-step stress cases. bounds.csv records the offline projection checks. certified.csv and certified_raw.txt contain the matched run. Each raw timing row records polygon, method, repetition, pairs, restart pairs, nanoseconds, certificate flag and four edge/fraction pairs. The plot uses the matched run.
