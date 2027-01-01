# L358 · Synchronized passages through the exits

Status: Proof draft

Depends on: L72, L341, L354, L355

## Statement

Take a sequence of four matched slots with divergent lap counts, center errors and rounding diameters tending to zero in slot units, and square-free bare segments, as in A329 §1. Assume a common hand. Let the limiting radii be the moduli of an offset square $p_j=M+i^jv$ with the smaller coefficient magnitude at most $.24$ times the larger one. If the positive exit directions converge to the directions of the $p_j$ after common rotation, the decorated slots eventually contain a square.

Even with limiting angular errors up to $10^{-30}$ radians, exclusion of old squares forces the two signed residuals in A329 §5 to have opposite signs at every fixed radial clock $c\ge10$ for late groups. Their limits vanish.

## Argument

Solving three of the four equations leaves a sign along a synchronized piece. Degree carries this sign through the four simultaneous bends. Reading both exits inwards gives opposite signs because the bare segments are square-free. For exact limiting alignment, a finite Taylor jet controls normalized residuals on both old strands. Their leading trigonometric terms then force the same sign at some pair of clocks.

## Scope

The final analytic argument only uses the formulas on intact turns. The proof accommodates different roundings at the four exits. Alignment concerns oriented positive rays, so reversing a ray requires a separate argument.

[L363](L363-roundlock.md) exhibits the failure of this exclusion when the four profiles may vary.

[Degree and the analytic sign test, A329](../../experiments/square-peg/lab/notes/alignedexits.md)
