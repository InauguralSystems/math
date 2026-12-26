# L238 · The action derivative selects a genuine angle and its phase

Status: Proof draft

Depends on: L234, L235, L236, L237

## Statement

In the scale range of L236, at every differentiability point $r$ with $-C'(r)>0$, the limiting curve itself inscribes a rectangle with squared half-diagonal $r$ and angle $\beta=-C'(r)$. On any smooth or polygonal approximation, rectangles approach that scale and angle with alternating area tending to $-C(r)-r\beta$ modulo the enclosed area in normalized units. Near an angle missing at that phase the action can switch across the gap only finitely often.

## Argument

Split the moving transition into two independent tests for the two sides of an angle gap. The parameter covectors occur in just one test at a time. This makes a square of stalk maps exact, so membership in the image at a lower corner is equivalent to membership from each adjacent corner. The possible images over a fixed positive level gap lie in a uniformly finite set. The action is therefore a selection among finitely many functions, each with all its secant slopes on one side of the gap. A derivative in the gap is impossible.

## Scope

No continuous choice of vertices is obtained. At zero derivative a repeated pair remains possible. On approximants the squared half-diagonal is allowed to approach $r$. No boundary primitive is assumed on the limit.

[Proof and switching estimate, A209](../../experiments/square-peg/lab/notes/splitangle.md) · [Exact rectangles of sheaf maps](../../experiments/square-peg/lab/notes/rectglue.md) · [Stalk identification](../../experiments/square-peg/lab/notes/germ.md)
