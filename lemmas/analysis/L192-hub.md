# L192 · No uniform fraction of the conformal radius

Status: Proof draft

Depends on: L1, L2, L5

## Statement

Let $f$ map the unit disk conformally onto a bounded Jordan domain and let $M_f(r)$ be the largest square side on $f(r\mathbb S^1)$, with zero allowed. No universal $c>0$ gives
$$
              M_f(r)\ge c\sqrt{2}\,r|f'(0)|
$$
on every level. Even if the inequality need only hold arbitrarily close to the boundary for each map, no such constant works.

## Argument

For each integer $m\ge135$, Olli Paloviita's [16-gon](https://github.com/ollipal/small-inscribed-squares/tree/e8e9a04dcba9a978d3e21f02bdb0f468d1412f54) contains a disk of radius $2m$ but has exactly seven inscribed squares. The largest side is $L=\sqrt{3988088116}/1551$ for every such $m$. An independent integer certificate uses L1 and finite differences of determinants to verify the full tail.

Center the Riemann map $f_m$ at that disk's center. Schwarz's lemma on the inverse gives $|f_m'(0)|\ge2m$. Uniform boundary convergence and L2 bound the upper limit of $M_{f_m}(r)$ by $L$. The maximizing square has a simple interior root in its four edge parameters. Its local degree persists by L5, giving the matching lower limit. Thus
$$
 \lim_{r\uparrow1} \frac{M_{f_m}(r)}{\sqrt2\, r |f_m'(0)|}
 =\frac{L}{\sqrt2\, |f_m'(0)|}\le\frac{L}{2\sqrt2\,m}.
$$

## Scope

The violating inner levels are analytic Jordan curves. Each fixed polygon has a positive limiting ratio. The family leaves open a bound depending on a single fixed curve. [L9](../geometry/L09-circumdisk-clearance.md) assumes a square circumdisk covering the observer, which fails at these centers. The moment identity of [L191](L191-sizelaw.md) allows a different maximum for each curve.

[Proof and source](../../experiments/square-peg/conformal/hub/README.md) · [Exact certificate](../../experiments/square-peg/conformal/hub/verify_hub.py) · [Independent regression checks](../../experiments/square-peg/conformal/hub/test_hub.py)
