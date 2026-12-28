# L134 · Exterior sides through every interior point

Status: Proof draft

Depends on: L104, L131

## Statement

Assume a Jordan curve has no inscribed square in any order. Fix any interior point $O$. Count squares $U,P,Q,R$ in geometric counterclockwise order with $U,P,Q$ on the curve, $R$ strictly outside and $O$ on the open side $UR$. Use mod-two degree with three free boundary parameters for $U,P,Q$ and one fraction along $UR$.

At $R$ test whether the lifted directions to $U,P,Q$ fit in an interval of length less than $\pi$. At $U$ test the directions to $P,Q,O$ in the same way. Take both argument lifts on the closed interior with the base removed.

The degrees with both, exactly one and neither test passing are respectively $S,D,0$ from L104. For one fixed tuple of four angle readings the selected sides cover the whole open interior.

## Argument

On an interior contact deform the forward boundary arc of a prescribed side to its chord. The long-gap face winds once about $O$, converting the gap degree to incidence through $O$. The lifted direction to $O$ may differ from that of the opposite endpoint of this segment by full turns. Each nonzero turn has degree zero by moving $O$ toward an extreme point away from the nonsupported base.

Keep the next side on the curve and transfer the observer incidence across the region where the other two corners lie on opposite sides of the curve. The four readings persist. L104 identifies the two passing classes and gives odd total degree.

## Scope

The conclusion gives a geometric constraint on either parity case. It leaves the independent comparison $S=D$ modulo two open. It is separate from the prescribed diagonal comparison of L133.

[Full proof, A111](../../experiments/square-peg/lab/notes/sight.md) · [Exact observer test](../../experiments/square-peg/lab/SIGHT.md)
