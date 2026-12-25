# L60 · Squared boundary distances and harmonic conjugates

Status: Proof draft

Depends on: L58

## Statement

Let $F$ map the disk conformally onto a bounded Jordan domain whose boundary has area zero. Write $\gamma(\theta)=F(e^{i\theta})$. The boundary is Liouville regular if and only if
$$
 \sup_{\theta,\;0<h<H\le\delta}
 \left|\int_h^H \left(
 |\gamma(\theta-t)-\gamma(\theta)|^2-
 |\gamma(\theta+t)-\gamma(\theta)|^2\right)\frac{dt}{t}\right|
 \longrightarrow0
$$
as $\delta\downarrow0$. Equivalently the harmonic extension of $|\gamma-p|^2$ for any fixed point $p$ has a continuous harmonic conjugate up to the boundary.

## Argument

The signed radial integral of L58 for the centered area form differs from one quarter of the conjugate Poisson integral by a function continuous on the closed disk. Pairing the Taylor terms in opposite orders gives two error sums. The finite Dirichlet energy controls one by absolute convergence and the other by a uniform tail estimate. Comparing the conjugate Poisson kernel to a truncated cotangent kernel gives the stated test. The base point can be changed because the two coordinate functions already have continuous conjugates.

The proof also gives an equivalent uniform convergence test on radial integrals of Taylor polynomials, without requiring those polynomials to be injective.

## Scope

Failure forces signed imbalance over increasingly long ranges of logarithmic scale. The middle points may change, and an argument forcing a square from this imbalance is still needed.

[Full argument, A37](../../experiments/square-peg/lab/notes/conjugate.md) · [Coefficient test](../../experiments/square-peg/lab/CONJUGATE.md)
