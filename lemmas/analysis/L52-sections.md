# L52 · Signed height counts without a variation bound

Status: Proof draft

Depends on: L51

## Statement

For a compact Jordan arc, choose a frame and two visits to $x=s$. Between them, count excursions to the right whose endpoint heights straddle $y$, with upward jumps positive and downward jumps negative. Count left excursions separately. Set both counts to zero on the arc.

Suppose almost every level $s$ has a common bound $G(s)$ for the absolute values of the **signed integrals in height** of these counts, for all pairs of visits and either side whenever the count is absolutely integrable in height. Require $G$ integrable in $s$.

If each point of a Jordan curve has a subarc neighborhood satisfying this test in some frame, the curve inscribes rectangles of every similarity class. For a null trace it is Liouville regular. For each arc $P$, let $W(z)$ be the oscillation of a continuous argument of $P(t)-z$ along the arc for a base point $z$ off the arc, and set $W=0$ on the arc. Local integrability of $W$ on the plane suffices for the test.

## Argument

Off the arc only finitely many jumps straddle the observer, by uniform continuity. Close a return to a vertical line by its chord. On each parallel section to its right the right count between first and last visits gives the winding by a ray crossing computation. On the left use the negative left count. Fubini bounds the signed area of each integrable return by the integral of $G$ on its projection. This contradicts the shrinking returns of L51 at their common point if regularity fails. A positive-area trace gives the rectangles by translation.

## Scope

An example passes this test despite infinite height variation on almost every line in the chosen projection. The required majorant remains an assumption.

[Full argument, A29](../../experiments/square-peg/lab/notes/sections.md) · [Polygonal section test](../../experiments/square-peg/lab/SECTIONS.md)
