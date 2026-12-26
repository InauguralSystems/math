# L306 · A convex formula and a missed square at every minimum

Status: Proof draft

Depends on: L296, L298, L300, L301, L305

## Statement

For a planar convex body $K$ a choice of L298 charts gives $B(s)=\max_{|e|=1}|K\cap(K-se)|$. On a rectangle of sides $1,a$ with $1<a\le109/100$, the only square side is $1$, while every global minimizer of $B(s)+s^2/2$ lies strictly below $1$. Thus L305's simultaneous deaths really occur.

## Argument

For smooth strictly convex curves the two real sheets at a regular displacement differ by precisely the overlap area. Restriction to one angle realizes that gap and angular spectrality bounds the lifetime from above. Use uniformly convergent polar area charts through smooth convex approximations. For the rectangle compare the value at four fifths to a diagonal lower bound at every side at least one.

## Scope

This rules out an unconditional rank-one bound at minima. The example has squares away from the minimizing lengths.

[Proof, A277](../../experiments/square-peg/lab/notes/sideconvex.md)
