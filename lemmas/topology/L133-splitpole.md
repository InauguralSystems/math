# L133 · Reading both parities from the exterior diagonal

Status: Proof draft

Depends on: L104, L131

## Statement

On the L104 diagonal loop keep $U,P,Q$ on the curve and $R$ strictly outside. Let $h,j$ be the windings about $R$ of the forward arcs $UP,PQ$ closed by straight returns. Count entries of $P$ into the interior positively. If the diagonal loop encounters no inscribed square, the signed L104 diagonal count satisfies
$$
       D=y_E[(h,j)\ne(0,0)]=-y_E[h=j=0].
$$
In particular for a curve without an inscribed square in any order,
$$
         S\equiv1+y_E[h=j=0],\qquad D\equiv y_E[h=j=0]\pmod2.
$$

## Argument

Keep $P$ in the closed interior and $R$ in the closed exterior. The two successive angle defects about $R$ toward $U,P,Q$ extend over this whole closed region. On the $P$ face they are $h,j$. On the $R$ face interchange $U,Q$ and $P,R$. The two defects vanish together precisely when the new right vertex passes the L104 test. The minimum of the signed distance of $P$ and the negative signed distance of $R$ balances the crossings separately on every pair of labels. Transposing the loop shifts it by three legs. The maximum of the two distances gives twice the signed exterior total, hence that total is zero.

## Scope

L131's correction $K$ is exactly $y_E[h=-j\ne0]$. This extra comparison excludes its second formal table without the gap bounds of L132. Both parity alternatives still satisfy the enlarged equations with different exterior tables. The independent equality $S\equiv D$ remains open.

[Full proof, A110](../../experiments/square-peg/lab/notes/splitpole.md) · [Exact comparison](../../experiments/square-peg/lab/SPLITPOLE.md)
