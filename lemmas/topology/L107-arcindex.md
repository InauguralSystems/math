# L107 · Locating a square from the split counts

Status: Proof draft

Depends on: L64, L77, L83, L105

## Statement

Use the excluded chords of L105. If the split contact sum is even, some inscribed square gives a walk of winding one in absolute value when its four vertices are replaced, in geometric order, by the vertices of a regular polygon labeling the successive marked arcs. In the three-mark case one vertex lies on each arc and two adjacent square vertices lie together on one arc. The conclusion persists under sufficiently small continuous perturbations.

## Argument

On smooth approximations count directed square sides between a small gap and the staircase of L105. Compared with the number of increases of the four traversal times in geometric order, the parity correction is exactly the winding of the walk on arc labels. The separate cyclic order parities give the formula. A nonzero winding requires at least three labels, preventing collapse. Away from split squares the label choices at marks give the same winding, so quotient degree on this part gives persistence.

## Scope

When a split square occurs it also has a choice of labels giving a winding witness, without a persistence assertion. The argument allows odd split sums.

[Full argument, A84](../../experiments/square-peg/lab/notes/arcindex.md) · [Exact checker](../../experiments/square-peg/lab/ARCINDEX.md)
