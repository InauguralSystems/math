# L35 · Counting radial passages below a narrow winding burst

Status: Proof draft

Depends on: L34

## Statement

Use squared radius $r$ in units of $u$ with $4u$ below the original maximum. Let $H,K$ be the angular oscillations in turns between first hits of $1,1+d$ and $1+d,2+2d$ respectively. Use the return bound $C$ of L34 at original cutoff $u/2$. Let $Q$ count the maximum number of passages in either direction across $[0.65,0.85]$ with disjoint time interiors. Set $P=K+2(C+4)$, $L=\lceil C+2\rceil$ and $N=2Q+3$.

For a continuous path starting at zero and avoiding zero thereafter, if $0<d\le 0.01$ and $d(P+1)\le 0.001$, absence of squares implies
$$
 H\le 4C+P+2(C+1)+2(P+2NL+2).
$$

## Argument

If the inequality fails, the ordered equations of L34 supply $N$ inner times with alternating angular indices. For each odd $i\le N-2$, match time $i$ to time $i+2$ at another state until the former lies below the whole range of the latter. Each step costs at least $0.48$ turn of the common outer angle and moves the inner squared radius by at most $2d$. Starting at two different outer radii forces a full passage in the interval between the two minimum inner times. These intervals are disjoint, yielding $Q+1$ passages.

## Limitation and control

The bound can be weak for paths with many returns. The [sample](../../experiments/square-peg/lab/examples/crossings.json) passes this test while the finite L34 test is inconclusive. Adding a trip back across the inner band makes both inconclusive.

[Full argument, A12](../../experiments/square-peg/lab/notes/crossings.md) · [Checker and controls](../../experiments/square-peg/lab/RADIAL.md#counting-inner-passages)
