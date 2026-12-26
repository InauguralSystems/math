# L230 · A power of the logarithm for square-free radial arms

Status: Proof draft

Depends on: L32, L33

## Statement

On the square-free radial arm of L33, with squared radius $u$ and continuous angle lift $f$ in turns, the angular oscillation on $[u,1.005u]$ is $O_f((1+\log(1/u))^{3/2})$. Therefore $|f(u)|=O_f((1+\log(1/u))^{5/2})$. The centered area primitive starting at zero is $O_f(u(1+\log(1/u))^{3/2})$.

## Argument

In the outward iteration $J_{k+1}=2J_k-I_k$, take $I_k$ from about $\log_2 N$ steps earlier after the initial steps, where $N$ is a logarithmic bound on the total step count. This keeps the accumulated relative width bounded with just $O(\sqrt N)$ starting pieces. Every step loses at most four turns in guaranteed oscillation. L32 then controls the inner band.

## Scope

This sharpens the growth rate in L33. The proof still uses a single-valued angular lift in squared radius. The finite interval estimate also applies to first-hit oscillations with their appropriate losses.

[Proof and explicit interval constants, A201](../../experiments/square-peg/lab/notes/laggedradial.md)
