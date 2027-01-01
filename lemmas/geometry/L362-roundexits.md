# L362 · Two neighboring exits test the same old point

Status: Proof draft

Depends on: L345, L354, L357, L360, L361

## Statement

Keep the independent round profiles and the remaining assumptions
of [A331 §1](../../experiments/square-peg/lab/notes/roundtails.md).
On the first opposite-spiral limits of L345, no matched group of
four slots as in L354 can occur. Together with L361 this leaves
only the moving algebraic arc on a bounded part of a leg as a
possible obstruction to turn-calm tails. In particular such tails
exist there if the limiting bounded parts of legs contain no such
arc. Another sufficient condition on these spirals is that all
slot counts tend to infinity toward the tip and all height
suprema in slot units tend to zero, by A333 §6.

For general limits a matched group must satisfy the angle test
of A333 §2 at every fixed positive squared radial excess with
the stated crossings. If all eight mouth heights tend to zero
in slot units, then $\theta_j=\delta_j$ on every edge in L357's
notation. The limiting radii are proportional to the magnitudes
of the unique tangent square motion up to scale.

## Argument

Follow the old arm from one corner until its last visit to the
chosen level before a high outer level. Test this same point
against either exit at each of its two neighbors. The deviations
of its direction cancel in the sum of the two angles. Exact
rational bounds exclude every normalized pair of squared radii
on the first opposite spirals.

## Scope

The exclusion on these spirals only needs the uniform upper
mouth bound of A331. It applies at arbitrary slot density, with
either hand and independent profiles. The general alignment
conclusion uses the extra vanishing mouth condition.
The crossing and exclusion arguments also work with the
oscillations allowed in A331 §7. [L364](L364-tiltedlock.md)
shows why the mouth condition matters.

[Proof, A333](../../experiments/square-peg/lab/notes/roundexits.md) · [Rational certificate](../../experiments/square-peg/lab/test_roundexits.py)
