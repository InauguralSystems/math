# L37 · Angular spread on individual circles

Status: Proof draft

Depends on: L35, L36

## Statement

Let $z$ be a Jordan arc starting at zero, $r=|z|^2$ with maximum one, and $\phi$ a continuous angular lift in turns for positive times. Define
$$
 B(u)=\sup\{|\phi(s)-\phi(t)|:r(s)=r(t)\ge u\}.
$$
A square-free arc is Liouville regular under either of these hypotheses.

- $B(u)=O(u^{-a})$ and $r^{1-a}$ has bounded variation for some $0\le a<1$.
- For $0<v\le1$, the number of visits to $r=v$ has a nonincreasing majorant in $L^2(0,1)$.

In particular the second hypothesis includes any fixed finite bound on the number of visits per circle. A Jordan curve assembled from finitely many such arcs and Liouville regular arcs inscribes a square, allowing separate centers and orientations.

## Argument

Use the oscillation of the function giving the angle at the first visit to each radius. Its jumps are controlled by $B$. In the fixed point equations order the target radii and use separate time variables to realize them. When target radii coincide, the angular discrepancy is at most $B$, so choosing offsets farther apart forces strict ordering at a fixed point. In each pair of successive time intervals either a full radial passage already occurs or the angular indices increase twice, forcing a passage by L35. This supplies the local estimate needed for the weighted summation in L36.

Close each excursion between consecutive visits along both complementary arcs of the circle. The two winding numbers force a change of less than one turn. In the signed integral the crossings alternate. Pair them, leaving only the first visit at levels below the terminal squared radius. The total correction is at most half the radial variation in excess of that terminal value. The [pairing argument](../../experiments/square-peg/lab/notes/fibres.md#pairing-the-crossings) uses ordinary bounded variation once the first-hit lift is integrable. The short burst estimate still needs control of returns.

## Scope

The arc can wind arbitrarily far during a descent between different radii. The [example in §7](../../experiments/square-peg/lab/notes/fibres.md#7-an-example-with-large-inward-winding) has three visits at most, yet violates every power bound in L34. No visit estimate for arbitrary Jordan arcs is proved.

[Full argument, A14](../../experiments/square-peg/lab/notes/fibres.md) · [Checker and controls](../../experiments/square-peg/lab/RADIAL.md#equal-radii)
