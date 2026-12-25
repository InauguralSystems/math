# L59 · Sharp reach for four paths through a neck

Status: Proof draft

Depends on: none

## Statement

From each tip $(0,\pm h/2)$, $h>0$, take two continuous paths running left and right respectively to $|x|=R$, staying in their closed half-strips. Let their outward vertical departures from the two tip heights be between zero and $k|x|$. For $0<k<1$ the optimal universal reach for an inscribed square is
$$
 R=h\max\left(1,\frac{2(1+k)}{3-k^2},\frac1{2(1-k)}\right).
$$
This guarantees one vertex on each path and a side at least $h$. For $k=0$ the reach is $h/2$. For $k\ge1$ no finite reach suffices.

## Argument

Use Brouwer on four path times and a normalized horizontal center. Temporarily compress the square horizontally to fit the reach. A small penalty on each time forces a corner at zero displacement to use its initial tip even if its path visits that line repeatedly. The opposite endpoint comparisons force equality of the two vertical diagonal midpoints. Cone bounds then give two affine upper estimates for the required reach. Their intersection and the two outer endpoints give the three terms. Three pairs of piecewise linear graphs show sharpness even for a square anywhere in the union.

## Scope

A separate comparison permits four independent starting heights and gives persistence for paths winding near certain nonconvex sets. The nested domains of L51 alone do not guarantee these comparisons.

[Full argument, A36](../../experiments/square-peg/lab/notes/neck.md) · [Exact tests and square search](../../experiments/square-peg/lab/NECK.md)
