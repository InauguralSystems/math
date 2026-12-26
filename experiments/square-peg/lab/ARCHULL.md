# Testing the convex hull of a moving forward arc

Status: Proof draft

[Proof A136](notes/archull.md) · [L159](../../../lemmas/topology/L159-archull.md)

```
python3 archull.py examples/archull.json --details
python3 -m unittest -v test_archull
python3 review.py --archulls archulls.pdf
```

Give a simple counterclockwise rational `polygon` and at least three vertex indices as strictly increasing zero-based `marks`. Start at a mark and its successor, advance the second endpoint to the next mark, then the first endpoint to the previous position of the second. Repeat cyclically.

With forward chord $a,d$, compute the added points $b=a-i(d-a)$ and $c=d-i(d-a)$. The [example](examples/archull.json) checks 22 edge moves on 30 intervals of fixed determinant signs. A pass certifies a positive cyclic square as in L159. A failure gives a rational parameter, the ordered square $(a,b,c,d)$, and the forward arc hull containing both $b,c$ strictly. Only $a,d$ are required to be on the curve in this obstruction.

## Why rational samples suffice

On one edge move the hull is the convex hull of a fixed polygonal chain together with a single affine point $z(t)$. For a moving first endpoint the chain begins at the **end** of that edge. For a moving last endpoint it ends at the **start**. All three moving points $z,b,c$ are affine in $t$.

Retain the extreme points of the fixed chain. Track turns of each fixed pair with $z$ to detect changes of hull edges. For each candidate edge, fixed or joining a fixed point to $z$, also track the turn with each target. These are polynomials of degree at most two. On each complementary interval of their roots the hull membership decisions are constant. Identically zero turns stay zero. Strict simultaneous membership is open in $t$ by continuity of convex hulls and their support functions, so an isolated breakpoint cannot be the only obstruction.

After removing rational roots and normalizing quadratics to monic form, distinct irreducible polynomials have disjoint root sets. Separate the remaining roots by successively finer dyadic cells, with exact integer parts in each quadratic field. The test suite includes roots separated by less than $10^{-39}$, a cyclic shift of the clock origin, and an independent square search.
