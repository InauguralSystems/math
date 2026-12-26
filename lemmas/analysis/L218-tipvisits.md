# L218 · Crowded circles near every small scale

Status: Proof draft

Depends on: L53, L216, L217

## Statement

Let a Jordan curve be locally a continuous graph except at finitely many tips. Assume it approaches a line at each tip in the annular sense of A189 §1. A square exists if at each tip there are arbitrarily small annuli of fixed outer-to-inner radius ratio greater than one on which the number of visits to each centered circle stays uniformly bounded. The annuli at different tips can be chosen independently. There is also a version for certain pairs of rays and logarithmic spirals.

## Argument

Under square exclusion L217 gives a missing corner on every small circle at one tip, with a large phase relative to a gap endpoint. After normalization the limiting line forces all old radii to be asymptotic to the tested radius. Join an old corner with a large primitive difference to the gap endpoint along two circles and an intervening segment clear of the trace. Splitting the boundary arc at its intersections with this path bounds the primitive by the number of visits times the area of a shrinking disk.

## Scope

The argument does not force such annuli for an arbitrary Jordan curve. The generalization uses a finite set of radial ratios and excludes model triples with one corner at the origin.

[Full draft, A189](../../experiments/square-peg/lab/notes/tipvisits.md) · [Exact intersection counts](../../experiments/square-peg/lab/TIPVISITS.md)
