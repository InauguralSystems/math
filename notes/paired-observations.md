# What stays deterministic when both measurements vary?

**Paired observations · 1 January 2027 · Research note**

Run a mile and record 7 minutes 2 seconds. Now run for 7 minutes 2 seconds and suppose you cover one mile. Both reports say **one mile in 7:02**. Only the protocol tells us which quantity was fixed. Neither report says the runner kept a constant speed.

**Keep the pair, the order and the rule that produced it.** The mile report fixes the average pace for that run. Ordered reports form a trajectory. Each recorded time and distance may vary across runs while a relationship holds throughout. Which relationship survives a change of observer, sampling rule or resolution?

[What can be certified?](#po1-what-a-report-can-certify) · [Vary the pairing](#po2-the-same-two-histograms-can-hide-opposite-rules) · [62 prime pairs](#po3-a-nonlinear-check) · [Paper VI](#the-reverse-mirror-in-paper-vi) · [Horizon](#what-a-tidal-history-can-settle) · [Detectors](#when-the-order-of-limits-matters) · [Lean](#what-lean-checks) · [Replay](#replay)

Four questions recur in these examples.

- **Determinism.** Do the same initial data and laws admit a unique future up to the agreed equivalence?
- **Predictability.** Can the chosen observations forecast a particular quantity to the required accuracy?
- **Computability.** Is there an algorithm that meets the specification for every allowed input?
- **Certification.** Does the recorded evidence guarantee the verdict over all compatible runs?

A probability threshold requires a sampling law. Raising that threshold alone cannot establish uniqueness. Conversely, many futures can agree on the answer to one question.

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

**Conditional application.** [Navier–Stokes V, prescribed profiles on one ray](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/build/main.tex#L328-L344) claims that for unforced flow in $\mathbb R^3$ at viscosity one, one can prescribe global regularity or a first singular time and site separately at any **finite** list of distinct positive amplitudes. The proposed construction gives a single smooth compactly supported divergence-free field $u$ whose multiples realize those choices. For instance $u,2u,3u$ can give blowup, regularity and blowup. This would refute the claim that every such ray has a single monotone threshold.

Choose four singular outcomes for the four cells above, with $D$ the distance from a fixed origin to the prescribed site. We supply the probabilities of choosing the amplitudes. The table stands on its own. Its replay does not simulate fluid flow.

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

**Scope of the arithmetic example.** [Paper VII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VII/README.md) claims the grand Riemann hypothesis and generalized Ramanujan conjecture for unitary cuspidal representations of $\mathrm{GL}_n$ over number fields. [Paper XII](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XII/README.md) claims the central order of vanishing equals the Bloch–Kato Selmer group dimension for semisimple geometric Galois representations of weight $-1$ over number fields. The finite test above uses only the classical recurrence and provides no verification of those results.

## PO4. What survives a change of observer?

**Reading notes on external manuscripts.** The following applications take the authors' results as hypotheses. Each deduction below specifies the information it uses.

### The reverse mirror in Paper VI

**When can two fluctuating records predict one another?** In this example a clock at one fixed pulse strength predicts the leading fluctuation of a curvature measurement made by varying the pulse strength. The pairing and the scale at which we compare the records are essential.

[Vacuum gravitational collapse VI, Theorem A](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/build/main.tex#L224-L265) varies a late gravitational wave of strength $b$ while preserving the geometry near the final segments of two emitting geodesics. Fix the other data $(y,s)$. The authors construct two thresholds $B<C$.

| Pulse | Black region | Signals from arbitrarily high curvature on the emitters |
|---|---|---|
| $b\le B$ | Absent | Reach every sky direction |
| $B<b<C$ | Present | Still reach every direction, with a finite limiting arrival time |
| $b=C$ | Present | Still reach every direction, at unbounded arrival times |
| $b>C$ | Present | Late signals are hidden. The magnitude of the Kretschmann scalar stays bounded throughout the visible region. |

A black region can coexist with a visible singularity. Light reaching infinity originates outside the black region. These are thresholds in the constructed family.

**What is paired.** [Theorem B and its clock diagram](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-VI-Black-hole-formation-and-the-concealment-of-vacuum-singularities-December-30-2026/build/main.tex#L356-L442) compare two protocols in fixed units. Write $\mathcal K$ for the Kretschmann curvature scalar.

1. **Hold $b=C$.** A freely falling emitter approaches the singularity. Another crosses the event horizon far away. Both broadcast their proper times. Mark the first times the emitter sees $|\mathcal K|$ reach $Y$ and $Y^2$. In a fixed sky direction, pair each signal with the second clock's signal having the same first arrival. Call the elapsed times $E(Y)$ and $\Delta(Y)$ respectively. Neither clock needs its remaining lifetime. Set $L(x)=\log(1/\Delta(e^x))$.
2. **Vary $b=C+e^{-d}$.** On the same line of data, let $P_d$ be the supremum of $\log(1+|\mathcal K|)$ over visible events. Here $d$ measures logarithmic proximity to the concealment threshold in pulse strength. No spatial distance enters its definition.

The cancellation pairs **$P_d$ with $L$**. The emitter's own ratio $\log Y/\log(1/E(Y))$ tends to a common $\gamma>2$. In every sky direction, for an open set of infalling clocks, $\log Y/\log(1/\Delta(Y))$ and $P_d/d$ have the same limit points. At fixed $s$, the former tends to a common $r_*>0$ for almost every $y$. It fails to converge on a residual set of full Hausdorff dimension. Thus even this almost sure result has a large exceptional set in a different sense.

**External input.** Fix $s$ and draw $y$ under an absolutely continuous law on the parameter disk. Write $r=r_*$ and $\sigma=\sigma_P>0$. The manuscript gives a coupling with **one** standard Brownian motion $W$ such that almost surely

$$
\begin{aligned}
P_d &= rd+\sigma W(d)+o(\sqrt d),\\
L(x)&=x/r-(\sigma/r)W(x/r)+o(\sqrt x).
\end{aligned}
$$

The sampling of $y$ supplies the randomness. The wave data fix both records. This law does not assign probabilities to different extensions of one past.

**Deduction checked in Lean.** Put $x=rd$ before adding. Then $x/r=d$ and $\sqrt{rd}=\sqrt r\,\sqrt d$. Multiplication by $r$ gives the second fluctuation exactly the opposite coefficient. Hence

$$
\boxed{\quad R(d)=P_d+rL(rd)-2rd=o(\sqrt d)\quad\text{almost surely.}\quad}
$$

One can read this in either direction. The clock predicts $P_d$ by $2rd-rL(rd)$, and the curvature predicts $L(rd)$ by $2d-P_d/r$. Both errors divided by $\sqrt d$ tend to zero. Even a growing error such as $d^{1/4}$ would meet this test. This is a relation between a transformed clock interval and visible curvature in a specific family. It gives no universal law trading time against distance.

**When does breaking the pairing matter?** Replace $W$ in the clock expansion by $V$. The same calculation leaves

$$
R(d)=\sigma\big(W(d)-V(d)\big)+o(\sqrt d).
$$

For $\sigma\ne0$, cancellation at this scale holds **if and only if** $W-V=o(\sqrt d)$. Sharing a path suffices. Matching marginal laws alone cannot ensure it. For example, the reflected Brownian path $-W$ has the same law as $W$, but the leading terms now add. At each $d>0$, $2\sigma W(d)/\sqrt d$ has the same nondegenerate normal law, so the normalized residual cannot tend to zero in probability. This last observation uses the Brownian law, beyond the pathwise algebra.

**Control with exact arithmetic.** Use equally weighted runs $a=\pm1$, $r=4$, $\sigma=2$ and the synthetic records

$$
P_a(d)=4d+2a\sqrt d+1,\qquad L_a(x)=x/4-(a/2)\sqrt{x/4}.
$$

The matched residual is exactly **one**, so its normalized value tends to zero. Swap the two clock records and each marginal is unchanged, but the residual becomes $1+4a\sqrt d$. At $d=100$ the matched pair of residuals is $(1,1)$ and the swapped pair is $(41,-39)$. The mean is still one. A test of the mean alone would miss the broken pairing. These synthetic runs test only the formula.

**A test at one scale.** Suppose the two reported values are $p=P_d$ and $\ell=L(rd)$, with $r>0$ known. Fix nonnegative total error budgets $A,B$ in these transformed units, including both measurement error and any allowed model remainder. Can one signed fluctuation $z$ account for both values? Lean proves

$$
\begin{aligned}
&\exists z\in\mathbb R,\quad
  |p-(rd+z)|\le A\quad\text{and}\quad|\ell-(d-z/r)|\le B \\
&\qquad\Longleftrightarrow\quad |p+r\ell-2rd|\le A+rB .
\end{aligned}
$$

The curvature reading puts $z$ within $A$ of $p-rd$. The clock puts it within $rB$ of $r(d-\ell)$. The two closed intervals meet exactly when the distance between centers is at most the sum of their radii.

For the positive run at $d=100$, set $A=1/2$ and $B=1/8$. The values $(421,95)$ put the two intervals in contact at $z=20.5$. Swapping the clock gives $(421,105)$ and the intervals are disjoint. This is a test of **compatibility** with some common fluctuation at fixed budgets. Even the passing witness differs from the generating fluctuation $20$ of the synthetic run. A pass cannot identify the actual path or establish a Brownian law. Paper VI's little-o terms do not specify numerical budgets at a given finite scale.

### Two other changes of observer

**One orbit, different origins.** On a fixed trajectory of finite total duration, write $T_-$ for time since its start and $T_+$ for time to its end. A shift of origin by $u$ within the trajectory changes the pair to $(T_-+u,T_+-u)$. Choosing the origin randomly can make each reading uncertain while their sum stays fixed. [Newtonian explosions I, two explosive lifetimes](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Sharp-phase-volume-thresholds-for-Newtonian-explosion-and-superhyperbolic-escape-December-29-2026/build/main.tex#L15281-L15320) also explains why the fixed sum disappears when the ensemble includes trajectories of different scales.

**One direction, two histories.** In [Vacuum gravitational collapse I, §9](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4427-L4464), $s$ is the emitter's remaining time or affine parameter, $g$ is the gap from first arrival to the last arrival boundary and $f$ is the received-to-emitted frequency ratio. At a fixed sky direction the manuscript gives $f\,\partial_s g=1$ almost everywhere. The derivative concerns a history. A single pair of values does not measure it.

For a direction varying with $s$, the [two logarithmic exponents](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4501-L4509) sum to **one in the limit** as $s$ tends to zero. The [accumulated reciprocal affine lengths](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L4572-L4652) distinguish a direction that their common leading exponent misses. These statements specify no random distribution over directions.

### What a tidal history can settle

[Vacuum gravitational collapse I](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/README.md) reports an open set of smooth vacuum data in $3+1$ dimensions violating both censorship conjectures in the formulations studied there. Incoming waves can focus from a flat early past. In this construction no black hole forms in the maximal Cauchy development. The same development admits a continuum of conformally inequivalent maximal smooth vacuum extensions. Even specifying the initial data exactly would leave the choice of extension open. No probabilities for those alternatives follow from their cardinality.

**What the instrument reads.** In [§7, Smooth futures and its sampling corollary](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/build/main.tex#L3375-L3440), take a common freely falling observer and one parallel unit axis in its rest frame. The signal $F_c(t)$ is a signed tidal component along that axis in extension $c$. Time zero is the Cauchy horizon crossing. The construction provides a common set of launches of full measure.

| Retained report | What the manuscript implies |
|---|---|
| Value and every time derivative at the crossing | Identical for all labels. |
| Exact values at distinct times accumulating **inside** the common interval $(0,\delta)$ | Determine the label. Two different signals agree at only finitely many points in any compact subinterval. |
| Any deterministic adaptive procedure stopping after finitely many exact queries on each member | In a selected family of maximal extensions, **some** complete answer record occurs in continuum many members. Each query may change the common observer, axis, positive time in its interval and derivative order. |

There need be no uniform cap on the number of queries. The last row allows some records to be informative. The middle row works in arbitrarily short positive intervals but says nothing about a sequence accumulating only at the crossing. The full compact family of labels is a Hilbert cube. The selected family of inequivalent maximal extensions need not itself be compact.

**Finite readings with bounded noise.** Fix a compact space of labels $X$, continuous real readings $h_n$ and a continuous real target $Q$. Lean proves the following statements equivalent.

1. Equality of every $h_n$ forces equality of $Q$.
2. For every $\varepsilon>0$ there are a finite prefix length $N$ and a margin $\eta>0$, uniform over all labels, such that

$$
\left(\forall n<N,\ \lvert h_n(x)-h_n(y)\rvert\le\eta\right)
\quad\Longrightarrow\quad
\lvert Q(x)-Q(y)\rvert<\varepsilon .
$$

To prove the forward direction, take the compact set of pairs whose targets differ by at least $\varepsilon$. Each pair has a reading with a strictly positive gap. The sets where a reading exceeds a chosen positive gap form an open cover. A finite subcover gives a prefix containing the chosen readings and a common positive lower bound on their gaps. If the set is empty, any prefix works. The converse follows by taking arbitrarily small $\varepsilon$.

If each observation has absolute error at most $\eta/2$, two labels fitting the same record satisfy the premise. Taking the target of any compatible label therefore gives an estimator within $\varepsilon$. The argument gives no algorithm to find $N$, the margin or a compatible label. Compactness matters. On the discrete natural numbers, take $h_n(k)=1$ when $n=k$ and zero otherwise, with $Q(k)=k$. The whole history identifies $k$. The first $N$ readings cannot distinguish $N$ from $N+1$.

**Application.** Fix a later tidal reading as target. Sample earlier positive times accumulating strictly between the crossing and the target. On the full cube the manuscript gives continuity and separation, so a finite prefix with a positive noise allowance suffices for any fixed positive target tolerance. This result concerns a chosen observable. It neither selects an entire future nor predicts one from the common past alone.

**What happens as the window shrinks?** Fix two smooth signals $f,g$ agreeing to every order at zero. Subtracting their Taylor expansions gives $f(t)-g(t)=o(t^n)$ for each nonnegative integer $n$. In particular, for every $c>0$ and all sufficiently small $T>0$,

$$
\lvert f(t)-g(t)\rvert\le cT^n\qquad(0\le t\le T).
$$

Allow arbitrary errors bounded in absolute value by $e(T)$ at each time. A shared record on the **whole window** exists exactly when the gap nowhere exceeds $2e(T)$. The midpoint is a witness, including at equality. Thus even continuous monitoring with a fixed positive error allowance or one of the form $cT^n$ cannot guarantee separation on every sufficiently short window. For guaranteed separation of this pair on all such windows, Lean proves the necessary condition

$$
e(T)=o(T^n)\quad\text{as }T\downarrow0\quad\text{for every }n\ge 0 .
$$

This condition alone is insufficient. Take $f=0$ and $g(t)=\exp(-2/t)$ for $t>0$, extended by zero for $t\le0$. These smooth signals differ at every positive time. Yet $e(T)=\exp(-1/T)$ beats every power and still allows the all-zero record for both signals throughout $[0,T]$. The finite-history result fixes the observation schedule before choosing its margin. Here the schedule shrinks toward the crossing. No common positive margin across those schedules follows.

### When the order of limits matters

**Six bodies.** Take equal masses in space with independent standard Gaussian initial positions and velocities in the authors' units. [Newtonian explosions IV](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Universal-computation-and-algorithmic-randomness-in-Newtonian-gravity-December-29-2026/README.md) and [V](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/README.md) report almost sure survival to time one for two through five bodies. For six, a noncollision explosion can send the diameter to infinity in finite time with positive probability. The survival probability $S(1)$ is a Chaitin halting probability for a universal prefix-free machine. Almost sure survival in the smaller systems still permits exceptional trajectories.

**A detector has two settings.** Fix time one. Write $P_\hbar(R)$ for the probability of detecting the configuration in a bounded position window of radius $R$ for a quantum family with this classical limit. At each positive $\hbar$, expanding the windows to cover all configurations recovers unit probability. At a fixed window the semiclassical limit $a(R)$ counts classical trajectories that survive **and** finish in that window. A miss has two possible causes, as the identity $1-a(R)=(1-S(1))+(S(1)-a(R))$ makes explicit. The first term measures loss of survival and the second counts survivors outside the window. Thus the paper's inputs give

$$
\lim_{\hbar\downarrow0}\lim_{R\to\infty}P_\hbar(R)=1,
\qquad
\lim_{R\to\infty}\lim_{\hbar\downarrow0}P_\hbar(R)=S(1)<1 .
$$

**Deduction checked in Lean.** Index decreasing positive $\hbar$ by $n$ and increasing windows by $m$. Assume each row of $P(n,m)$ tends to one, each column tends to $a_m$ and $a_m\to s<1$. There are strictly increasing choices $f,g$ with $P(n,f(n))\to1$ and $P(g(m),m)\to s$. Take each next index large enough to beat the preceding index and meet a vanishing error bound in that row or column. Both settings change along both paths. There is no single joint limit. The elementary table $P(n,m)=\mathbf 1_{n\le m}$ exhibits the same obstruction with $s=0$.

**How large is large enough?** [Paper V, Theorem 13.1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/build/main.tex#L6647-L6792) says that at time one each bounded rational window has a computable **limiting** probability. Choosing a sufficient size for each requested error relative to survival is equivalent to solving the halting problem. This claim concerns the limit taken at fixed window. It gives no corresponding conclusion at a specified positive $\hbar$.

Lean verifies the error accounting in one direction. If the selected window misses at most $2^{-(k+1)}$ of survival and we approximate its limiting probability to within $2^{-(k+1)}$, the triangle inequality gives a rational approximation to survival within $2^{-k}$. The existence of a window for every tolerance does not supply an effective selector.

**A second pairing.** The same theorem compares position and momentum windows enlarged at possibly different computable, nondecreasing, unbounded rates. Among classical survivors missed by at least one of the two windows, the fraction missed by both tends to one. This is a conditional proportion within a shrinking set. Separately, [Theorem 12.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Newtonian-explosions-and-superlinear-escape-in-the-semiclassical-limit-December-29-2026/build/main.tex#L6458-L6565) reports that for initially pure product states with the stated Gaussian limit, entanglement entropy across every nontrivial particle split diverges as $\hbar\downarrow0$ at each fixed positive time. This limiting claim does not require infinite entropy at any fixed positive $\hbar$.

## PO5. How to test the next proposed relationship

**Proposed protocol.** A run can suggest a standard. Freeze that standard before testing new runs.

1. Record the run ID, order, units, time origin, observer, resolution, stopping rule and both readings. Distinguish samples within one trajectory from separate launches.
2. Specify the class of runs and the target. Write the direction of prediction, candidate equation, error tolerance and exceptions in advance.
3. Evaluate on fresh, intact pairs. Split whole runs when adjacent readings share a history. Keep every failure and every excluded row with its reason.
4. Break the pairing within comparable groups while retaining both distributions. Compare the **same frozen rule**. A cyclic shift is a diagnostic. Serial dependence can survive it.
5. Seek two admissible runs with identical retained reports and different answers. One confirmed counterexample defeats exact recovery on the stated class. For bounded real targets, use the tolerance criterion in PO1.

For the reverse mirror example, freeze the clock choice, direction, $r$, centering and scale match $x=rd$. Track each run's signed residual divided by $\sqrt d$ across growing $d$. Pooling before taking the residual can hide a failure. Finite samples can expose a mismatch with a proposed finite error budget. The asymptotic statement alone supplies no such budget.

The [historical EigenScript guide](https://github.com/InauguralSystems/EigenScript/blob/184e5d6bd93809c2ab47c5d0c3503bf9f961557a/docs/OBSERVER.md#L158-L191) treats resolution as a setting of the observer. A [replay correction](https://github.com/InauguralSystems/EigenScript/commit/07e15a50a7a2e3ec81d35cd18982a3671f35915c) shows why that setting belongs in a report. Changing the observer's tolerance, changing the sampling law in PO2 and changing the underlying dynamics are three different interventions.

## What Lean checks

[PairedObservations](../lean/PairedObservations.lean) is a separate Lean 4 target. The results apply to abstract reports, functions and limits. The papers supply the physical inputs. The formalization does not construct a spacetime, a Brownian coupling, a six-body system or a solution of the fluid equations. It does not verify the manuscripts' number theory or computability claims.

| Source | Main statements |
|---|---|
| [Certification](../lean/PairedObservations/Certification.lean) | A decoder on attainable reports exists exactly under PO1. Adding information preserves the certificate. The $2\varepsilon$ width criterion is exact. |
| [ReverseMirror](../lean/PairedObservations/ReverseMirror.lean) | `mirror_compatible_iff` tests one scale with supplied budgets. `residual_iff` gives the necessary and sufficient pairing condition for nonzero fluctuation coefficient. `ae_reverse_mirror` proves almost sure cancellation from the two shared expansions. |
| [History](../lean/PairedObservations/History.lean) | `history_iff_finite_prefix`, `noisy_history` and `finite_estimator` give uniform finite certification with bounded noise under compactness and continuity. |
| [Tidal](../lean/PairedObservations/Tidal.lean) | `tidal_overlap_iff` gives the exact overlap boundary. `tidal_required_precision` proves the necessary rate for a fixed smooth pair agreeing to all orders. |
| [Detector](../lean/PairedObservations/Detector.lean) | `detector_diagonals` and `no_joint_detector_limit` separate the two limiting values. `detector_survival_approximation` checks the two error bounds. |

The [Lean controls](../lean/tests/PairedObservations.lean) cover the biased and swapped clock records, touching error intervals and a detector table with different limits.

## Replay

Run from the repository root with Python 3.10 or later. The checker uses only the standard library.

~~~sh
python3 experiments/paired-observations/check.py
python3 experiments/paired-observations/check.py --csv > /tmp/paired-observations.csv
diff -u experiments/paired-observations/observations.csv /tmp/paired-observations.csv
~~~

Expected results are 101 probability settings, five scales of matched and swapped clock records with three error budgets, 62 exact prime pairs and no shifted matches. The [archived observations](../experiments/paired-observations/observations.csv) preserve both integer columns. Run `python3 experiments/paired-observations/figure.py` to rebuild the [figure](paired-observations.svg) from that file.

For the separate Lean replay, use Bash, Git and the repository's pinned Lean 4.37.1 toolchain with Lake.

~~~sh
./lean/check-paired.sh
~~~

The [script](../lean/check-paired.sh) fetches the relevant Mathlib cache, builds the paired observations target, runs the controls, replays the modules with Lean's kernel checker and exports the public theorems for Nanoda. Its [axiom allowlist](../lean/paired-nanoda.json) permits only `propext`, `Classical.choice` and `Quot.sound`. Use `--cached` to skip the cache download when dependencies are already available.

**Provenance.** Jonathon McReynolds posed the observer question, the running example and the reverse mirror hypothesis. OpenAI Codex prepared the note, computational checks and Lean proofs. The PO identifiers are local to this note. They carry no claim of priority. The OpenAI manuscripts are cited at their 31 December 2026 repository revision. This note makes no change to any square peg proof status.
