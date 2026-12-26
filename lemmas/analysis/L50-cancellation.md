# L50 · Cancellation between excursions on the same side of a line

Status: Proof draft

Depends on: L49

## Statement

On a Jordan arc $(X,Y)$ assume that for almost every $s$ the heights at visits to $X=s$ have finite total variation in time order. For any two visits, sum the height changes on the intervening excursions to the right of that line. Do the same separately on the left. If the absolute values of all these sums admit a common integrable majorant in $s$, the arc is Liouville regular. Finite cyclic concatenations with other Liouville regular pieces therefore inscribe rectangles of every similarity class.

## Argument

On a fixed line interpolate the heights linearly between visits. The result has bounded variation. The variation measure on the set of visits equals the length of its image on the line, by injectivity and the one-dimensional area formula. On the gaps between visits the signed measure records the height jumps.

In the polygonal construction of L49 the surviving visits occur at actual sample times before pauses are removed. Pairing an even block of crossings selects all gaps on one side for the approximating polygon. The selection can disagree with the original side only close to the line. Its limiting error is bounded by the length of the original section, an integrable term even on a positive-area trace. Use horizontal stretching as in L49 and pass to a subsequence of primitives.

## Scope

The proof includes a stack of polygonal blocks whose absolute variation integral diverges and whose signed bounds remain integrable. It still assumes finite variation on almost every individual line.

[Full argument, A27](../../experiments/square-peg/lab/notes/cancellation.md) · [Exact polygon test](../../experiments/square-peg/lab/CANCELLATION.md)
