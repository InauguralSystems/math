# L104 · The parity question on one loop of chords

Status: Proof draft

Depends on: L83

## Statement

Suppose a Jordan curve has no square in any order. Move a chord once around the ordered-pair cylinder, keeping at least one endpoint supported by using three successive support points in turn. Count contacts with three vertices on the curve and one interior, modulo two.

The zero-defect side count and the diagonal count failing the right-vertex angle test have opposite parities. An independent proof that these two parities agree for even one such loop per square-free curve would finish the conjecture. **That equality is open.**

## Argument

The odd winding of L83 gives the full side count. On this loop the two endpoints cannot both fail their angular tests. The minimum of the two signed distances transfers a failure at the first endpoint to a right-vertex failure on the other leg. The three-gap identity for a bad right vertex leaves the stated sum of two parities.

## Scope

The reduction uses only the odd-winding part of L83, also available directly from Hugelmeyer's Lemma 1. The open assertion is equivalent to the original problem. Its two possible failure cases remain unresolved.

[Full argument and dependency audit, A81](../../experiments/square-peg/lab/notes/route.md) · [Loop checker](../../experiments/square-peg/lab/ROUTE.md)
