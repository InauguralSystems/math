# L350 · Four matched coils and the turns available at their exits

Status: Proof draft

Depends on: L72, L247, L330, L334, L336, L340

## Statement

Put four rounded L72 modules in disjoint slots near the corners
$X,Y,Z,W$ of a square in counterclockwise order. Use the small
displacement, radius and rounding bounds of A321 §7. If $Y,Z$
each have at least four more turns than $X$, the original four
slots contain a square. This works for either handedness at
each corner.

Equal turn counts admit a different outcome. There are four
**separate** square-free slots with square-free straight model
segments for which shortening the smallest coil $W$ in
either of the two radial gaps of A321 §4 creates squares.
This persists if $X$ is shortened independently as well.
They occur throughout the indicated range of cap angles, with
two arbitrarily deep old corners. They can pass the joint test
with unbounded alternating primitive sums under the local
normalizations of §5.

## Argument

With extra turns, follow $X$ through both straight exits.
There are continuous choices on the two longer coils near
the translation and rotation solutions of the square equations.
The two resulting paths for the missing corner differ in
direction by about a quarter turn at the exits. One has its
ends on opposite sides of the $W$ arc and must cross it.

For equal counts, tilt the $X,Z$ slots in opposite directions
and balance the sums of squared radii across the diagonals.
The radial heights then exclude every original square, including
those using end joins. A completion can nevertheless follow a
gap in $W$ for many laps. Adjust the two additional lap counts
at $Y,Z$ to tune area and turn with the same integer.

## Scope

The second construction tests the four slots alone. Extending
their straight exits as in A321 §6 already gives a square.
A cut based on turn count can also avoid splitting this group.
For connected tips satisfying L354, [L359](L359-nomatchedgroups.md)
excludes this kind of match using the surrounding arms.

[Matched slots, radial gaps and the crossing argument, A321](../../experiments/square-peg/lab/notes/matchedcaps.md)
