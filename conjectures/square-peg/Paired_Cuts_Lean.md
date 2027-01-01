# What paired measurements certify about a square

**Lean 4 research note · 1 January 2027 · Inaugural Systems / math**

[Proof sources](../../lean/PairedCuts.lean) · [Controls](../../lean/paired-cuts/Controls.lean) · [Replay script](../../lean/check-paired-cuts.sh) · [Axiom lists](../../lean/paired-cuts/verification/axioms.txt)

How large is the largest square on a given curve? Lean verifies that three ways of measuring it give the same limiting answer. We can use rectangles on the curve, arbitrary quadruples on the curve, or even quadruples anywhere in the plane. Each observation must charge size and error to the same four points.

**The existence question remains open in this work.** To force a square by this method, one must show that size survives as error goes to zero. The equivalence below specifies exactly how much is needed.

## 1. A test on a history of observations

Let $\Gamma$ be a nonempty compact subset of the plane. This includes the trace of every continuous curve on a closed bounded interval. Write $S$ for its largest inscribed square side, with $S=0$ if no positive square exists. A square has four distinct vertices in $\Gamma$. The order of the vertices along a traversal of the curve is unrestricted.

The inner product is the ordinary real dot product, including when Lean represents the points by complex numbers. For any ordered quadruple $A,B,C,D$ in the plane, write $u=B-A$, $v=D-A$. Keep two measurements on one record.

$$
Y=\min(\|u\|,\|v\|),\qquad
E=\big|\|u\|-\|v\|\big|+\|C-(B+v)\|
 +\sqrt{|\langle u,v\rangle|}+\sum_{P\in(A,B,C,D)}d(P,\Gamma).
$$

The last sum counts all four positions, including repetitions. The first three terms check equal lengths, parallelogram closure and perpendicularity. The square root puts every term in length units. Zero error and positive size imply that the four points form a genuine square on the target.

A batch consists of finitely many records with nonnegative weights summing to one. Use the **same weights** for both averages. Fix $a>0$. Lean proves the following equivalence.

$$
\begin{aligned}
&\text{A square of side at least }a\text{ lies on }\Gamma\\
&\quad\iff \forall\varepsilon>0\ \exists\text{ a batch with}\\
&\qquad \bar E\le\varepsilon\quad\text{and}\quad\bar Y\ge a-\varepsilon.
\end{aligned}
$$

This is [`batch_criterion`](../../lean/PairedCuts/Robust.lean). In `square_of_history`, it suffices that the mean error tends to zero and the mean size returns arbitrarily late to at least $a-\varepsilon$ for every positive tolerance. Successive batches may use different weights and completely different quadruples. No continuous tracking of an individual square is required.

### The three measurement procedures

For each positive error budget, take the supremum of mean size over all allowed finite batches with mean error within budget. Permit a dummy record of zero size and zero error so that the score always exists.

| Allowed observations | Error | Limit as the budget decreases to zero |
| --- | --- | --- |
| Genuine rectangles on $\Gamma$, longer side $X$ and shorter side $Y$ | $X-Y$ | $S$ |
| Arbitrary ordered quadruples on $\Gamma$ | The first three terms of $E$ | $S$ |
| Arbitrary ordered quadruples anywhere in the plane | The full $E$ | $S$ |

Lean proves the three limits together in [`three_limits`](../../lean/PairedCuts/Robust.lean). The supremum ranges over **all** eligible observations. A search that samples only a few candidates may miss the largest square.

### Why a large outlier cannot supply the size

Write $D_\Gamma$ for the diameter. The triangle inequality gives $Y\le D_\Gamma+E$. Outside the ball of radius $D_\Gamma+1$ about a target point, at least one vertex costs more than one unit of distance. The size there is at most $(D_\Gamma+1)E$.

Inside the ball, compactness applies to all four positions. For every $b>S$, observations with $Y\ge b$ have a positive minimum error if they exist. Combining the two regions gives one finite $C>0$ with $Y\le b+CE$ everywhere. The same bound holds after averaging. This proves the upper limit. A largest square, or the dummy at zero, gives the lower limit.

For rectangles the compactness proof retains flat limits. On a circle, genuine rectangles can converge to a diameter with short side zero. Those extra points create no positive diagonal record. Lean excludes flat segments from the measured rectangle batches.

## 2. A finite guarantee for one batch

Let $0<\tau\le a$ and $\delta>0$. If

$$
\bar Y\ge a,\qquad (D_\Gamma+\delta)\bar E<\tau\delta,
$$

then **one positive-weight record in that batch** has $Y>a-\tau$ and $E<\delta$. This is [`batch_extract`](../../lean/PairedCuts/Robust.lean). It certifies an approximate candidate. An exact existence claim still needs arbitrarily small tolerances or an exact witness.

For example, normalize the diameter to one. With mean size at least $0.30$ and mean error at most $0.001$, take $\tau=\delta=0.05$. The comparison is $0.00105<0.0025$. One of the actual records has size above $0.25$ and total error below $0.05$.

The proof uses a direct failure test. If every positive-weight record failed at least one test, each would satisfy $\delta Y\le\delta(a-\tau)+(D_\Gamma+\delta)E$. Averaging contradicts the strict inequality.

## 3. Why the rectangle trajectory can mislead

Suppose a specified [family of inscribed rectangles](../../lean/PairedCuts/Chain.lean) realizes every longer side in $(0,w]$. Starting at any such length, feed the short side of each rectangle into the next choice of long side. The resulting pairs are $(x_j,x_{j+1})$. For every real observable $f$ and every $N>0$ the difference of its two empirical means is

$$
\frac{f(x_0)-f(x_N)}N .
$$

