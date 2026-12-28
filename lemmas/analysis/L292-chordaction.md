# L292 · Every side below the diameter on a rectifiable Jordan curve

Status: Formalized

Depends on: none

## Statement

For every rectifiable Jordan curve of diameter $D$ and every $0<s<D$, some genuine inscribed rectangle has a side of length $s$. This includes critical values of the chord length.

## Argument

Fix the length $s$. Two distinct oriented chords of that length with the same direction and perpendicular bisector bound a rectangle. The [local domain lemma](../../lean/L292/LocalDomain.lean) forces such a pair in any compact subset of the chord level with exactly one nonpolar complementary region. Otherwise cancellation on grid squares would give zero signed area, while the winding calculation using continuous logarithms would give nonzero signed area.

Choose a minimal separator between a longer chord and the diagonal in the parameter torus. If no rectangle exists, the local lemma forces an extra complementary region. Its connected boundary meets almost every horizontal and vertical line at most twice. A translated grid then gives the packing bound for the [loop argument](../../lean/L292/Domain.lean), which forces a rectangle after all.

## Formal proof

Lean 4 checks [the full statement](../../lean/L292/PartTwoStatement.lean) as [`L292.rectifiable_prescribed_side`](../../lean/L292.lean). The proof has no domain hypothesis or exceptional lengths. The [build instructions](../../lean/README.md#check-the-proof) specify the pinned toolchain and the three standard axioms.

[L174](../topology/L174-sidefan.md) and [L282](L282-chordcylinder.md) are used only in the [original argument](../../experiments/square-peg/lab/notes/chordaction.md), which hasn't been checked in Lean.

## Scope

The proof uses rectifiability in the area and partner estimates. It gives no quantitative lower bound on the other side and no continuous choice of rectangle as the prescribed length varies.

[Standalone paper](../../conjectures/square-peg/Prescribed_Side.md) · [Original argument, A263](../../experiments/square-peg/lab/notes/chordaction.md)
