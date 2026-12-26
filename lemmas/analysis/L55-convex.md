# L55 · Thin nested convex bodies with a common reflection axis

Status: Proof draft

Depends on: none

## Statement

Let $K_t$ be an increasing Hausdorff-continuous family of compact convex bodies, starting at a point and with nonempty interior for every $t>0$. Assume reflection symmetry about a fixed horizontal line and horizontal span at least 2048 times the half-height. A Jordan arc with $z(t)\in\partial K_t$ either contains a square or is Liouville regular. Finite cyclic concatenations of these pieces and regular arcs inscribe a square, with a separate frame allowed per piece.

## Argument

Divide a half-height band $[b,2b]$ into pieces using monotonicity of vertical sections on grids at multiple scales. Two full angular turns within one piece supply crossings above and below the reflection axis. Use Brouwer on four corner times and the horizontal center. The endpoint times can be clamped. Near a high tip, the inward heights exclude a clamped solution. On a long taper, concavity and a bound on changes of height measured at successive abscissas yield a window with a strict sign. Opposite signs at the ends force a genuine square.

Thus a square-free arc has controlled angular oscillation on each piece. About a fixed interior point on each compact time interval away from zero, the radial functions are nondecreasing. Smooth strictly increasing radial approximations give primitives whose changes are bounded by a constant times the final area on each piece. The resulting tail estimate is summable. Apply the Asano–Ike closing and rectangle theorems.

## Scope

Vertical end faces, moving horizontal centers and arbitrary reversals of the phase are allowed. The bodies must remain nested, thin and symmetric as stated.

[Full argument, A32](../../experiments/square-peg/lab/notes/convex.md) · [Clamped corner tests](../../experiments/square-peg/lab/CONVEX.md)