In particular the mean gap tends to zero. Under square exclusion, Lean proves that $x_j$ and the mean short side both tend to zero. Thus near agreement of the histograms can come entirely from collapse. This checks the logical consequence of the [L290 width hypothesis](../../experiments/square-peg/lab/notes/widthfan.md). The construction assumes that hypothesis. It supplies no square-free Jordan curve.

The [prescribed-side result L292](../../lean/README.md) gives a rectangle with any requested side length strictly between zero and the diameter on a rectifiable Jordan curve. The remaining condition here concerns the other side of the very same rectangle, or a joint bound across a batch.

## 4. Which spiral deductions survived checking?

The spiral files apply the logic of [paired observations](../../notes/paired-observations.md) to the [spiral growth draft](Spiral_Growth.md). Their inputs include facts about the proposed model that have yet to be proved in Lean.

| Lean result | Conclusion | Required input |
| --- | --- | --- |
| `independent_iff`, `recurs_iff_uniform` | Recurrence along every sequence of independent targets is equivalent to one family covering the whole band at each sufficiently small scale with a uniform bound. The family can change with scale. | Independent targets, nested scale windows and success preserved by relaxed bounds for the recurrence equivalence |
| `balanced_threshold` | Trimming signed depths to exact balance retains the claimed area threshold. | Endpoint bounds, turn and area estimates, and the displayed error budget in the theorem |
| `projected_thresholds` | Strict bounds of $1.679m$ for three roles and $1.227m$ for two deep roles | The radius box, squared-radius identity, normalization, appropriate projection estimate and normalized error at most $10^{-4}$ |
| `power_separation`, `cubic_resonance_tight` | $0<V<U$ for every real $\nu>0$. For $\nu=1$, $0.55161<V/U<0.55295$. | The [A316 radius box](../../experiments/square-peg/lab/notes/criticalspiral.md) and squared-radius identity |
| `spiral_lock`, `calm_of_equal_drift` | With a nonzero drift vector, absence of a turn-calm sequence forces an exceptional ratio and eventually one fixed family. Equal nonzero drifts force a turn-calm sequence. | Geometric recurrence, monotonicity of reports, template data, both analytic defect bounds and a vanishing allowance |

Here $b,c,d$ are the normalized template radii at the three non-unit corners. The algebra uses $1+c^2=b^2+d^2$, $U=1-d^{2+\nu}$ and $V=b^{2+\nu}-c^{2+\nu}$. The exceptional values of $a_1/a_2$ are $V/U$ and $U/V$. They express first-order cancellation. Neither value establishes the existence of a compatible geometric family.

Two machine-checked controls constrain the inference. Missing intervals can be disjoint, so a common target may always pass although independently chosen targets defeat both families. Conversely, the two families can take turns covering the band. Failure of each family at arbitrarily small scales separately does not give simultaneous failure.

**The missing geometric argument** must produce recurring reports from absence of turn-calm replacements. It must also justify the analytic defect estimates for the same assignments. In the Lean files, the report predicates and the proposition expressing turn-calm existence are abstract. The implication from a turn-calm sequence to a square on the original loop remains external. The projected constants give no finite starting scale. The work here does not settle the general square peg problem.

## 5. Verification record

Jonathon McReynolds proposed retaining paired measurements and testing what survives changes to the observation rule. OpenAI Codex prepared these Lean proofs and this note. No independent human mathematical review is claimed.

The `PairedCuts` target uses the existing [Lean 4.37.1 toolchain](../../lean/lean-toolchain) and [mathlib 4.37.1 manifest](../../lean/lake-manifest.json). Its 93 public theorem declarations were audited. Ninety use only the three standard axioms `propext`, `Classical.choice` and `Quot.sound`, one uses only `propext`, and two use none. No proof placeholders or added axioms occur in the supplied code.

Lean's kernel replay succeeded on all 15 project modules including the root. Nanoda independently verified the export of all 93 public theorems and their dependencies, checking 20,285 declarations without errors. The six Lean controls include the unit square, a collapse, a collinear false positive and the empty-target edge case. Two [rational spiral controls](../../experiments/square-peg/lab/test_criticalspiral.py) and ten [paired-cut checks](../../experiments/square-peg/lab/test_paired_cuts.py) also passed in Python, including two additional tests of the tighter bounds. Those separate tests supply no Lean proof of the template enclosures.

### Reproduce the checks

From the repository root, with Git, Bash 4 or later, elan and Python 3.10 or later installed, run

```sh
bash lean/check-paired-cuts.sh
(cd experiments/square-peg/lab && python3 -B -m unittest -v test_criticalspiral test_paired_cuts)
```

The first command fetches only the required mathlib modules and builds `PairedCuts`. Use `--cached` to skip the cache download once those modules are available. This target is independent of the extra source checkouts for L292. The [audit](../../lean/paired-cuts/Audit.lean) checks the [axioms](../../lean/paired-cuts/verification/axioms.txt) against the saved lists. The script then checks that the Nanoda [export list](../../lean/paired-cuts/theorems.txt) matches the audit, runs the controls, replays the modules through Lean’s kernel and checks the export with [Nanoda](../../lean/paired-cuts/nanoda.json).

[Build and proof replay](../../lean/paired-cuts/verification/replay.txt) · [Python results](../../lean/paired-cuts/verification/python-controls.txt)

For the measurement protocol, read [`nearbyError`](../../lean/PairedCuts/Nearby.lean) and [`batch_criterion`](../../lean/PairedCuts/Robust.lean). For the spiral argument, start with [`spiral_lock`](../../lean/PairedCuts/Spiral.lean) and inspect its hypotheses before using the conclusion.
