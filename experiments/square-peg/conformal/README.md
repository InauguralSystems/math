# Square size in conformal clocks

Status: Proof draft

[Problem map](../../../conjectures/square-peg/README.md) · [Counterexamples](../../../counterexamples/README.md) · [Lemma index](../../../lemmas/README.md)

The [L191 size laws](../lab/notes/sizelaw.md) recover sides at simultaneous triangle contacts on an inner annulus. A separate ordered limit measures the largest square on the original boundary. The examples here test which measurements could force a positive size. None settles existence on every Jordan curve.

## Reading order

| Record | Question | Answer in this study |
|---|---|---|
| [L192](../../../lemmas/analysis/L192-hub.md) | Can one positive fraction of conformal radius work for every domain? | [Paloviita's polygons](hub/README.md) have exactly seven squares and a fixed maximum while the enclosed disk grows. This also obstructs a shared bound on smooth inner levels. |
| [L193](../../../lemmas/analysis/L193-powerclock.md) | Does following an all-good square settle survival? | On the [power spiral](power/powerclock.md) two all-good families coexist on every sufficiently deep level. One shrinks and one survives. |
| [L194](../../../lemmas/analysis/L194-movingclock.md) | What changes when the observer moves? | A [nested trajectory](power/movingclock.md) increases the smallest gap of the surviving square above one tenth of a turn. For this map a moving observer does not improve the largest-side limsup. |
| [L195](../../../lemmas/analysis/L195-crowded.md) | Does divergent hyperbolic separation force survival on one continuous family? | A [crowded spiral](crowded/README.md) gives shrinking squares with divergent separation. They fail a lifted-angle test. |
| [L196](../../../lemmas/analysis/L196-quartermodulus.md) | Can L41 allow exponent $1/4$ and still imply Liouville regularity? | The [same spiral](crowded/quartermodulus.md) satisfies the endpoint bound for both L41 clocks and fails regularity. The interior clock has normalized limit 2. It contains squares. |
| [L197](../../../lemmas/analysis/L197-trianglespeed.md) | Does a triangle's speed force it to move outward? | A uniform lower bound holds for full disk speed. On a level circle both the radius and the side of a moving square can be stationary. |

## Fixed measurements

On a centered level of radius $r$, let $m$ be the minimum source gap in turns. Here $H$ is the minimum over the six source pairs of the hyperbolic half-distance sinh. Thus $H=2r\sin(\pi m)/(1-r^2)$. For a single fixed clock, as $r\to1$, a square's side tends to zero exactly when $m\to0$. The [earlier traversal tables](../../../definitions/README.md) use $H$ for a different statistic. When changing observers compare physical lengths in the same units, for example by dividing by the original diameter.

The [L175 tests](../lab/notes/fourgood.md) track the continuous angular changes at all four corners. L193 shows that passing those tests allows collapse with bounded $H$. L195 shows that ordinary positive cyclic order allows collapse with $H\to\infty$. The conjunction remains open here. Can one continuous all-good family collapse with $H\to\infty$ on a single fixed clock? Even such an example would leave the largest square on each level to be studied separately.

## Reproduction

Run from the repository root with assertions enabled.

~~~sh
python3 verification/check.py --suite conformal --verbose
~~~

The [hub](hub/README.md), [power](power/README.md) and [crowded](crowded/README.md) directories document inputs, expected values, and the scope of each certificate. The standard-library regressions also use the lab's [diagonal solver](../lab/search.py) and [moment implementation](../lab/sizelaw.py). For the complete replay install SymPy and mpmath (tested with 1.14.0 and 1.3.0). The two dependency-specific tests report skips when their packages are unavailable. To run those checks directly with no skipping, use

~~~sh
cd experiments/square-peg/conformal
python3 check_square_size.py
python3 crowded/verify_crowded.py
python3 crowded/check_tail.py
~~~

The [independent symbolic checker](check_square_size.py) uses multiplication matrices and traces for L191. It reconstructs the side polynomial before checking the common degree by polynomial gcd in examples with matching multiplicities. It evaluates the nonquarter residues, checks the Fourier equations, extracts three exact circle moments, and verifies the moving square in L197 symbolically. It imports neither lab solver. The [regressions](test_controls.py) compare the continuous-circle moments with exact quadrature and distinguish finite sampling from the continuous limit. No finite computation establishes the limit identities or a positive lower bound for all curves.
