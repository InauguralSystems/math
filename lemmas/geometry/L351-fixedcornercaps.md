# L351 · Three coils turning about a fixed fourth corner

Status: Proof draft

Depends on: L72, L330, L339, L340, L341, L348

## Statement

For three coils scaled in the ratio $1:\sqrt2:1$ about the first three vertices of a square, with the larger coil opposite the fourth corner, a bounded-depth radial cap and two deep old points cannot complete the square at the fixed fourth position. This persists for errors tending to zero in coil units.

If instead the fourth point moves, three old coils with lap counts tending to infinity supply polar graphs of completions winding arbitrarily many times about the fourth center. A square-free fourth arc passing near that center must follow the winding through the corresponding annuli. In the scaling setup of L340, allowing limiting squares, a fourth point within $o(\mu)$ of the target must then have model parameter $o(\mu)$ from the tip, where $\mu$ is the smaller coil scale.

## Argument

Normalize the three offsets by the complex coefficients of rotation around the fourth corner. They form an arithmetic progression. Keep one outside point on an intact spiral and solve for the other two on deep laps. The finite radial excess makes the two circle equations transverse. The resulting fourth-point radius is strictly monotone over any fixed number of turns. An arc missing this graph can change its relative lifted angle by less than one turn.

## Scope

The quantitative assumptions and a further straight-slot test at the tip are in A322. A shrinking projection of nearly parallel slots can defeat the last estimate. The calculation does not classify arbitrary near-matches at the tip.

[Equations and winding argument, A322](../../experiments/square-peg/lab/notes/fixedcornercaps.md)
