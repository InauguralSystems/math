# L32 · An isolated burst of winding on a radial arm

Status: Proof draft

Depends on: L1

A sufficiently large angular excursion in a thin band forces a square even if the outer part of the arm winds many times.

## Statement

Take a continuous lift $f:(0,2+2d]\to\mathbb R$ in turns with $0<d\le1/100$. Parametrize the arc by squared radius, $z(u)=\sqrt u\exp(2\pi i f(u))$ for $u>0$ and $z(0)=0$. Write
$$
 H=\operatorname{osc}_{[1,1+d]}f,\qquad
 K=\operatorname{osc}_{[1+d,2+2d]}f.
$$
If $H\ge4K+18$ then the arc contains a nondegenerate square.

## Proof sketch

Assume no square. Moving inward, choose the first lift two turns outside the outer range. Reflect if necessary so the exit is at the upper end. The remaining middle passage accommodates $2N$ ordered angular targets, where $N=\lfloor K\rfloor+4$. Pair the targets, alternating the two labels in L1's diagonal completion. An inward field on the ordered simplex gives a connected set of partial angular solutions spanning the common outer radius parameter.

The missing scalar equation has a fixed sign for each pair on this set, determined when the inner point is zero. On the restricted set where the inner squared radii are at least $1/2$, the angular differences are therefore confined to half-turn intervals with alternating integer and half-integer starting indices. Comparing pairs at a matched inner radius makes the allowances telescope against a decreasing inner squared radius. The outer radius need not be monotone. A downward change of index would cost less than two turns before the outer band is reached, contradicting the chosen exit. Thus adjacent indices increase by at least half a turn. Comparing the first and last pair twice inside the outer band would then use more than $K$ turns.

## Control and limitation

The [finite example](../../experiments/square-peg/lab/examples/burst.json) has $H=418$, $K=100$ and meets equality. The proof uses the continuation all the way to zero. It does not give a size bound for an observed segment that omits the inner part.

[Full argument and scope, A9](../../experiments/square-peg/lab/notes/recurrence.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
