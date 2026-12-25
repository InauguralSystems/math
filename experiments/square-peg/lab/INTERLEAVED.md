# Interleaved spiral placements

Status: Proof draft

[A49](notes/interleaved.md) · [L72](../../../lemmas/geometry/L72-interleaved.md)

The [checker](interleaved.py) verifies numerical inequalities in the square exclusion argument, tests whether a finite set of placements can interact, and computes turn counts to meet signed area targets. It works with exact rational bounds. It never samples the rapidly shrinking heights of the spirals.

```sh
python3 -B interleaved.py examples/interleaved.json
python3 -B interleaved.py - < examples/interleaved.json
python3 -B -m unittest -v test_interleaved
```

## Input

Give a nonempty list `modules`. The optional `status` is `Proof draft`. For each module give a real `center` $p$ on the horizontal axis and a positive `scale` $\lambda$. Use integers, decimals or quoted fractions. Include at least one of these fields.

* `turns` is a positive JSON integer $N$.
* `target_over_pi` is a positive rational target $q$ for the magnitude of the signed area of the complete $V$ spiral closed by its chord, in units of $\pi$. With no prescribed turn count the program takes $N=\lceil q/\lambda^2\rceil$. Otherwise it checks the supplied count.

The [example](examples/interleaved.json) uses the first four placements in A49 §6. The fourth scale is $1/1600$ and the target $4\pi$ gives $10{,}240{,}000$ turns. The interior witness, obtained by trimming one full turn from each end of $V$, gives a lower bound of $\pi(N-2)\lambda^2$ for $N\ge3$. The interval for a complete turn has both endpoints on the horizontal axis. No assumption of a uniformly accurate numerical drawing is needed.

## Fixed spiral and constants

For each placement use $f(s)=\exp(-100e^s)$ and $T=2\pi N$. In coordinates centered at $p$ and divided by $\lambda$, the incoming spiral has radius $1+f(t)$ for $\pi\le t\le T$. The outgoing one has radius $1+f(t+2)$, traversed from $T$ to $0$. A radial segment joins their inner ends. Replace the straight interval from $p-\lambda(1+f(\pi))$ to $p+\lambda(1+f(2))$ by this arc. The formula and clock shift are fixed.

The constants report uses $3.14<\pi<22/7$ and partial sums of the exponential series at nonnegative rational arguments. The fourth-degree sums at $2$ and $1.9$ give the initial height and sixth-power estimates in A49. The tenth-degree sum at $6.28$ bounds $L=100e^T$ below by $50000$. With $k=e^{-L}$,

$$
 Lk^{.98}\le \frac{6}{.98^3L^2}\le \frac3{1176490000}.
$$

This controls the terminal derivatives without evaluating $k$. For the remaining size and angle margins the code uses the coarser bound $h<10^{-6}$ following from $h\le3f(2)<3\cdot10^{-100}$. For instance $6h^{1.4}<2h$ is checked through $3^5 h^2<1$, and the large-square clock gap exceeds $2-11/7-.01=293/700$. These arithmetic checks support the proof draft. They do not replace its geometric case analysis.

## Several placements

The program uses the enclosing disk of radius $r_i=1.01\lambda_i$ about each center $p_i$. For every pair it checks the strict margin

$$
 |p_i-p_j|-r_i-r_j-2\max(r_i,r_j)>0.
$$

Indeed if a square met multiple modules, choose a largest-radius one among those met and any other. Their horizontal separation exceeds the vertical span available from all the chosen modules and the remaining straight portions. A square has equal horizontal and vertical spans. With just one module the straight portions are contained in its two exterior rays, handled by A49. The output `worst_pair` gives the smallest margin and zero-based indices, or `null` for one placement.

Exit 0 indicates that the inequalities and targets pass. Exit 1 is inconclusive. The field `square_free_with_straight_parts` is independent of `targets_met`. A failed spacing test does not assert a square. Exit 2 indicates a file or input error. Rational outputs are strings.

This is a finite placement test. The interior accumulation point and failure of Liouville regularity are proved separately in [A49 §6](notes/interleaved.md). Straight chords used for area measurements are excluded from the replacement arc.
