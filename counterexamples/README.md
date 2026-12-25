# Square peg counterexamples and limits

Each item tests a proposed shortcut or a stronger claim. **None is a counterexample to the square peg conjecture.** A numerical miss or an inconclusive enclosure is recorded separately from a refutation.

## Claims with concrete failures

| ID | Claim tested | Witness and scope |
|---|---|---|
| C01 | Following one small square measures the largest available square. | [Sawtooth polygon](../experiments/square-peg/tracking/README.md), 512 edges and 249 squares. The selected diagonal was 1.80% of the maximum. Using an earlier restart with a size check reached 99.91% on this case. |
| C02 | A vanishing maximum traversal gap forces physical shrinkage for evolving perimeter clocks. | [Teeth on a triangle](../experiments/square-peg/clocks/other/perimeter.md). The larger diagonal gap tends to zero uniformly over the squares while a square of side $1/2$ survives. The injective common-clock assumption fails. |
| C03 | A shrinking family accounts for all solutions on its curve. | [Spiral and isolated witness](../experiments/square-peg/degree/README.md). The shrinking family coexists with a square of side $1/\sqrt5$. |
| C04 | Either of the two conformal corner tests must succeed whenever an isolated square exists. | [Pointed curve](../experiments/square-peg/diagonals/controls.md). The transverse square has side between 0.140526854895 and 0.140526854896, and both tests fail. |
| C05 | Extra-turn parity, a labeled local sign or a boundary-tip disk reading can by itself keep a marked square large. | [Fixed twisted diameter](../experiments/square-peg/history/fixed.md) and [marked contacts](../experiments/square-peg/history/contacts.csv). The construction gives all eight combinations at shrinking scales. A boundary tip has zero clearance. See [L9](../lemmas/geometry/L09-circumdisk-clearance.md) for the positive-clearance case. |
| C06 | Keeping only the nearest two ray hits preserves the circumdisk prediction. | [Results](../experiments/square-peg/observer/results.txt) show 82 mismatches in 500 trials, including 17 odd predictions with zero covering squares. See `smooth-3-32`, probe 0 in the [CSV](../experiments/square-peg/observer/observers.csv). |
| C07 | A zero parity means there is no covering square. | [The same grid](../experiments/square-peg/observer/observers.csv) has 139 placements with positive even disk coverage. [Triangle control](../experiments/square-peg/diagonals/controls.md) varies the selected count without changing the curve. |
| C08 | A point of maximum interior clearance always belongs to a square circumdisk. | [Tent polygons](../experiments/square-peg/observer/family.md). The seven-sided case has a unique square whose circumdisk misses the incenter. [Six finite examples](../experiments/square-peg/observer/tents.txt) accompany the draft family argument. |
| C09 | Disk parity can stand in for filled-square parity. | [Paired data](../experiments/square-peg/hull/hull_audit.csv). The two parities differ on 167 of 500 placements. |
| C10 | A longitudinal allowance of 0.59 always suffices at transverse allowance 0.20 in the prescribed strips. | [Four crossings](../experiments/square-peg/crossings/README.md). There are 320 misses at 0.59, and none at 0.60 on the specified grid. This tests the prescribed contacts only. |
| C11 | Every allowed realization of the noisy fjord recursion stays simple. | [Deterministic collision](../experiments/square-peg/spiral/audit.md). A permitted sequence rotates two descendant segments into coincidence. The construction requires at most 46 steps for the square or 59 for the pentagon. It does not identify a bad random seed. |
| C12 | The norm of the gradient always decreases under gradient flow. | [One-variable example](../conjectures/square-peg/reported-experiments.md). For $1-\cos x$ starting at $3$, the energy falls while the gradient norm initially rises. |
| C13 | If any directed chord through an observer completes to two interior points, one can find such a chord with equal depths. | [Triangle and circle](../experiments/square-peg/hull/Triangle.md). In the triangle every eligible completion has strictly unequal depths. On the circle equal depths can coexist with coverage. |
| C14 | When coverage fails, there is a unique connected component of chord completions spanning all depth ratios. | [Notched polygon](../experiments/square-peg/hull/Notch.md). At least three such components are separated by the choice of upper boundary segment. |
| C15 | Every curve admits an observer missing some depth ratio at an angle between 90° and 180°. | [Narrow arrowhead](../experiments/square-peg/traversal/Arrowhead_Review.md). All observers attain the full interval in the contact convention, even though the band of forward gaps from 1/2 to 2/3 excludes weak chords. Two observers with the same ratio range have different filled-square counts. |
| C16 | Full gap coverage with matching corner windings implies a sweep. | [Capped spiral](../experiments/square-peg/traversal/L12_Notes.md). Two strict families give all gaps with pair $(0,0)$. One family alone covers every interior point by straight bases. An angle obstruction separates the ends. |
| C17 | Two boundary markers always give a locally constant bit by testing membership of both in the forward arc. | [Marker polygon, §4](../experiments/square-peg/traversal/L12_coupling.md). Every choice fails, although a constant gap barrier works on this polygon. |
| C18 | One continuous gap graph fixed before choosing the curve separates every traversal. | [Teeth, §5](../experiments/square-peg/traversal/L12_coupling.md). For each such graph a sufficiently long toothed arc crosses it, in normalized arclength. |
| C19 | A single weak contact between strict families can always be bypassed strictly. | [Compulsory contact, §3](../experiments/square-peg/traversal/L12_boundary.md). The two branches share a contact and equal indices. No strict detour joins them. |
| C20 | Matching an endpoint and both corner windings near opposite ends suffices. | [Faster spiral, §4](../experiments/square-peg/traversal/L12_boundary.md). An exterior loop still separates the ends. |
| C21 | A sufficiently large fixed number of alternating compulsory contacts forces a double contact. | [Interior band, §§4–5](../experiments/square-peg/traversal/L12_returns.md). Any finite number can be forced. The separate infinite examples approach collapse on disconnected tails. |
| C22 | A 45° return determines a nonzero signed area or its sign. | [Area comparison, §6](../experiments/square-peg/traversal/L12_returns.md). Positive, negative and zero outcomes share the same endpoint match. |
| C23 | A turn in one observer’s coordinates with sufficiently many exact returns guarantees a true path. | [Polygon, §3](../experiments/square-peg/traversal/L12_joint.md). The apparent path can switch bases despite any prescribed finite number of pairs of returns. |
| C24 | Keeping all four winding indices distinguishes the two ends. | [Two tails, §§5–6](../experiments/square-peg/traversal/L12_joint.md). All four readings can vanish on both. Checking each length separately still allows different families. |
| C25 | Recording normalized position, real angle, gap, side length and local orientation prevents a false join. | [Matched readings, §§2–5](../experiments/square-peg/traversal/L12_bit.md). A single observer agrees on two different bases. A simultaneous second reading distinguishes them. |

## Inconclusive or conditional results

- The [abstract cylinder, §6](../experiments/square-peg/traversal/L12_coupling.md) separates weak connectivity from a strict sweep for a continuous scalar function. No Jordan realization is asserted.
- Two [relaxed boxes](../experiments/square-peg/envelope/README.md) overlap the observer region at coordinate error 0.001. Such overlap supplies no actual eligible chord.
- The [spiral face bound](../experiments/square-peg/spiral/README.md) loses a sufficient sign at 1% allowance. The loss does not eliminate either branch.
- [Some exploratory offsets](../experiments/square-peg/parity/README.md) hit a zero, where the winding number of the residual loop about zero is undefined. The computed integers at those offsets are unusable.
- An empty side band in a set of [reported snapshots](../conjectures/square-peg/reported-experiments.md) does not bound intermediate deformations. The [degree argument](../lemmas/topology/L05-isolated-parity.md) requires control of the intervening boundary.

[Return to the problem map](../conjectures/square-peg/README.md)
