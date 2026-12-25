# L137 · Recovering a boundary degree from area

Status: Proof draft

Depends on: none

## Statement

On a positive Jordan curve prescribe a side $X,Y$ and compute the remaining vertices $P,R$ in that order. Alternatively prescribe a diagonal $X,Y$ in the order $X,P,Y,R$. Let $B,G$ be rectangles. Suppose no boundary pair produces $P\in\overline B$ and $R\in\partial G$. Let $d$ be the signed degree over $B$ of the first completion restricted to $R\in G$.

The product $d|B|$ equals the integral over $\partial B\times\partial G$ of
$$
    \mathbf1_\Omega(X)\mathbf1_\Omega(Y)\ n_B(P)^t L n_G(R).
$$
Here $X,Y$ are computed back from $P,R$, $\Omega$ is the interior and the normals point out. For a side $L=I+J$ with $J$ positive quarter-turn. For a diagonal $L=-I/2$. Either interior indicator may independently use the closed disk.

## Argument

Green's formula applied in each boundary variable transfers the signed area of one projection to a mixed derivative on the product of the interiors. Smooth approximation and separation give the degree identity even when the boundary has positive area. A logarithmic test recovers the area of overlap of the domain with every translate. The same calculation applies at a point partway along a completed side.

## Scope

There is no square-peg input. Without separation the two integrals on polygons still agree but need not be integer multiples of the area. The formula does not supply a uniform separation scale.

[Full proof, A114](../../experiments/square-peg/lab/notes/twogreen.md) · [Rational rectangle test](../../experiments/square-peg/lab/TWOGREEN.md)
