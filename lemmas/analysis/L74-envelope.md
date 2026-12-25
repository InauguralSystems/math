# L74 · A logarithmic angular envelope for moving disks

Status: Proof draft

Depends on: L65, L68

## Statement

Let $z=c(r)+r e^{i\theta}$ start at $c(0)$ with continuous nondecreasing radius from zero to one, positive away from the start, and continuous lifted angle there. Suppose
$$
 \kappa|s-v|\le |c(s)-c(v)|\le\lambda|s-v|,\qquad 0<\kappa\le\lambda<1.
$$
If the path is square-free, its angle as a function of radius has bounded mean oscillation on $(0,1/2]$ and $\int r|\theta|\,dr<\infty$. For a square-free Jordan arc, Liouville regularity is equivalent to $r^2\theta\to0$. This limit holds for bounded backtracking, and more generally if on each enlarged dyadic band the maximum backward change in a preferred direction is $o(r^{-2})$. The direction may vary by band.

## Argument

A narrowest interval of angular oscillation $3\pi$ selects one radius per window. Every other such interval pays a fixed amount of the integral of reciprocal distance to that radius by L65. This bounds oscillation on either side logarithmically. Freeze the center at the selected radius. L68 bounds the net change across it. Overlapping windows compare the resulting baselines without any bound on the lift at an exceptional radius. Integration by parts now isolates $r^2\theta$ as the only potentially divergent term of the primitive.

## Scope

Finite concatenations of the indicated arms satisfying the reversal condition and regular pieces inscribe squares when they are Jordan curves. Sharp reversing peaks remain a possible obstruction for unrestricted arms.

[Full argument, A51](../../experiments/square-peg/lab/notes/envelope.md) · [Finite profile test](../../experiments/square-peg/lab/ENVELOPE.md)
