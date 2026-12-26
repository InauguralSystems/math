# L42 · Squares between two passages

Status: Proof draft

Depends on: none

## Statement

Let two disjoint compact Jordan arcs cross a rectangle of height $H$ from left to right with interiors off both vertical ends. Choose three abscissas $x_-<x_0<x_+$ more than $H/2$ from the ends. In each closed vertical slab $|x-x_i|\le H/2$ let $d_i,D_i$ be the minimum and maximum of the upper ordinate minus the lower ordinate. The two points vary independently within the slab. Assume all three $d_i>0$.

For $i=-,+$ require that both arcs have exactly one point on each vertical line in an open neighborhood of
$$
 [x_i-D_i/2,x_i-d_i/2]\cup[x_i+d_i/2,x_i+D_i/2].
$$
There is a square with two adjacent vertices on each arc and center abscissa in $[x_-,x_+]$ if either
$$
 d_0>\max(D_-,D_+)\qquad\text{or}\qquad
 D_0^2<\min_{i=-,+}\big(d_i^2-(D_i-d_i)^2\big).
$$

## Argument

First treat smooth arcs. A generating function for each passage gives a function of the horizontal center and auxiliary variables. Full critical points give squares. At the ends the single vertical fibers trap the two relevant subarcs between their endpoint abscissas. Ordinary area bounds then control every critical value on either end face.

At the middle test turn on the horizontal offsets continuously. The derivative in this parameter at a constrained critical point is the parameter times the product of two vertical differences. The resulting estimate transports a plane on which the initial function is zero to a set above both end bounds, reversing the sign for the second test. Brouwer degree forces any descending deformation of a complementary cylinder to meet this set. Thus there is a full critical point. Simple polygonal approximation and smoothing give the compact arc result since the two arcs have positive mutual distance.

## Scope

The arcs can double back between the windows and at the middle test. A general winding arc need not supply the separated slabs or the required end fibers.

[Full argument, A19](../../experiments/square-peg/lab/notes/passages.md) · [Polygon test](../../experiments/square-peg/lab/PASSAGES.md)
