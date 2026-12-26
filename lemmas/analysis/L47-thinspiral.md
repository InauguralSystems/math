# L47 · Large signed area with bounded winding on contiguous annular arcs

Status: Proof draft

Depends on: L38, L40, L44

## Statement

Fix any nondecreasing $0<h(R)\le R$ on positive radii. There is a Jordan curve with arbitrarily large signed areas of chord closures on arbitrarily small subarcs, yet every contiguous subarc lying in $h(R)\le |z-p|\le R$ has angular oscillation at most 20 turns about $p$, for every $p$ and $R$.

This curve fails Liouville regularity and the sufficient conditions of L38 and L40. It has squares at arbitrarily small scales.

## Argument

Join two antipodal arms following shrinking ellipses. Make the minor semiaxis smaller than the prescribed inner radius for any disk large enough to contain a full turn at that scale. A passage lasting at least a turn in an admissible annulus then stays in one half-plane relative to the observer. Shorter portions have a bounded number of pieces with monotone vertical coordinate.

Within each block vary the semiaxes affinely over an enormous integer number of turns. The signed area equals $\pi$ times the turn count times the mean product of the semiaxes. We can therefore prescribe arbitrarily large lower bounds, even as the diameter tends to zero. The first two turns change the semiaxes so little that L44 applies.

## Scope

This excludes extracting long contiguous annular windings from failure of the area or angular criteria alone. The curve contains squares. A proof using square-freeness could impose further restrictions on this extraction.

[Full argument, A24](../../experiments/square-peg/lab/notes/thinspiral.md) · [Exact block calculation](../../experiments/square-peg/lab/THINSPIRAL.md)
