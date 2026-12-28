# L131 · The fourth corner outside

Status: Proof draft

Depends on: L104

## Statement

Redo the supported loop of L104 with $R$ strictly exterior. The total side count stays odd. Each signed count refined only by the boundary triangle labels $(a,c,g)$ is the negative of its interior counterpart. An exterior test using the two arc windings gives $S_E+D_E\equiv1\pmod2$.

The interior parities satisfy
$$
           S\equiv T+H,\qquad D\equiv J+K\pmod2.
$$
Here $T,J$ are exterior counts using just the boundary triangle. The corrections $H,K$ detect failures at interior contacts that are visible only when including the direction to $R$. Neither correction is determined by the comparison equations.

## Argument

Forget $R$ to deform the bare triangle problem to a circle. For the exterior transfer, use the maximum of the two signed distances and the limits of the arc windings from outside. The single-base angle lift used inside has a full-turn ambiguity in the exterior. The relative windings persist and provide further signed balances on the two mixed regions. Two formal tables obey these equations with identical exterior labels and opposite choices of the interior parity pair.

## Scope

This calculation does not prove $S=D$. The formal tables address the equations in this argument only. Neither is asserted to describe an actual square-free curve.

Retaining just the traversal order in the comparison and applying [L83](L83-orders.md) gives the [L213 barriers](../analysis/L213-completiongate.md) even without a graph patch. [L329](L329-triplegate.md) proves the constant-gap version and keeps the triples connected.

[Full proof, A108](../../experiments/square-peg/lab/notes/outside.md) · [Signed comparison checker](../../experiments/square-peg/lab/OUTSIDE.md)
