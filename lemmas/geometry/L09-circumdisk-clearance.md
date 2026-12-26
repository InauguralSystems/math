# L9 · Circumdisk clearance

Status: Elementary

Depends on: none

An observer away from the boundary turns disk coverage into a lower bound on square size.

## Statement and proof

Let $O$ be off a compact curve $\Gamma$ with $d_O=\operatorname{dist}(O,\Gamma)>0$. Suppose the four square vertices lie on $\Gamma$. For opposite vertices $A,C$, center $M$ and circumradius $r$, expanding the product gives

$$
(A-O)\cdot(C-O)=|M-O|^2-r^2.
$$

A nonpositive reading means $z=|M-O|\le r$. Some radius to a vertex makes an angle at most $\pi/4$ with $O-M$ when $z>0$. That vertex has squared distance at most $r^2+z^2-\sqrt2rz\le r^2$ from $O$, also true when $z=0$. Thus $r\ge d_O$ and the side is at least $\sqrt2d_O$.

## Controls and sources

Equality occurs for a circle observed at its center. Even the center of a largest inscribed disk of a Jordan domain can miss every square circumdisk. The [tent family](../../experiments/square-peg/observer/family.md) and [exact polygon check](../../experiments/square-peg/observer/tent.py) test this failure. The [observer argument](../../experiments/square-peg/observer/parity.md) needs a separate coverage criterion.

[L192](../analysis/L192-hub.md) gives a stronger obstruction to an unconditional size estimate. The largest side remains bounded while the clearance of an interior observer tends to infinity.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
