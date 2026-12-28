# Plan for L292 at critical lengths

Prove [`L292.SmoothPrescribedSide`](L292/Statement.lean) in a new module.
Keep the regular-length theorems unchanged. The following steps refer to
[§§2–3 of the paper](../conjectures/square-peg/Prescribed_Side.md#3-smooth-curves-at-every-length).

1. **Bound the length of the chord level.** At a critical chord the mixed
   derivative of half the squared length is nonzero. Choose two axes and
   apply Rolle twice to bound the number of intersections with each parallel
   line. Mathlib has second derivatives, Rolle, the implicit function theorem
   and Hausdorff measure. We still need the chord calculation and the passage
   from the local projection bounds to a finite length bound.
2. **Extract separating loops.** For each pole, separate it from a diameter
   chord. Section 3 approximates the separator by finite disk covers, passes
   to a limit and minimizes among loops of nonzero winding. Mathlib supplies
   compactness and Arzelà–Ascoli. The bounded boundary lengths, preservation
   of separation and extraction of a simple rectifiable loop need proofs.
3. **Compare records as in §2.** Reuse the collision argument and the
   JordanPick, MovingSofa and Isoperimetric results on separation and area.
   Extend the endpoint integral and record computation to rectifiable loops.
   Handle loops meeting in several points by cutting out a loop of zero
   winding, and extend strict nesting to boundaries meeting once.

Check the full statement with the pinned build and an axiom check allowing
only `propext`, `Classical.choice` and `Quot.sound`. Stop and identify the
exact step if the argument in §3 fails.
