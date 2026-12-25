# Which squares persist?

Open [Square_Peg_Parity.html](Square_Peg_Parity.html) locally in a browser. All computations in the report have already been run. The controls compare a change of speed with a change in the actual pairs of points measured. The orange lines show just one known family. The clearance check covers the full loop, including possible intersections with any other family.

The question is whether every simple closed plane curve admits a compact isolated group of squares of odd local degree modulo two after identifying the four cyclic labelings. This package gives sufficient conditions and a worked example. The general claim remains unproved.

## Replay the interval calculations

Use Python 3.10 or later in this directory, with assertions enabled. No third-party packages are needed for the certificates.

```sh
python3 check.py
```

The checker reads the shipped subdivision, verifies every interval, checks the winding, and recomputes the chord bound. It uses the same interval primitives as the generator. Accordingly it can detect bad subdivisions and inconsistent results but cannot independently validate those primitives.

| Arclength offset | Residual clearance above | Cells | Max depth | Winding | Selected parity |
| --- | --- | --- | --- | --- | --- |
| 1/3 | 1/100 | 148 | 14 | 0 | odd |
| 3/10 | 1/400 | 161 | 14 | 1 | even |
| 7/25 | 1/5000 | 226 | 18 | 2 | odd |

The chord test uses 2,173 terminal rectangles with maximum depth 12. The outer connector radius equals 1. Each odd test guarantees a square with side above 1/5. Both tests can certify the same orbit. Section 04 explains the uniform displacement of 1/1200 allowed by the first test on the original parameter clock.

To regenerate `loop_cells.csv` and run the separate chord check, use

```sh
python3 loop_certificate.py
python3 reach.py
```

A row with integers n and h refers to the closed interval from n/2^h to (n+1)/2^h. The half-plane field is the coordinate of the two-corner residual and its certified sign. The coordinates are ordered D, C. All operations used in the certificates are integer or rational with explicit error enclosures.

## Optional numerical illustration

`accumulation.csv` contains ten high-precision examples from section 05. For this optional calculation the tested dependency was mpmath 1.3.0.

```sh
python3 accumulation.py
```

The script writes the sample CSV with rounded values. The residual refers to internal high-precision coordinates before rounding. The proof of infinitely many isolated solutions uses the phase expansion and derivative in the report. The sample does not prove it.

[The lens proof draft](../diagonals/lens-proof.md) contains a separate sufficient condition for a restricted class of curves with two winding arms. That argument is analytic. The report links to the main mathematical sources in section 07.

## Additional checks

Run `node test.cjs` with Node.js 18 or later to exercise the nine combinations of demonstration controls. The test uses a simulated document.

Run `python3 explore.py` with NumPy for the numerical offset sweep in [explore.txt](explore.txt). Its columns give the offset, sampled winding, smallest sampled residual magnitude and corresponding clock time. The grid has 65,536 readings per offset and can miss crossings between samples. Only the three offsets in the certificate table have interval checks here.

In particular the first five offsets, 0.260 through 0.268, lie on the collapsing family at time zero. The residual is exactly zero there, so the winding is undefined. The integers printed for those rows are floating-point artifacts. They illustrate why clearance has to be established before interpreting a winding count.
