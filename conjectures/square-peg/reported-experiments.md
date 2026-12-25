# Reported descent and fjord experiments

**Status — external report, unreproduced.** These observations came from a Claude summary supplied during the investigation. The original solver, seeds as instantiated, coordinate files, parameter draws and raw outputs were unavailable. No count below is a passing test in this repository. The [independent audit](../../experiments/square-peg/spiral/audit.md) and its [rational calculations](../../experiments/square-peg/spiral/bounds.py) address specific claims that can be checked without those files.

## Residual and descent

The search used $E=\|\Phi\|^2$ for the [square residual](../../definitions/README.md). If all four positions coincide, $E=0$. One proposed remedy was

$$
V=E+\mu\sum_{i<j}\max(0,\delta-d_{ij})^2,\qquad \mu>0,\quad 0<\delta\le 1/4.
$$

A zero requires four separated times. For an injective curve that zero is a square with $g\ge\delta$. The penalty does not produce an admissible threshold. A second proposal divided $E$ by the sum of all six squared pair distances. This removes uniform scale dependence away from collapse. The quotient is undefined at total collapse. [L4](../../lemmas/analysis/L04-local-exclusion.md) records the collinear bound.

The report tested radial graphs $r(\theta)=1+0.15\sum_k 0.7^k\cos(3^k\theta+\phi_k)$ with 4,000 starts per level. It described fewer collapses with normalization and a success fraction falling from about half at levels 1–2 to zero by level 5. The claim that every failed run from level 2 onward reached a strict false minimum needs the exact objective, gradients, Hessians, errors and stopping criteria. A failed search gives no evidence that the curve is square-free.

For a differentiable energy along its negative gradient flow, $\dot E=-\|\nabla E\|^2$. The gradient norm can increase. For $E=1-\cos x$ starting at $x=3$, the flow passes through $\pi/2$ and the norm rises from $\sin 3$ to 1. Another proposed indicator, $S^2-C^2$, equals $n(n-2C)$ when $S+C=n$. The reported value 16 on stalled runs therefore supplies no independent convergence test at fixed $n$.

## Recursive inward notches

A directed edge of length $L$ is split into five pieces by an inward rectangular notch of width $wL$ and depth $hL$. The report allowed jitter up to $0.006L$ in each coordinate of each new point. P starts with a pentagon and $(w,h)=(0.25,0.30)$. Q starts with a quadrilateral described as a square and $(w,h)=(0.30,0.28)$. For centered noiseless notches, each step multiplies the length by $1+2h$ and the sum of squared edge lengths by $2((1-w)/2)^2+2h^2+w^2$. These are idealized factors.

The reported seed label is 0. The size columns divide the largest square side by the reported curve diameter $D$.

| Depth | P count | P size | Q count | Q size |
|---|---:|---:|---:|---:|
| 0 | 3 | 0.655 | 3 | 0.690 |
| 2 | 245 | 0.644 | 327 | 0.690 |
| 4 | 16,487 | 0.645 | 20,311 | 0.690 |
| 6 | 809,821 | 0.646 | 811,769 | 0.690 |

- The Q depth-zero count needs clarification. An exact square boundary has a continuum of centered rotated inscribed squares, including the original and the midpoint square. For example, take $(1,t)$ for $0<t<1$ and its three successive quarter turns about the center of $[-1,1]^2$. A finite count of three requires further details on perturbation or counting.
- Above a reported empty P band near $0.272D$–$0.326D$, the counts at depths 1–6 were 13, 131, 969, 6,523, 41,265 and 270,071. The Q band closed by depth 3–4. Snapshot counts do not control intermediate deformations or future levels.
- For P the neighborhood of the largest square with linking radius $0.005D$ had reported cluster sizes 1, 1, 1, 3, 2, 38 and 300. The last three are even. A cluster from that rule need not have an isolated odd degree. The Q witness stayed near four base corners that never moved.

## What can be checked

The [jitter counterexample](../../experiments/square-peg/spiral/audit.md) permits successive small changes of direction to accumulate at a single corner. The two descendants can coincide after 46 square-base steps or 59 pentagon-base steps. This refutes a guarantee for all allowed perturbations. It says nothing about whether the quoted runs actually intersected. The repair there keeps the mouth points on their baseline. It changes the admissible perturbations.

To reproduce the original counts, obtain the base vertices, random generator and seed handling, mouth offsets, deformation schedule, tolerances, rules for degenerate cases and cyclic deduplication, and the raw square witnesses. Keep a reconstruction under a fresh experiment name if these inputs differ.
