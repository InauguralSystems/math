# A shrinking family and a stable square on one curve

Open [Square_Peg_Degree.html](Square_Peg_Degree.html) locally in a browser. The orange square can shrink all the way to the origin while the teal square remains isolated on the same curve. This gives a counterexample to the inference that following one shrinking family establishes the loss of all squares. The report includes the exact construction and a local degree argument, both open to review.

Here $H$ means the **larger of the two shorter clock gaps across the diagonals**. It differs from the minimum of all six pairwise gaps also used in the project. With the original normalized arclength clock, every positive threshold below half a lap is crossed by the orange family. The teal solution has side $1/\sqrt{5}$. Its local argument gives a nearby square with diagonal above $0.58$ and $H>0.41$ for uniform pointwise displacement at most $1/2000$ on that clock.

On the circle, moving the first label by one vertex reverses the sign of the degree. The [parity experiment](../parity/README.md) takes cyclic orbits and counts modulo two. Whether every Jordan curve admits an isolated odd group remains a research question.

## Replay

Run the two commands in this directory with Python 3.10 or later, assertions enabled, and Node.js 18 or later.

```sh
python3 check.py
node check.cjs
```

The Python replay checks the six entries in [roots.txt](roots.txt), including quarter turns, side lengths, distances from the arc joins, Jacobian determinants and diagonal gaps. It also evaluates the estimates from section 04 numerically. The JavaScript replay checks 501 slider positions, presets, the visibility toggle and cyclic relabeling using a simulated document. Neither test formally verifies the proof.

## Exploratory searches

These optional replays use NumPy and SciPy. The saved results were checked with NumPy 2.3.5 and SciPy 1.17.0. Run in this directory.

```sh
python3 findroot.py
python3 exploration/canonical.py
python3 exploration/allarm.py
python3 exploration/probe.py
python3 exploration/deg.py
```

| Script | Saved output | Scope |
| --- | --- | --- |
| [findroot.py](findroot.py) | [roots.txt](roots.txt) | 1,400 starts with seed 477. Times are in arclength units. The first candidate led to the teal example. |
| [canonical.py](exploration/canonical.py) | [canonical.txt](exploration/canonical.txt) | Sweeps the log radius of corner C and filters for B outside the other radii. |
| [allarm.py](exploration/allarm.py) | [allarm.txt](exploration/allarm.txt) | Varies the arm assignments with the radius of A fixed to one. Reports the phase of B. |
| [probe.py](exploration/probe.py) | [probe.txt](exploration/probe.txt) | Uses a self-contained adaptation of the rational polygon search to group endpoints of square families on truncated polygonal spirals. |
| [deg.py](exploration/deg.py) | [deg.txt](exploration/deg.txt) | Probes local signs with a fixed perturbation vector on deeper polygonal approximations. |

The two scalar sweeps can miss roots without a sign change. The polygon probes use rounded vertices, a display cutoff and heuristic grouping by shared endpoints. The sign calculation skips small determinants. Counts, group order and rounded coordinates can depend on the implementation. These searches supply candidate configurations. They give no exhaustive count on the continuous spiral.
