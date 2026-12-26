# L82 · A square from tests on outer annuli

Status: Proof draft

Depends on: L75, L77, L79

## Statement

Cover a positive Jordan traversal by interiors of proper subarcs. For each subarc choose a disk with both ends on its circle and all intervening points strictly inside. Split the arc at any point within $(\sqrt2-1)$ times the radius from the center. On each branch read from that split toward its endpoint, retaining every point at or beyond this smaller radius.

Suppose retained radii are nondecreasing on each branch, and at the disk center each endpoint makes an angle of at least $90^\circ$ with every retained point on the opposite branch. Then there is a distinguished square in positive traversal order. For any finite such cover take the smallest circular separation $\tau$ of distinct endpoint times. Some such square has side at least $1/\sqrt2$ times the least chord length at time separations of at least $\tau$.

## Argument

On each forward interval in a window sharing one of its endpoints, the inequalities rule out the far passage of L79. In the incoming case that passage would put the center strictly inside the hull of the retained branch. The windows define a winding-one loop of such intervals with gaps in $[\tau,1-\tau]$. If every distinguished square were shorter in parameter than required, the mixed degree would force a far passage on this loop.

## Scope

The order and angle tests leave the open central disk unrestricted. Alternative tests in the proof permit radial backtracking in the annulus. The cover assumption is unproved in general.

[Full argument, A59](../../experiments/square-peg/lab/notes/shells.md) · [Exact window and size checks](../../experiments/square-peg/lab/SHELLS.md)
