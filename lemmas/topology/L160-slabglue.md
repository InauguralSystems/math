# L160 · Joining projected gaps at hull corners

Status: Proof draft

Depends on: L108, L159

## Statement

Let a Jordan curve be positively oriented. Suppose each component off its convex hull boundary projects onto its own chord line between its two ends. Suppose each exterior angle of the convex hull is less than $45^\circ$, allowing equality between straight hull segments of positive length. Then there is an inscribed square in positive cyclic order.

The proof gives a finite set of support marks and the size conclusion of L159. A separate test allows larger angles between two projected gaps.

## Argument

Use the support order of L108 §1. Choose finitely many marks by the turning measure, including the endpoints of all sufficiently long gaps. When the turn between the two outer marks of a triple is small, the moving endpoint's support line excludes one completed corner from the strict interior. At a larger turn, crossing of arcs in a rectangle bounds the projection of one arc by the remaining extent of the other. These tests give the loop of L159.

## Scope

The proof allows infinitely many gaps with no bound on their depth relative to chord length. The example of L96 used for comparison in A137 §4 satisfies the projection hypothesis while blocking every essential loop of L159.

[Proof and sharp-corner test, A137](../../experiments/square-peg/lab/notes/slabglue.md) · [Exact checker](../../experiments/square-peg/lab/SLABGLUE.md)
