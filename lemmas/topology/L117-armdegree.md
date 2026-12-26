# L117 · Counting right angles on each arm separately

Status: Proof draft

Depends on: L112, L113, L116

## Statement

Let a Jordan curve have two distinct marked points. In each completion of their chord as a square side, at least one added corner must lie outside the closed Jordan disk. At each mark require that one initial arm have its forward secants in a closed $45^\circ$ interval. Require a short exterior ray opposite the bisector, allowing a tilt strictly less than $22.5^\circ$. The ray condition is automatic at support points.

At a mark $A$ consider boundary points $U,Q$ other than $A$ with $U=A+i(Q-A)$ and $U+Q-A$ strictly inside. If no such pair lies on the same open arm between the marks, the curve inscribes a square. It also suffices for the four same-arm degrees to be defined and have even sum.

## Argument

The local graph argument of L116 gives short paths around the two collisions avoiding simultaneous interior completions. On the remaining parts of an exchange use different positive coordinate rays for the two moving endpoints. One cross term occurs twice with the same sign. The other never occurs. Under the square-free hypothesis the same-arm degrees therefore sum to an odd integer by L112.

## Scope

A separate sufficient test uses any finite cycle of marks with only one direction of each incident side to check. In particular a curve between parallel supports can cross the line through their marked points repeatedly in a central strip. Finding suitable marks on an arbitrary curve remains open.

[Signed formula and strip test, A94](../../experiments/square-peg/lab/notes/armdegree.md) · [Exact checker](../../experiments/square-peg/lab/ARMDEGREE.md)
