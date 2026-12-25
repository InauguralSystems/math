# L144 · Stromquist’s theorem at the two ends

Status: Proof draft

Depends on: L104

## Statement

For a locally monotone Jordan curve, use a forward side gap $1-h$ for the good side count $S$ of L104 and a forward diagonal gap $h$ for the bad diagonal count $D$. For every sufficiently small positive $h$ there are no selected contacts on either loop.

## Argument

In the side test both endpoint lifts are principal. The two complementary windings are therefore one. In the hull of the short arc the boundary target lies in the closed hull by an inward limit, and the strictly interior target lies strictly inside the hull. The two targets span the whole projected width of a graph arc, which is impossible.

In the diagonal test the graph is traversed to the right with interior above. The three rays at the tested vertex lie in a geometric right angle whose middle ray points upwards. The local disk misses the downward cut there, so the real lift stays in that right angle.

Under square exclusion move the two loops independently to L104’s support loop. The two zero counts contradict its odd total.

## Scope

This is a calibration against Stromquist’s known theorem. It requires no local Lipschitz bound. The general equality $S=D$ remains open.

[Proof and local obstructions, A121](../../experiments/square-peg/lab/notes/graphends.md) · [Exact interval and contact checks](../../experiments/square-peg/lab/GRAPHENDS.md)
