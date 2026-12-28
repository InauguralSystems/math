# L159 · A cyclic square from the hulls of forward arcs

Status: Proof draft

Depends on: L77

## Statement

On a positively oriented Jordan curve complete each forward chord as a square to its right. Suppose there is a loop of chords along which the parameter of the first endpoint winds an odd number of times around the parameter circle. If at least one added corner always lies outside the **open interior** of the convex hull of the corresponding forward arc on this loop, then the curve inscribes a square in positive cyclic order.

With three or more cyclic marks, test the loop taking each pair of consecutive marks to the next pair by advancing the second endpoint and then the first. If the test holds, some positive cyclic square has its four vertices in no single open arc between marks two places apart.

## Argument

Perturb both completed corners away from the mean of the forward arc. The first corner can hit the arc only when the second lies outside its closed convex hull. All suffix windings then vanish. The ordered mixed degree of L77 gives the contradiction. For the marked loop the region between it and collapse counts exactly one labeling of each square confined to two consecutive pieces.

## Scope

This strengthens the interval test for a chosen loop, with equality allowed on supporting lines. No passing loop is known here for every Jordan curve.

[Full proof and lower bound, A136](../../experiments/square-peg/lab/notes/archull.md) · [Exact moving hull check](../../experiments/square-peg/lab/ARCHULL.md)
