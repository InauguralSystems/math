# L344 · Cutting across a decorated cusp

Status: Proof draft

Depends on: L72, L189, L334, L339, L340, L343

## Statement

In L340 replace the rescaled-limit hypothesis by convergence of both outward model tangents to a common direction. Measure horizontal coordinates along this direction. Write $g$ for the gap between the two model graphs and $p_i,\mu_i$ for the horizontal center and scale of each local coil.

Turn-calm tails exist if $\liminf_{t\downarrow0} g(t)^{-2}\sum_{0<p_i\le2t}\mu_i^2=0$, or if $\mu_i=o(g(p_i)^2/p_i)$. If only one arm has coils near the tip, neither additional bound is needed. It even suffices to have one bank free of slot centers on a fixed relative interval at arbitrarily small scales, as in A315 §8. Either handedness, arbitrary lap counts and slots touching end to end are allowed.

## Argument

The signed area identity of L189 gives a positive vertical excess when three model points are completed to a square. The integral of this excess up to $t$ is asymptotic to $g(t)^2/2$. Place a bar across the cusp near the two left sites of this completion. A new square comparable to the gap needs a nearby coil large enough to absorb the excess. The displacements of the four model sites bound the total integral that each coil can account for by a constant times its squared scale. For smaller squares move each cut within its tolerance as in L340, leaving at most one active coil. Its unbalanced deep laps fail the joint bound of L334.

With one clean bank, completing squares over its chords defines a fixed-point-free plane homeomorphism. Square exclusion and the free disk lemma separate all iterates of the decorated arm. This forces its coil scales to be small compared with the gap. A tilted bar then suffices.

## Scope

The two arms can approach each other with no monotonicity or prescribed slope rate. Disjointness alone does not give either scale bound. The case of dense coils on both arms large relative to the completion error remains open here.

[Crossbar proof and the failed size estimate, A315](../../experiments/square-peg/lab/notes/cuspcuts.md)
