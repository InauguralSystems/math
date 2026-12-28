# L340 · Sliding cuts past dense rows of coils

Status: Proof draft

Depends on: L72, L332, L334, L338, L339

## Statement

Insert separate coils of scale $\mu_i=o(s_i)$ in disjoint straight slots of a rectifiable square-free model, at arclengths $s_i$ from zero. Use the slot widths of A311 §1. Suppose the resulting patch is simple and square-free, and the rescaled models admit simple square-free two-arm limits with local $C^1$ convergence off zero as specified there. Then restoring the model through the tip at suitable independent cuts gives turn-calm tails.

This includes two distinct limiting rays and the square-free logarithmic models of L332 with tangent control. For those fixed models a sufficiently small fixed relative bound suffices.

## Argument

The inward strips that would put a cut too near a retained slot have total length strictly smaller than the available interval. Move a surviving parameter in a slot to that slot's inner end. Only this one slot can now be close enough to contribute. Indeed rescaling forces a mixed square onto a short almost straight band of one arm. Its equal horizontal and vertical spans give the required distance bound. L247 controls the resulting single lap area.

## Scope

The slots can touch and the lap counts are unrestricted. [L342](../geometry/L342-straighttest.md) shows why restoring the model at the selected cuts can fail if limiting squares are allowed. Its semicircular detours work, and its other cuts can avoid the lock entirely.

[Local degree](../topology/L341-limitdegree.md) excludes stable contacts. [L343](L343-weakdetour.md) replaces square exclusion on the limits by isolated contacts with compatible directions under its stated hypotheses. [L344](L344-cuspcuts.md) treats cusps. [L345](L345-criticalspiral.md) and [L346](L346-spiraldetour.md) treat moving spiral families. [L347](../geometry/L347-sharedslot.md) shows the limits of the sign criterion. The unrestricted removal of the scaling hypothesis remains open.

[Keeping the actual strands](L348-strandcaps.md) gives a different reduction without a density condition. [L349](../topology/L349-capbarrier.md) explains why hitting every radial cap is insufficient. [L350](../geometry/L350-matchedcaps.md) tests four matched coils, [L351](../geometry/L351-fixedcornercaps.md) tests a fixed fourth point and [L352](../geometry/L352-mirrorcaps.md) tests the mirror. [L353](../geometry/L353-circlepackets.md) and [L354](L354-balancedcaps.md) give a necessary balance for four slots. [L357](../geometry/L357-connectedexits.md) excludes every such match at the first opposite-spiral rate and [L359](../geometry/L359-nomatchedgroups.md) excludes them in the full L354 class, including dense slots on both arms.

[Cut selection and estimates, A311](../../experiments/square-peg/lab/notes/slidingcuts.md)
