# L195 · A shrinking square with divergent hyperbolic separation

Status: Proof draft

Depends on: L191

## Statement

For $W=4-\operatorname{Log}(1-z)$ take the conformal map
$$
 f(z)=W^{-1/4}\exp(-i\sqrt W/2),\qquad f(1)=0.
$$
Its closed-disk extension is injective. Write $d=e^{4-S^2}/S$ and $r=1-d$. For each pair of positive integers $k,l$ and all sufficiently large $S$ there is a continuous positive cyclic square family on $f(r\mathbb S^1)$. Its side satisfies
$$
 s\sim\frac{\pi\sqrt{64k^2+(8l-1)^2}}{4S^{3/2}}.
$$
The smallest source gap $m$ in turns tends to zero, yet $H=2r\sin(\pi m)/(1-r^2)$ tends to infinity. The interior base point $f(0)$ and the choice of family $(k,l)$ stay fixed as $S$ increases.

## Argument

Separate turns in the square-root coordinate and impose the source circle equation exactly. In a frame scaled by $4S^{3/2}$ the leading square equations determine three relative coordinates. Dividing the remaining radial equation by $1/S$ leaves a smooth scalar equation with a nonzero derivative. The implicit function theorem gives one local family for each pair of indices. The shortest source chord tends to zero exponentially more slowly than $d$.

## Scope

The lift at one corner changes by $2\pi l+\pi/4$ between two successive targets. These shrinking squares fail the four-good-corner requirement of [L175](../topology/L175-fourgood.md). The same curve has persistent squares including an all-good example. This tests a proposed survival criterion for ordinary cyclic squares and leaves the all-good version open.

[Full proof and interval checks](../../experiments/square-peg/conformal/crowded/README.md) · [L41 endpoint](L196-quartermodulus.md)
