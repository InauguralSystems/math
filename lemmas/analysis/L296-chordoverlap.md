# L296 · Size of the other rectangle side from translated overlaps

Status: Proof draft

Depends on: L287, L288, L292, L295

## Statement

Let $Y(s)$ be the largest companion of side $s$ on a Jordan curve of diameter $D$. When the degree on the superlevel of larger chords vanishes off the records of length $s$, we have $2\Delta(Y(s))\ge\min(s,D-s)$ for the arc modulus of L287. For rectifiable curves the directional variation in overlap area gives a second lower bound using the density of chord lengths. At a unique nondegenerate diameter with regular $C^2$ ends of curvatures $a,b$, even on an infinite-length curve, every sufficiently large $s<D$ has exactly one geometric rectangle and $Y(s)\sim\sqrt{8(D-s)/(a+b)}$.

## Argument

For zero degree construct an approximate inverse on the records using the small intervening arcs. For the overlap estimate, equal records cancel the linear terms in the chord action. Decompose plane loops into simple cycles, retaining the bound on the signed area of each original closed subpath. This controls the absolute degree integral by the largest action jump and the length of the contours. Use coarea and polygonal approximation. At the diameter solve for the midpoints and tilt of two parallel short chords by the implicit function theorem.

## Scope

The density test can fail at individual lengths. The estimate gives no continuation from a rectangle with a long companion to one with a short companion through a square.

[Proof, A267](../../experiments/square-peg/lab/notes/chordoverlap.md)
