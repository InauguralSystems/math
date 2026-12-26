# L165 · Two lines through the missing corner

Status: Proof draft

Depends on: L144, L157, L163

## Statement

Assume square exclusion and odd $D$ of L104. Up to reflection there is a positive square $V,S,Q,R$ with $V$ a hull chord endpoint, $S,Q$ on the corresponding open gap, and $R$ in the open exterior pocket. For $C=V$ or $C=Q$, one subarc of the gap has nonzero signed crossings of both $0<t<1$ and $t>1$ on $C+t(R-C)$. The open segment $CR$ enters the original interior.

## Argument

Compute a crossing of the segment by lifting in the closed pocket. Positive traversal there reverses the gap. At the initial endpoint in positive order with zero defect at $S$, the two near counts on opposite subarcs from $S$ are $1+h$ and $h$. Tracking the order and triangle defects through L163 gives the second line when the first reading vanishes in the exceptional case. The far counts follow by lifting on the gap about $R$.

## Scope

This forces five boundary points, four in one open gap. The line that returns can be the one through the unsupported corner. The general comparison in L104 remains open.

[Proof and exact example, A142](../../experiments/square-peg/lab/notes/legcross.md) · [Signed line crossings](../../experiments/square-peg/lab/LEGCROSS.md)
