# A44 · Binary occupancy of a synthetic trace

Status: Proof draft

The [A44 note](notes/occupancy.md) for [L67](../../../lemmas/analysis/L67-occupancy.md) describes how much trace area the interiors of approximating curves select. This exact model illustrates the difference between weak-* convergence and strong convergence, and the trace term in the limit of Green's formula.

**Scope.** The trace measure, desired density and Green data are synthetic. The checker makes no claim that a particular curve, form or sequence of domains realizes them. It does not construct geometric approximants.

Run from the lab directory with Python 3.10 or newer.

~~~sh
python3 -B occupancy.py examples/occupancy.json
python3 -B occupancy.py - --details < examples/occupancy.json
python3 -B -m unittest -v test_occupancy
~~~

## Input

Use a JSON file or `-` for standard input. Integers, decimals and quoted fractions are accepted. Rational outputs are strings.

The [A39 switching model](PRIMITIVES.md) supplies the following inputs.

* `mesh` lists strictly increasing times from 0 to the period $T>0$.
* `area` and `target` are arrays of $[t,\text{density}]$ pairs starting at time zero. Each rate holds until the next start or $T$. These give $d\mu=p\,dt$ and $d\nu=q\,dt$ respectively, with $0\le q\le p$. Thus $\rho=q/p$ on positive-mass pieces. Set $\rho=0$ where $p=0$.
* Optional `inner` gives a piecewise affine reference primitive as in A39. It cancels from the differences.

Additional inputs control the binary sequence and the observable.

* `subdivisions` lists increasing positive integers, default $1,2,4,8,16$. Each value $n$ splits every original mesh cell into $n$ equal time intervals.
* `pattern` selects `early`, `late` or the default `alternating`, which starts early. On each refined cell choose a prefix or suffix of exactly the requested $\mu$ mass, using the cuts from [primitives.py](primitives.py). The indicator of the chosen portions is $b_n$. The `--details` option records each half-open on-interval and the cumulative discrepancy at every breakpoint.
* `curl` gives a periodic piecewise affine function $g$ by $[t,g(t)]$ pairs, including equal values at $0,T$. It models $(Q_x-P_y)\circ\gamma$ for the form $P\,dx+Q\,dy$. The default is 1. The scalar `bulk` models the fixed interior integral of $Q_x-P_y$ and defaults to zero.

## Uniform interval error

Write $E(t)=\int_0^t (b_n-\rho)\,d\mu$. The checker integrates this function directly and compares the result with differences of the switched primitives in A39. Every refined mesh endpoint has $E=0$. On a cell of mass $M$, $|E|\le M/2$ by the switching estimate.

The field `prefix_error` gives $\max |E|$. For circular arcs the exact worst error is larger in general. Since $E(T)=E(0)$, the signed error of any forward arc from $u$ to $v$ is $E(v)-E(u)$ even when it wraps past zero. Thus `interval_error` is
$$
 D=\max E-\min E\le 2\max|E|\le\max_{\text{cells}} M.
$$
Piecewise affinity makes evaluation at the knots exact. The report gives a maximizing arc from a minimum to a maximum and marks whether it wraps. As $n$ increases without bound, the largest cell mass tends to zero. This implies weak-* convergence of $b_n$ to $\rho$ by approximation of integrable functions by linear combinations of interval indicators.

## Strong convergence and the Green limit

The outputs `l1` and `green` are computed by direct integration on each refinement. The independent target values are
$$
 L_* = 2\int \rho(1-\rho)\,d\mu,\qquad
 G_* = \mathrm{bulk} + \int g\,d\nu .
$$
For $L_n=\int |b_n-\rho|\,d\mu$ and $G_n=\mathrm{bulk}+\int g b_n\,d\mu$, the checker also verifies
$$
 L_n-L_* = 2\sum_t E(t)\,\Delta\rho(t),\qquad
 G_n-G_* = -\int E(t)g'(t)\,dt .
$$
The first follows from $|b-\rho|=b(1-2\rho)+\rho$ for binary $b$ and integration by parts across the step jumps. The second uses ordinary integration by parts. The fields `l1_error` and `green_error` are signed. Centering $E$ at the midpoint of its range gives the bounds $D\,\mathrm{Var}(\rho)$ and $D\,\mathrm{Var}(g)/2$, respectively. The variations include the jump at the period seam, whose contribution to the uncentered formulas is zero. Therefore $L_n\to L_*$ and strong convergence occurs exactly when $\rho$ is binary almost everywhere for $\mu$.

## Controls

In the [example](examples/occupancy.json) the exact interval error falls from $23/30$ at one subdivision to $1/48$ at 64. The Green limit is $-7769/5775$, while the limiting $L^1$ distance is $13/20$. Finite errors need not decrease at every refinement.

The [tests](test_occupancy.py) include the constant half-density on a unit interval. With even $n$ and alternating switches the interval error is $1/(2n)$ while the $L^1$ distance stays exactly $1/2$. Other controls cover a binary target, a zero-density plateau, an interval crossing the seam, independently integrated triangular test functions and domination failures.

Exit code 0 means the comparisons passed. Code 1 indicates a failed comparison or a target outside the domination bounds. Code 2 indicates malformed data or a file error.
