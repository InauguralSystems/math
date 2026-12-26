# L163 · Three returns to the same open gap

Status: Proof draft

Depends on: L144, L157, L158, L162

## Statement

Assume square exclusion and odd $D$ in L104. After possible reflection choose a single open nonsupport gap $G$ from $A$ to $B$ with pocket $E$. In a positive square $V,S,Q,R$ take the pair $(h,j)$ of L157 at $R$, fixed and nonzero. Require $T=S,Q$ at $A$ when its label $m_S=h$ or $m_Q=h+j$ differs from $-1$, and at $B$ when the label differs from zero.

For each required target there is a square based at that endpoint $V$ with $R,T\in G$ and the remaining vertex strictly inside. There is also a square at some endpoint with **both** $S,Q\in G$ and $R\in E$, allowing a further reflection with exchanged pair. An endpoint requiring both targets already has this last return without exchanging the pair.

## Argument

Fill the pocket and lift at the moving pivot. A boundary target on the complementary arc in the wrong order cannot reach a support. Such classes have degree zero by moving the pivot to an endpoint. When the targets are required at opposite ends, a scalar degree on the triangle of two ordered clocks transfers the reading to the other adjacent pivot.

## Scope

These three returns are separate configurations. Failure of the tests rules out odd $D$ under square exclusion. The parity comparison of L104 remains open.

[Proof, A140](../../experiments/square-peg/lab/notes/gapreturn.md) · [Exact endpoint checker](../../experiments/square-peg/lab/GAPRETURN.md)
