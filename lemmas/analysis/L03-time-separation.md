# L3 · Time separation in a common clock

Status: Standard

Depends on: L2

A gap in traversal time bounds physical size only with control of the traversal.

## Hypotheses and bound

Suppose continuous maps $\gamma_n$ on the parameter circle converge uniformly to an injective $\gamma$. Use shorter circular distance $d$ in laps. For square vertices in geometric order define $g$ as the least of all six pairwise gaps, and $h,H$ as the smaller and larger diagonal gaps. Put $\eta_n=\|\gamma_n-\gamma\|_\infty$. For $0<\delta\le1/2$ let

$$
m(\delta)=\min_{d(s,t)\ge\delta}|\gamma(s)-\gamma(t)|.
$$

Then $H\ge\delta$ implies a side of at least $(m(\delta)-2\eta_n)/\sqrt2$.

## Proof

Compactness and injectivity give $m(\delta)>0$. The triangle inequality on the longer **time** gap bounds the corresponding diagonal from below by $m(\delta)-2\eta_n$. The bound is eventually positive. If it applies along a subsequence, [L2](L02-physical-limit.md) yields a square on the limit. After extracting convergent parameter tuples, the four limits are distinct, so even $g$ stays positive along a further subsequence. Since $g\le h\le H$, positivity transfers, with possibly different thresholds.

## Controls and sources

The [fixed triangle with changing clocks](../../experiments/square-peg/clocks/clock/README.md) has $H_{\max}=13\delta/24\to0$ even though its side-$1/2$ square stays put. [Shallow teeth](../../experiments/square-peg/clocks/other/perimeter.md) also defeat normalized arclength. In contrast, the [nine continuation certificates](../../experiments/square-peg/clocks/proof.md) bound $H_{\max}\ge79/512$ for their specified refinements. [Replay the inequalities](../../experiments/square-peg/clocks/replay.py).

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
