# L217 · Every small circle at one isolated tip

Status: Proof draft

Depends on: L214, L216

## Statement

Assume a Jordan curve is locally a continuous graph except at finitely many specified tips and has no square. At one tip every sufficiently small circle has the following property. In each open gap joining the two arms, some missing fourth corner has phase distance arbitrarily close to the same positive value relative to the primitive at the initial end of that gap. More generally the target persists along arbitrary shrinking smooth crosscuts between the arms when one includes the primitive on the crosscut.

## Argument

Extend a fixed crosscut by the two graph arms outside it. Approximate this simple arc from the chosen side and transfer L216 to it by compactness of the lifted relation. The discrepancy on the second arm is the signed area cut off by the crosscut. This tends to zero. A circular prefix itself costs at most the disk area in coordinates centered at the tip.

## Scope

The three old corners can have radii different from the tested circle. A primitive fiber at the tip can be multivalued. [L328](L328-closestbridge.md) requires the old vertices to survive a closest-pair trim. The control in [L331](../topology/L331-coilchain.md) meets the full rectifiable crosscut test locally and still admits calm tails.

[Full draft, A188](../../experiments/square-peg/lab/notes/tipcircle.md)
