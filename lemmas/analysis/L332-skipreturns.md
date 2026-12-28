# L332 · Simultaneous circular shortcuts and independent cuts

Status: Proof draft

Depends on: L219, L327, L330, L331

## Statement

On a two-armed Jordan patch smooth and regular off the tip, one can erase outward detours on a compact radial band by circular arcs preserving their lifted angle changes. The shortened arms stay disjoint. Their primitive increments are bounded by a dyadic sum of squared radius times angular oscillation.

Suppose the square-free patch approaches two distinct logarithmic spiral arms of the same rate in phase, with a square-free full model including zero. Rays are allowed. Calm tails exist if each arm separately admits cuts satisfying the one-sided primitive estimate (4) in A303. No matching of the two scales is necessary.

## Argument

Use last visits in the outward parametrization. Closing a skipped detour with winding zero excludes either end of the other arm's shortcut from its circular return. The shortened radii are monotone, allowing integration by parts without a variation bound on the angles near the tip. In the stated model a mixed square must collapse after normalization by its largest radius, so all its retained vertices are at relative distance tending to zero from a cut on a single arm.

## Scope

Without calm tails in this model, some fixed arm has a large primitive increment on the kept side of every deep regular cut, reaching back arbitrarily close in relative radius. Even this obstruction on both arms is consistent with calm tails, as the last control shows. The general shortening construction does not by itself control the contributions of vertices left on the original curve.

[Construction, estimates and failures, A303](../../experiments/square-peg/lab/notes/skipreturns.md)

[L340](L340-slidingcuts.md) treats dense separate coils on models with tangent control, without the one-sided primitive bound.
