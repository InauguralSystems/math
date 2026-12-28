# L292 · Every side below the diameter on a rectifiable Jordan curve

Status: Proof draft

Depends on: L174, L282

## Statement

For every rectifiable Jordan curve of diameter $D$ and every $0<s<D$, some genuine inscribed rectangle has a side of length $s$. This includes critical values of the chord length.

## Argument

Record each oriented chord by its direction and bisector. If no such rectangle exists, the record map is injective on the length level. A determinant identity forces its signed area integral to vanish over each relatively compact complementary domain. Alexander duality and degree contradict this for a compact subset of the level cutting off just one such domain. To obtain a subset, separate a diameter chord minimally from the two ends. Any extra complementary domain has locally connected boundary by the arclength bound on accumulation points in almost every section. One or two Jordan curves in that boundary then suffice.

## Scope

The two-sided area and section arguments require rectifiability. There is no lower bound on the companion side here and no continuous selection in the prescribed length.

[Standalone paper](../../conjectures/square-peg/Prescribed_Side.md) · [Original proof, A263](../../experiments/square-peg/lab/notes/chordaction.md)
