# L156 · Making the observer a fourth boundary point

Status: Proof draft

Depends on: L104, L134

## Statement

Assume a Jordan curve has no inscribed square in any order. There is a connected family of proper right trapezoids with all four vertices on the curve. In positive orthonormal coordinates they are
$$
     P=(0,0),\quad S=(s,0),\quad Q=(s,s),\quad T=(0,t),
     \qquad 0<t<s,
$$
with $(0,s)$ strictly exterior. In one fixed traversal direction $Q$ occurs between $P$ and $T$ and the forward gap $PT$ takes every value in $(0,1)$. The cyclic order of all four points is fixed.

In particular every sufficiently small positive side length $s$ occurs. The angle at $Q$ in the ordered triple $P,Q,T$ is strictly less than $45^\circ$.

## Argument

Send the interior observer of L134 continuously to the boundary point $T$ prescribed relative to $P$. The gap keeps $T$ away from $P$, and the other endpoint loss would give an inscribed square. The observer count transfers to the trapezoids with fixed pole labels. The odd sum of L104 and compact continuation give the family. Independently, stretching the prescribed side recovers the total signed count.

## Scope

The two signed tables force cancellation for the strictly interior cases, separately by the angle pair at $P$. The ray test in A133 §5 would suffice for a square. Finding suitable loops in general is open.

[Proof and orientation check, A133](../../experiments/square-peg/lab/notes/clocktrap.md) · [Trapezoid checker](../../experiments/square-peg/lab/CLOCKTRAP.md)
