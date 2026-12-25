# L119 · One arc for all three bad vertices

Status: Proof draft

Depends on: L101, L104, L118

## Statement

Assume a Jordan curve has no inscribed square. Mark a closed set containing all supports, with an open cone wider than $45^\circ$ missing the closed disk at every mark. For any bad vertex in L104, its opposite count prescribes the **other two** boundary corners. Across all three choices of the bad vertex, at most one complementary arc can carry any nonzero opposite count, even on isolated refinements.

On each arc the three opposite counts sum to zero modulo two. Thus odd $D$ requires one odd acute-vertex count in that same arc.

## Argument

A nonzero incident count supplies a nonzero degree at each fixed clock strictly outside the closed arc. Moving two contacts inward in disk coordinates preserves this degree on compact clock intervals. The resulting squares give a path with three corners inside. At the remaining corner this tests all six ratios in L101.

A second contributing arc would have to touch the first. Cutting the prescribed arc short near the shared endpoint forces every nearby point on its side to be bad in a shrinking contact. Applying this on both sides contradicts the local cone argument of L118. The parity sum follows by pairing the incident counts for each side and for the diagonal.

## Scope

The width condition is strict for the common conclusion. L118 still applies at exactly $45^\circ$ for the right vertex alone. Neither conclusion supplies the missing equality in L104.

[Argument, A96](../../experiments/square-peg/lab/notes/threeinside.md) · [Exact path test](../../experiments/square-peg/lab/THREEINSIDE.md)
