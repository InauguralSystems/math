# L210 · Near-squares with large signed areas on the original trace

Status: Proof draft

Depends on: L51, L61, L209

## Statement

A square-free Jordan curve would have shrinking relative near-squares on its own trace with three large signed chord areas at one vertex or four large signed chord areas along the sides. On those same pairs, chord intersection counts and intrinsic distances in both complementary domains must diverge.

## Argument

Apply L209 to the inside contours of a separated disk net. Packing bounds the number of intersections with a side of a square, so a large short-arc area forces its side to dominate the disk radius. L51 transfers all six signed areas to the original trace. Small differences of the four primitive values cannot connect the corners or match opposite sides. L61 supplies the intrinsic distance bounds.

## Scope

The four points on the original trace need only approximate a square. The common phase uses the approximating contour's area as its period. Ruling out both patterns on arbitrary curves remains open.

[Proof and estimates, A181](../../experiments/square-peg/lab/notes/chordphase.md) · [Exact polygon checker](../../experiments/square-peg/lab/CHORDPHASE.md)
