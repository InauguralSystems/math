# L33 · Angular growth on square-free radial arms

Status: Proof draft

Depends on: L1, L24, L32

On an arm that meets each centered circle once, the absence of a square would limit the growth of the angular lift, even if that lift repeatedly changes direction.

## Statement

Write $z(0)=0$ and $z(u)=\sqrt u\exp(2\pi i f(u))$ for $0<u\le1$, with continuous $f$ in turns. If the arc contains no nondegenerate square, then
$$
 |f(u)|\le C_f\exp(C\sqrt{\log(1/u)})
$$
for sufficiently small $u$. In particular $|f(u)|=O(u^{-b})$ for every $b>0$. A Jordan curve formed by finite cyclic concatenation of these radial arms and Liouville regular arcs would therefore inscribe a square.

[L230](L230-laggedradial.md) sharpens this to $|f(u)|=O_f((1+\log(1/u))^{5/2})$ and bounds the centered primitive. It replaces the block iteration below while retaining the oscillation comparison and L32. [L231](L231-logbarrier.md) shows why those scalar estimates stop there. [L232](L232-radiallimits.md) uses the three angular equations to sharpen both bounds to little-o.

## Argument

Fix a small $u$, scale squared radii by $1/u$ and put $R=1/u$. Write $\omega$ for oscillation of $f(u\,\cdot)$. For disjoint ordered intervals $I<J$ with $T=J+J-I\subset[1,R]$ and $|J|^2<\min I\min T$, the completion and angle comparison of L1 and L24 give
$$
 \omega(T)\ge\min(\omega(I),\omega(J))-4 .
$$
Otherwise the three angle ranges permit simultaneous matching by Poincaré–Miranda with fourth squared radius $a+b-x$, for $a,b\in J$ and $x\in I$.

L32 bounds the oscillation on $[1,1.005]$ by four times that on $[1.01,3]$ plus 18. To bound the smaller oscillation, partition each interval at width at most $2^{-16n}$ with $n=\lceil\sqrt{\log_2 R}\rceil$ and select pieces of greatest oscillation. Hold the first piece fixed for each block of $n$ comparisons, replacing the second by the output each time. Start the next block with the last two intervals. The width and gap estimates in A10 §3 ensure arrival in $[R/4,R]$ in at most $2n^2$ steps. This costs at most $8n^2$ turns after subdivision. The final oscillation is bounded by that on a fixed compact outer band. Summing over successive scales gives the growth estimate.

## Scope

In ordinary radius $r$, $f(r^2)=O(1/r)$ suffices for convergence of the radial area primitive by integration by parts. The full argument explains the smooth approximations, cites Jandhyala for the radial calculation and applies Asano–Ike on concatenation and inscribed rectangles. [Interval controls](../../experiments/square-peg/lab/RADIAL.md) test finite steps. A single-valued angular lift as a function of squared radius is required here.

[Full argument and scope, A10](../../experiments/square-peg/lab/notes/radial.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
