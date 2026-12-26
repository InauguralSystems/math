# L76 · Endpoint directions with large clockwise sweeps

Status: Proof draft

Depends on: L64, L75

## Statement

Let a positively oriented Jordan curve be covered in parameter by the interiors of proper closed intervals. Suppose at each endpoint of each arc the rest of the arc lies in a closed half-plane through the endpoint. Use the corresponding semicircle of arguments. In chronological order from the initial to the final time of the arc suppose no increase of argument at either endpoint exceeds $\pi/2$. Decreases may reach $\pi$.

There is a counterclockwise inscribed square in traversal order. If all rises at equal positive distances from each endpoint are strictly less than $\pi/2$, the size bound of L75 holds for any finite such cover.

## Argument

Use separate supporting rays at the two ends of each intersection component. An ordered square using a single exterior ray point would have its two neighbors in chronological order with a rise strictly above $\pi/2$. The supporting directions exclude the possibilities with multiple ray vertices. Close the extended arc by a distant polygonal path. During a deformation to the chord the degree of ordered squares meeting the open closing path persists. Comparing total counts gives even parity on the original open arc. Truncate near the marks, approximate and apply the finite cancellation in L75.

## Scope

Each increase is measured in the given semicircle. This condition can permit an arc leaving the slab perpendicular to its chord. The needed cover has yet to be obtained for general Jordan curves.

[Full argument, A53](../../experiments/square-peg/lab/notes/sweeps.md) · [Exact polygonal test](../../experiments/square-peg/lab/SWEEPS.md)
