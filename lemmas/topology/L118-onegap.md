# L118 · One gap for all bad diagonal counts

Status: Proof draft

Depends on: L101, L104

## Statement

On a Jordan curve assumed to have no inscribed square, mark all points admitting an open $45^\circ$ cone missing the closed Jordan disk. A gap is an open arc between these marks containing no mark.

In the diagonal count of L104 with a bad right vertex, **at most one gap** can give a nonzero contribution. This applies to isolated refinements before summing and also holds for signed counts. That gap must have diameter strictly greater than $(\sqrt2-1)$ times the curve diameter and contain the first projection of a charged side component from L101.

## Argument

A nonzero diagonal term needs a nonzero incident term. Prescribing the other endpoint of this side gives a connected family covering the complementary arc. At that endpoint an inward adjustment of the right vertex supplies two interior points related by a quarter-turn.

L101 then forces two contributing gaps to share an endpoint. Both families must collapse there. This would make every sufficiently near point on either side a bad right vertex in shrinking contacts. Maximizing a linear coordinate near the common endpoint produces points with a local empty cone, contradicting the lifted angle test.

## Scope

The result also holds if only supports are marked, or for any intermediate closed set of marks. It leaves the parity in one possible gap unresolved. If every gap fails either necessary test, the bad diagonal count vanishes and L104 requires the zero-defect side count to be odd.

[Proof and endpoint analysis, A95](../../experiments/square-peg/lab/notes/onegap.md) · [Exact gap checks](../../experiments/square-peg/lab/ONEGAP.md)
