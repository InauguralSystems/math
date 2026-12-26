# L158 · Including both ends of the hull chord

Status: Proof draft

Depends on: L157

## Statement

Under square exclusion and odd $D$ in L104, the single pocket of L157 works at **both endpoints** of its hull chord, with a uniform positive lower bound on side lengths over the entire complementary closed arc. At every support point $V$ the convex hull contains a square with that vertex and three strictly interior vertices, one strictly in the convex hull of the gap. In particular a containing right angle based at any curve point excludes odd $D$ under square exclusion.

In coordinates with the hull above the horizontal chord, choose the orientation as in L157. The gap must project strictly past the left endpoint. At the right endpoint the convex hull of the gap must contain at least two of the other three vertices in its interior. For the three-boundary-point prescription every ray from the exterior corner must meet the curve there.

## Argument

Near either endpoint there are cuts of the pocket having a locally empty quadrant at every point, with a fixed neighborhood for all cuts. Use a vertical cut at a height minimum, or a bent cut when the local disk stays on the other side. For a bent cut chosen at maximal height, take the maximizer nearest the chord in horizontal projection, rightmost at the left end and leftmost at the right end. This keeps the outgoing horizontal segment clear even at a tied height. A bad pole cannot lie on sufficiently small cuts, by the angle test in the collapsed and noncollapsed limits. Keep the middle chamber for the degree of L157 and continue the fixed vertex to the endpoints. A signed crossing argument gives the second convex restriction.

## Scope

These are necessary conditions for odd $D$. Excluding that contribution alone leaves the good side parity unresolved.

[Proof and endpoint geometry, A135](../../experiments/square-peg/lab/notes/lid.md) · [Exact strict inequalities](../../experiments/square-peg/lab/LID.md)
