# L292 for almost every prescribed length

The fixed target is [RectifiableAEPrescribedSide](L292/AEStatement.lean).
The proof will be named `L292.rectifiable_ae_prescribed_side`. Part 2 of
the paper asks for every length and remains a proof draft.

1. Use Isoperimetric's arclength parametrization. Keep its trace and extend
   the closed Lipschitz traversal periodically to the real line.
2. For a Lipschitz curve, count the grid cells that can meet each chord
   level. Integrate the count divided by the grid order and use Fatou to
   obtain a bounded subsequence for almost every length. Separated points
   must occupy distinct cells.
3. Use the packing estimate at arbitrarily small scales in the shortest-loop
   proof. Retain the full packing bound for the smooth theorem.
4. Smooth the periodic curve by convolution and pass the chord action to the
   limit by integration by parts for absolutely continuous paths. Reuse the
   loop reversal, winding parity and equal-area argument.
5. Transfer the rectangle back to the original trace. Check the axioms and
   run nanoda on the original smooth theorem and the new theorem.
