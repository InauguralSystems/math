# L56 · Thin nested convex bodies without a common axis

Status: Proof draft

Depends on: L55

## Statement

Let $K_t$ be an increasing Hausdorff-continuous family of compact convex sets starting at a point, with nonempty interior for every $t>0$. Write $D(t)$ for the diameter and $B(t)$ for the minimum width between parallel supports. If $D(t)\ge10^9 B(t)$ throughout, a Jordan arc $z(t)\in\partial K_t$ either contains a square or is Liouville regular. Jordan curves formed by finitely concatenating these arcs and regular pieces therefore inscribe squares.

A consequence for an arc alone uses a tangent line at its start and a supporting line through each current point for the entire preceding path. Its growing convex hulls supply the family near the start.\n\n## Argument

Partition a width band at diameter doublings. In a frame along an initial diameter, two triangles bound the vertical span. Apply the grids of L55 to the upper and lower profiles separately. On each resulting piece join the midpoints of two sections near the ends. Two angular turns give crossings on opposite sides of this chord.

At an unclamped horizontal solution the two rows have identical horizontal displacements. The affine reference line therefore cancels, and lower bounds on the two slopes can be added even when one is negative. Near a high tip the inward heights exclude clamps. On a taper the growth of the whole section controls the combined slopes. Brouwer gives a square if the angle oscillation is too large.

Otherwise the centered area form bounds the primitive changes across the pieces. The diameter increments telescope and the terms weighted by width are summable. The radial approximation argument of L55 and the Asano–Ike theorems finish the proof.

## Scope

The diameter direction may change. Thinness, convexity and tracking the actual boundaries remain assumptions. General nested excursion domains need not satisfy them.

[Full argument, A33](../../experiments/square-peg/lab/notes/width.md) · [Polygonal width test](../../experiments/square-peg/lab/WIDTH.md)
