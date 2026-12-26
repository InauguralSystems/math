# L174 · The good side count at fixed area

Status: Proof draft

Depends on: L104, L144, L156, L162, L167

## Statement

Write $X$ for the signed good side count in L104 and $A_*$ for the minimum squared half-lap chord length of the chosen period-one traversal. Under square exclusion, prescribing **any** rectangle area $0<A<A_*$ gives signed degree $X$ on short bases with forward gap below half a lap and both base endpoints good.

If $S_{104}$ is odd, one connected family of inscribed nonsquare rectangles realizes every such area. Separately one realizes every forward base gap in $(0,1)$. A common cyclic order works. There is no slab or regularity assumption.

## Argument

For $w=R-V$, translate the base by $-iA w/|w|^2$ and reverse the order to obtain the opposite base. This involution reverses the difference of the two plane area forms. For the degree, first extend the square translation at fixed gap. The signed count is minus the good side reading. The two good endpoint tests confine both targets to the forward arc hull. Its diameter tends uniformly to zero at the short end. Inserting the area equation and then eliminating the extension gives the stated sign.

## Scope

The signed comparison at fixed gap needs only exclusion on that loop. Outward shears yield further prescriptions with the same degree. The area and clock gap are prescribed separately. No argument forces aspect ratio one.

[Proof, A151](../../experiments/square-peg/lab/notes/sidefan.md) · [Exact translated chords](../../experiments/square-peg/lab/SIDEFAN.md)
