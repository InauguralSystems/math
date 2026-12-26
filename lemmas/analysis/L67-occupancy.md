# L67 · Trace area and limits of closed integrals

Status: Proof draft

Depends on: L61, L62

## Statement

Suppose smooth positive Jordan approximations converge uniformly to a positive Jordan traversal $\gamma$. If their normalized primitives converge to the L62 primitive indexed by $\nu$, their interior indicators restricted to the trace converge weak-star to $d\nu/d\mu$ in $L^\infty(\mu)$, where $\mu$ is trace area in parameter coordinates. The convergence is strong in $L^1(\mu)$ precisely when the density is binary almost everywhere.

Even without regularity, convergence of the closed integrals for all $C^1$ forms is equivalent to weak-star convergence of these indicators. Every measurable density between zero and one is possible. Green's formula integrates the curl over the ordinary interior plus the fraction of trace area selected by this density.

## Argument

Close the two approximate complementary arcs along the same interior crosscut. Away from the joins their winding sum is unchanged. On each open boundary arc only its own closed approximation can contribute in the limit. The L62 increment formula determines the resulting trace mass.

For general Jordan curves deform the unit circle slightly inward or outward on selected intervals in Schoenflies coordinates. Smooth approximation and a finite mesh realize every density.

## Scope

Closed integrals can converge even when the running primitives have unbounded oscillations. With equicontinuity the trace density determines uniform convergence.

[Full argument, A44](../../experiments/square-peg/lab/notes/occupancy.md) · [Binary approximations](../../experiments/square-peg/lab/OCCUPANCY.md)
