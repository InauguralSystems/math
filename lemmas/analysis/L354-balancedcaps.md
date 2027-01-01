# L354 · A necessary balance for four slot radii

Status: Proof draft

Depends on: L340, L341, L345, L346, L348, L349, L350, L351, L353

## Statement

Allow limiting squares in L340. Assume none contains the tip and fixing any one corner leaves no nonzero first-order motion along the other three tangents. Suppose slot radii are comparable on comparable parameter bands, with rounding diameters vanishing in slot units, as in A325 §1.

If there are no turn-calm tails, there are sequences of four distinct slots with divergent lap counts whose centers approach a square with errors $o(m)$, where $m$ is their smallest radius. Their sums of squared radii across the two diagonals differ by $o(m^2)$.

In particular, at the first opposite-spiral rate of L345 there are turn-calm tails when the slot radii are asymptotic to $a s^p$ on both arms for common $a>0,p>1$, with $s$ outward model arclength. A second sufficient profile is $a d L^{-\beta}(1+o(1/L))$, where $d$ is the distance of the center from the tip, $L=\log(1/d)$ and $a,\beta>0$ are common to both arms. Both results allow dense slots and either handedness on both arms.

## Argument

Fix the marked cap. The tangent condition confines the three other parameters to finitely many neighborhoods of bounded size in cap units. Classify the possible limiting tracks by L353 and exclude the fixed fourth point by L351. For the power law, strict convexity contradicts the required balance. For the logarithmic profile the exit test of [L356](../geometry/L356-spiralclocks.md) applies because the four ratios of radius to center distance agree asymptotically after a common rescaling.

## Scope

This reduction allows continuous families without a density hypothesis. [L357](../geometry/L357-connectedexits.md) excludes every match on the first opposite spirals. [L359](../geometry/L359-nomatchedgroups.md) excludes them throughout the class in the statement. Limit squares through zero, stationary first-order motions and unbounded size ratios on comparable bands are outside this result.

[L361](../geometry/L361-roundtracks.md) gives the alternatives for independent profiles.

[Proof and application to opposite spirals, A325](../../experiments/square-peg/lab/notes/balancedcaps.md)
