# L212 · One component must survive all local approximations

Status: Proof draft

Depends on: L51, L208, L209, L211

## Statement

Mark the parameters $t$ on the parameter circle for which every neighborhood of $t$ contains a subinterval whose image, closed by its chord, has signed area of magnitude at least a fixed positive threshold. If a Jordan curve has no square, one connected component of the marked set forces all small independent corner errors on every sufficiently late admissible local polygonal approximation. The realizing tuples have a large alternating primitive sum. When the marked set has empty interior the component is a single point.

## Argument

If every component failed, finitely many cuts outside the marked set would allow the offending local approximations to be joined. Their primitive increments are controlled at those cuts. Apply L211 with a different small translation near each compact piece of the marked diagonal. The large phase cannot occur near a cut and forces a missing error on one local approximation.

## Scope

Admissibility controls shrinking primitive increments outside the marked set. The argument excludes a closed counterexample assembled from the spiral tips in L208 with locally rectifiable arcs elsewhere. It does not guarantee admissible approximations missing small errors for an arbitrary marked component.

[Proof, approximation hypotheses and application, A183](../../experiments/square-peg/lab/notes/localdefect.md)

[Finite-length tails and the zero-error bound, L327](L327-calmtails.md)
