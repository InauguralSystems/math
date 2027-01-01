# What stays deterministic when both measurements vary?

**Paired observations · 1 January 2027 · Research note**

Run a mile and record 7 minutes 2 seconds. Now run for 7 minutes 2 seconds and suppose you cover one mile. Both reports say **one mile in 7:02**. Only the protocol tells us which quantity was fixed. Neither report says the runner kept a constant speed.

**Keep the pair, the order and the rule that produced it.** The mile report fixes the average pace for that run. Ordered reports form a trajectory. Each recorded time and distance may vary across runs while a relationship holds throughout. Which relationship survives a change of observer, sampling rule or resolution?

[What can be certified?](#po1-what-a-report-can-certify) · [Vary the pairing](#po2-the-same-two-histograms-can-hide-opposite-rules) · [62 prime pairs](#po3-a-nonlinear-check) · [Physics examples](#po4-what-survives-a-change-of-observer) · [Replay](#replay)

**Application to square peg.** The [Lean criterion](../conjectures/square-peg/Paired_Cuts_Lean.md) keeps the size and error of a candidate square on the same observation. The [spiral draft](../conjectures/square-peg/Paired_Cuts.md) asks which tests can be run at independent positions while retaining a common scale.

## PO1. What a report can certify

**Elementary.** Fix a class of possible runs. Let $R(w)$ be the report retained from run $w$, and $Q(w)$ the question to be answered. The report determines the answer on that class exactly when

$$
R(w)=R(v) \quad\Longrightarrow\quad Q(w)=Q(v).
$$

Necessity follows because a rule reading the same report twice must return the same answer. For sufficiency, assign each attainable report the common answer of the runs that produce it. This gives a well-defined function. It need not give a computable way to find the answer.

**At a tolerance.** For a real target, suppose the compatible answers for a given report are nonempty and bounded. A single estimate can be within absolute error $\varepsilon$ of every answer exactly when their supremum minus their infimum is at most $2\varepsilon$. The midpoint of those bounds works. Conversely, a common estimate puts every answer in one interval of length $2\varepsilon$. For a pass/fail threshold, check whether all compatible answers give the same verdict. A very short interval can still straddle the threshold.

**What history adds.** Appending a reading to a report can only shrink the set of compatible runs. Discarding the old readings, changing the experiment or comparing a different target breaks this argument. Even a long history can leave ambiguity. In the repository's [two-observer chord example](../experiments/square-peg/traversal/L12_bit.md), the retained readings at one observer match across a change of chord direction of about 67.3°. A second observer separates those two cases.

**Standard probability formulation.** For finite random variables $X,Y$, the conditional Shannon entropy $H(Y\mid X)$ vanishes exactly when each positive-probability value of $X$ leaves a single possible $Y$ almost surely. This follows by averaging the nonnegative entropies of the conditional distributions. The reverse direction needs a separate test. If $X$ is uniform on $-1,0,1$ and $Y=X^2$, then $Y$ varies and $X$ determines $Y$, but $Y=1$ leaves two signs possible. A statement about probability one can exclude exceptional runs. PO1 explicitly includes every run in the chosen class.

## PO2. The same two histograms can hide opposite rules

**Elementary.** Choose the following distribution of times $T$ and distances $D$ in fixed units. Let $p$ be the total probability of the early–near and late–far outcomes.

| Time | Near, $D=1$ | Far, $D=2$ | Total |
|---|---:|---:|---:|
| Early, $T=1$ | $p/2$ | $(1-p)/2$ | $1/2$ |
| Late, $T=4$ | $(1-p)/2$ | $p/2$ | $1/2$ |
| Total | $1/2$ | $1/2$ | $1$ |

In each row the more likely distance has conditional probability $\max(p,1-p)$. That is the best possible accuracy when predicting distance from time under this known law. Each measurement alone carries one bit of uncertainty at every setting.

- At $p=1$, every pair satisfies $D^2=T$.
- At $p=1/2$, the measurements are independent.
- At $p=0$, every pair satisfies $D^2T=4$.

The remaining uncertainty about distance after observing time is the binary entropy of $p$, since both conditional distributions use the same two probabilities. It ranges from zero bits at the ends to one bit in the middle.

[Download the interactive table](../experiments/paired-observations/pairing.html) and open it locally. The two ends both give complete predictability. The direction reverses. The sampling rule supplies this dial. The separate histograms never move.

**Conditional application.** The [Navier–Stokes V manuscript, prescribed profiles on one ray](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/build/main.tex#L328-L344) claims one smooth initial field at viscosity one can realize prescribed first singular times and sites at finitely many positive amplitudes. If correct, choose four amplitudes giving the four cells, with $D$ the distance from a fixed origin to the chosen site. We supply the probabilities. The table stands on its own. Its replay does not simulate fluid flow.

## PO3. A nonlinear check

**Standard identity.** Choose a prime $p$. Let $\tau(n)$ be the coefficient of $q^n$ in the modular discriminant $q\prod_{m\geq 1}(1-q^m)^{24}$. Pair the normalized measurements at $p$ and $p^2$.

$$
X_p=\frac{\tau(p)}{p^{11/2}},\qquad
Y_p=\frac{\tau(p^2)}{p^{11}},\qquad
Y_p=X_p^2-1.
$$

The last equality follows from the [classical Hecke recurrence](https://mathworld.wolfram.com/TauFunction.html) $\tau(p^2)=\tau(p)^2-p^{11}$. For $p=2$ the integer check reads $-1472=(-24)^2-2048$. This example is discussed in [Arithmetic tensor curve VII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/paper.tex#L354-L370). The wider distribution questions also appear in [the GL(n) Lean collection](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L178-L188). No new conjecture from either collection is needed for this calculation.

**Experimental.** The [checker](../experiments/paired-observations/check.py) computes the two sets of coefficients from the generating function without using the equality it tests. It checks the identity in integers. The display uses rounded numbers.

![All 62 correctly paired points lie on the predicted parabola. Moving each second reading to the previous row removes every exact match.](paired-observations.svg)

With uniform weight on the 62 primes below 300, the sample Pearson correlation is about **0.06455**. Every pair satisfies the rule. Move the second column up one row in increasing prime order, wrapping the first value to the end. Both lists of numbers are preserved, but **zero of 62** shifted pairs satisfy it.

**A false positive to keep.** Every input $X_p$ is distinct in this sample. A lookup table fitted to these rows has empirical conditional entropy zero even after the shift. A fixed formula can fail this control. A freshly fitted lookup table cannot. The calculation tests a known identity, not the predictive accuracy of a learned rule.

In the prime limit the [Sato–Tate distribution for this form](https://www.ma.imperial.ac.uk/~tsg/Index_files/SatoTate.pdf#page=2) is symmetric. Its first and third moments vanish, so the limiting covariance of $X$ with $X^2-1$ vanishes too. Both limiting variances are positive. Linear correlation can therefore vanish even with exact functional dependence.

## PO4. What survives a change of observer?

**Reading notes on external manuscripts.** The following applications use the authors' hypotheses. The arithmetic replay above checks none of these physical claims.

**One orbit, different origins.** On a fixed trajectory of finite total duration, write $T_-$ for time since its start and $T_+$ for time to its end. A shift of origin by $u$ within the trajectory changes the pair to $(T_-+u,T_+-u)$. Choosing the origin randomly can make each reading uncertain while their sum stays fixed. [Newtonian explosions I, two explosive lifetimes](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/build/main.tex#L15281-L15320) also explains why the fixed sum disappears when the ensemble includes trajectories of different scales.

**One direction, two histories.** In [Vacuum gravitational collapse I, §9](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4427-L4464), $s$ is the emitter's remaining time or affine parameter, $g$ is the gap from first arrival to the last arrival boundary and $f$ is the received-to-emitted frequency ratio. At a fixed sky direction the manuscript gives $f\,\partial_s g=1$ almost everywhere. The derivative concerns a history. A single pair of values does not measure it.

For a direction varying with $s$, the [two logarithmic exponents](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4501-L4509) sum to **one in the limit** as $s$ tends to zero. The [accumulated reciprocal affine lengths](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4572-L4652) distinguish a direction that their common leading exponent misses. These statements specify no random distribution over directions.

**Limit of certification.** In the [same manuscript, §7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L3382-L3439), any always-terminating deterministic strategy restricted to the stated tidal measurements has some complete record compatible with a continuum of extensions. Apply PO1 to the target you actually need. A record can settle a particular measurement while leaving the entire continuation undetermined.

**A conditional deduction from §7.** Fix a common observer, one axis and a later time inside its common post-crossing interval. In the manuscript's compact family, the reading at that later time can be determined to any prescribed positive tolerance using finitely many earlier exact readings **after** the crossing. To see this, take a sequence of earlier times accumulating strictly inside the interval before the target time. The paper states that the entire sequence separates the labels and that each reading is continuous in the label. If every finite prefix admitted a pair of labels that agreed on the prefix but differed by at least the tolerance at the target, compactness would give a convergent subsequence of such pairs. Its limit would agree at every sampled time yet still differ at the target, a contradiction. This gives no sample budget, tolerance for measurement noise or prediction from the common past alone.

## PO5. How to test the next proposed relationship

**Proposed protocol.** A run can suggest a standard. Freeze that standard before testing new runs.

1. Record the run ID, order, units, time origin, observer, resolution, stopping rule and both readings. Distinguish samples within one trajectory from separate launches.
2. Specify the class of runs and the target. Write the direction of prediction, candidate equation, error tolerance and exceptions in advance.
3. Evaluate on fresh, intact pairs. Split whole runs when adjacent readings share a history. Keep every failure and every excluded row with its reason.
4. Break the pairing within comparable groups while retaining both distributions. Compare the **same frozen rule**. A cyclic shift is a diagnostic. Serial dependence can survive it.
5. Seek two admissible runs with identical retained reports and different answers. One confirmed counterexample defeats exact recovery on the stated class. For bounded real targets, use the tolerance criterion in PO1.

The [historical EigenScript guide](https://github.com/InauguralSystems/EigenScript/blob/184e5d6bd93809c2ab47c5d0c3503bf9f961557a/docs/OBSERVER.md#L158-L191) treats resolution as a setting of the observer. A [replay correction](https://github.com/InauguralSystems/EigenScript/commit/07e15a50a7a2e3ec81d35cd18982a3671f35915c) shows why that setting belongs in a report. Changing the observer's tolerance, changing the sampling law in PO2 and changing the underlying dynamics are three different interventions.

## Replay

Run from the repository root with Python 3.10 or later. The checker uses only the standard library.

~~~sh
python3 experiments/paired-observations/check.py
python3 experiments/paired-observations/check.py --csv > /tmp/paired-observations.csv
diff -u experiments/paired-observations/observations.csv /tmp/paired-observations.csv
~~~

Expected results are 101 probability settings, 62 exact matches and no shifted matches. The [archived observations](../experiments/paired-observations/observations.csv) preserve both integer columns. Run `python3 experiments/paired-observations/figure.py` to rebuild the [figure](paired-observations.svg) from that file.

**Provenance.** Jonathon McReynolds posed the observer question and the running example. OpenAI Codex prepared the note and the computational checks. The PO identifiers are local to this note. They carry no claim of priority. The OpenAI manuscripts are cited at their 31 December 2026 repository revision. This note makes no change to any square peg proof status.
