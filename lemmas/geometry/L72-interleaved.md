# L72 · Two interleaved spirals with opposite exits

Status: Proof draft

Depends on: L69

## Statement

There are compact simple arcs with both ends on a line that contain no square even after adding both exterior rays. In an arbitrarily small disk one can arrange a smooth portion of such an arc with arbitrarily large signed area after straight closure. A countable placement gives a square-free Jordan arc failing Liouville regularity at an interior point, even with a nonzero derivative there.

## Argument

Use the height $f(s)=\exp(-100e^s)$, follow the spiral with height $f(t)$ from $\pi$ to $2\pi N$, cross a short radial connector and return with height $f(t+2)$ to angle zero. The two-radian shift separates the largest radial height from the other three for a square of nearly unit circumradius. This contradicts equality of the sums of squared radii on the diagonals.

For tiny squares the leading pair on one arm would have to be far apart compared with the angular separation allowed by their nearly equal heights. Near the connector the two arms are graphs with strictly separated chord slopes. The two straight exits allow insertion at well separated scales along a line. Squares meeting multiple insertions would have unequal horizontal and vertical spans.

## Scope

The signed areas diverge on shrinking smooth portions of the returning arms. This is a local obstruction to a regularity argument for the square peg problem. The construction has two distinct endpoints.

[Full argument, A49](../../experiments/square-peg/lab/notes/interleaved.md) · [Exact placement checks](../../experiments/square-peg/lab/INTERLEAVED.md)
