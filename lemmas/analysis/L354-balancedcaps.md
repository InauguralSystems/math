# L354 · A necessary balance for four slot radii

Status: Proof draft

Depends on: L340, L341, L345, L346, L348, L349, L350, L351, L353

## Statement

Allow limiting squares in L340. Assume none contains the tip and fixing any one corner leaves no nonzero first-order motion along the other three tangents. Suppose slot radii are comparable on comparable parameter bands, with rounding diameters vanishing in slot units, as in A325 §1.

If there are no turn-calm tails, there are sequences of four distinct slots with divergent lap counts whose centers approach a square with errors $o(m)$, where $m$ is their smallest radius. Their sums of squared radii across the two diagonals differ by $o(m^2)$.

In particular, at the first opposite-spiral rate of L345 there are turn-calm tails when the slot radii are asymptotic to $a s^p$ on both arms for common $a>0,p>1$, with $s$ outward model arclength. A second sufficient profile is $a d L^{-\beta}(1+o(1/L))$, where $d$ is the distance of the center from the tip, $L=\log(1/d)$ and $a,\beta>0$ are common to both arms. Both results allow dense slots and either handedness on both arms.

## Argument

Fix the marked cap. The tangent condition confines the three other parameters to finitely many neighborhoods of bounded size in cap units. Classify the possible limiting tracks by L353 and exclude the fixed fourth point by L351. For the power law, strict convexity contradicts the required balance. For the logarithmic profile, use both rotating solutions and run one old strand against three deep turns to bound the error by the spiral height. An unequal-radius version of L350 handles a shorter fourth coil. Strict convexity then applies to the first correction to the limiting balance.

## Scope

This allows continuous square families without a density hypothesis. It leaves arbitrary size ratios, balanced matches, limit squares through zero and stationary first-order motions open.

[Proof and application to opposite spirals, A325](../../experiments/square-peg/lab/notes/balancedcaps.md)
