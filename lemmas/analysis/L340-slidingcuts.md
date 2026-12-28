# L340 · Sliding cuts past dense rows of coils

Status: Proof draft

Depends on: L72, L332, L334, L338, L339

## Statement

Insert separate coils of scale $\mu_i=o(s_i)$ in disjoint straight slots of a rectifiable square-free model, at arclengths $s_i$ from zero. Use the slot widths of A311 §1. Suppose the resulting patch is simple and square-free, and the rescaled models admit simple square-free two-arm limits with local $C^1$ convergence off zero as specified there. Then restoring the model through the tip at suitable independent cuts gives turn-calm tails.

This includes two distinct limiting rays and the square-free logarithmic models of L332 with tangent control. For those fixed models a sufficiently small fixed relative bound suffices.

## Argument

The inward strips that would put a cut too near a retained slot have total length strictly smaller than the available interval. Move a surviving parameter in a slot to that slot's inner end. Only this one slot can now be close enough to contribute. Indeed rescaling forces a mixed square onto a short almost straight band of one arm. Its equal horizontal and vertical spans give the required distance bound. L247 controls the resulting single lap area.

## Scope

The slots can touch and the lap counts are unrestricted. Mere square exclusion on the unscaled model gives no such localization in this argument.

[Cut selection and estimates, A311](../../experiments/square-peg/lab/notes/slidingcuts.md)
