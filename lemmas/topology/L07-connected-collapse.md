# L7 · Connected collapse obstruction

Status: Proof draft

Depends on: L1, L4, L5

If no isolated odd group survives, an entire connected set from the starting circle must reach collapse.

## Hypotheses and proof sketch

Take the normalized interior or exterior conformal deformation from a circle to a Jordan curve, with terminal stage 1. Close the set of pairs of stage and ordered exact square orbit in the product of the stage interval and the compact time tuples modulo cyclic shift. Include collisions only when they are limits of genuine solutions. Assume the terminal curve has no compact isolated group of odd mod-2 degree.

By [L1](../geometry/L01-square-completion.md), every collision is total. On compact stage intervals before 1 the tangents are continuous and nonzero jointly, so [L4](../analysis/L04-local-exclusion.md) excludes local collapse uniformly. If the component containing the connected circle family misses all collisions, compact Hausdorff component separation gives a relatively clopen block around it missing the closed collision set. This follows by separating one collision at a time and taking a finite subcover. Isolate that block. The initial family has degree one by a small noncircular ellipse perturbation. [L5](L05-isolated-parity.md) would transport that degree to the terminal curve, contradicting the assumption.

The smaller diagonal time gap $h$ is continuous, equals $1/2$ initially and vanishes at collapse. Its image on this component therefore contains the full interval $[0,1/2]$.

## Control and sources

The intermediate gaps may occur at different stages. Connectedness supplies no monotone path of squares. The [conformal proof, §7](../../experiments/square-peg/diagonals/conformal-barrier.md) details the normalization. The [pointed control](../../experiments/square-peg/diagonals/controls.md) tests restricted corner criteria. Failure of those tests alone does not establish the hypothesis above.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
