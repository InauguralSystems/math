# L87 · A square from a circuit of comparison points

Status: Proof draft

Depends on: L79, L81, L82, L86

## Statement

Let $U$ make a closed path of nonzero winding along a Jordan curve, allowing pauses and reversals. Suppose there is a continuous closed choice of an interior point $P$ such that, for a fixed sign, one of the following holds throughout.

* $U=P\pm i(Q-P)$ with $Q$ interior.
* $U\pm i(P-U)$ stays strictly exterior.
* $P\pm i(P-U)$ stays strictly exterior.

Then the curve has a distinguished positive cyclic square. A64 gives a side bound from the clearance of the two comparison points and the modulus of continuity of the curve.

## Argument

Pull the three triangle times back along the circuit at the chosen vertex. Before imposing the comparison integer of L86, this multiplies each signed end degree by the winding of the circuit. In each of the six cases the comparison integer separates an end of odd original degree from the other two. The boundary sum forces a square.

## Scope

The tested five-edge polygon admits all three types, giving a uniform perturbation radius $9/56$ from the first. All six tests fail for an isosceles right triangle. The circuit condition is sufficient.

[Full argument, A64](../../experiments/square-peg/lab/notes/circuit.md) · [Exact circuit search](../../experiments/square-peg/lab/CIRCUIT.md)
