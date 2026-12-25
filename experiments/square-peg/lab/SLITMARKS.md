# Slit tests on a square · A101

Status: Proof draft

From the lab directory run

```sh
python3 slitmarks.py examples/slitmarks.json --audit 3
python3 -B -m unittest test_slitmarks
```

Give a simple polygon in `polygon` or `xy` and four boundary `times` in geometric square order A,B,C,D, counterclockwise. Vertex zero has clock zero, each edge takes one unit, and a closing vertex may be repeated. Numbers and quoted rational fractions are accepted. Use `-` for standard input. The program reads the boundary positively, reversing the clocks for clockwise input. The prescribed square must occur in cyclic or reverse cyclic order.

## Reading the output

For each omitted vertex, take the three remaining points in increasing clock order. The [triple routine](MARKED.md) reads the two outer intervals of the real axis of the shape plane. Insert a middle crossing whenever needed to alternate upper and lower half-planes, starting in the lower half-plane and ending on the side given by the triangle orientation. The three intervals correspond to which point is in the middle when the points become collinear. A vertex passes its slit test precisely when its letter is absent from the reduced itinerary.

Signed crossing counts give the lifted angle corrections. For each reading the last correction is computed independently at two vertices, and all five are checked against the rotation at the next side. A reading is retained when its tuple is on the two lines of [A101](notes/slitmarks.md) and both endpoint tests pass.

The example reads A,D,C,B on the curve. Its four tuples start at zero and rotate through the special negative orbit in A101 §4. The retained sides are AB, BC and DA. These are geometric tests on one actual square. They do not compute the short-gap degrees of an approximation.

## Formal check

The optional audit ranges over the positive and negative rotation orbits starting at Vⱼ for |j| up to the given bound. The positive origin uses a separate quotient argument. The negative orbit starting at V₁ is already represented by zero. For each orbit the checker enumerates the eight endpoint test bits, keeps the two transfers of §4 and enumerates the nonempty even sets of contributing readings allowed by endpoint availability. Every retained sum must be even. At bound three there are 388 patterns across 12 orbits. The finite audit checks the cancellation logic and makes no claim of geometric realization.
