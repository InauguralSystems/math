# Strictly obtuse ordered pairs at the ends of an arc

Status: Proof draft

Run from this directory with Python 3.10 or later.

```sh
python3 strictpair.py examples/strictpair.json
python3 -m unittest test_strictpair
```

The checker decides [L198, equation (2)](notes/strictpair.md) on the
continuous edges of a simple counterclockwise polygon. Supply a
`polygon` and a list of `arcs` as in [the example](examples/strictpair.json).
Clock $j+u$ is fraction $u$ along edge $j$, numbering from zero. Use
integers or rational strings for clock values. The end clock is lifted
past the start, adding one period when necessary.

For `first`, start at $E=A$ and read the arc forward. For `last`,
start at $E=B$ and read it backwards. Each witness gives the clocks of
$P,T$ in reading order, the determinant and dot product of $P-E,T-E$,
and $|P-E|^2-|T-E|^2$. The determinant in the original coordinates
must be positive at $A$ and negative at $B$. The dot product must be
negative and the squared length difference positive in either reading.
A null witness excludes that end.

| Example arc | First end | Last end |
|---|---|---|
| $1/4$ to $7/4$ | excluded | excluded |
| $1/4$ to $23/4$ | witness | excluded |
| $3/4$ to $15/4$ | excluded | witness |
| $19/4$ to $13/4$ through zero | witness | witness |

On the third arc a vertex search, even including the cuts, misses the
last-end witness. All example cuts lie in open edges and admit interior
tangent disks. For arbitrary inputs the calculation checks only the
ordered pairs. It does not check disk contact, the arc integer, or the
four-point conclusion of L198. The polygon itself can contain squares.

## Why open intervals suffice

For each ordered pair of edges, translate $E$ to zero and write
$P=p+su$, $T=v+tw$. All tests are strict. A successful pair at an
edge end can therefore be moved into edge interiors in the same order.
When both points use the same edge require $s<t$.

At fixed $t$ the angle tests, order and edge bounds intersect in an
open interval given by inequalities $a(t)s+b(t)>0$. Both coefficients
are affine. On a nonempty interval the squared length difference is
convex in $s$, so its supremum occurs at one of the two ends of the
closure. If positive, bisection toward that end finds a strict witness.

As $t$ moves, isolate zeros of nonzero slopes, constant-in-$s$ tests,
pairwise boundary determinants and the squared length difference at each
candidate end $s=-b/a$ after clearing $a^2$. These polynomials have
degree at most four. [Sturm isolation](rootcuts.py) separates distinct
roots and handles shared roots. Between consecutive cuts the interval
and length tests have constant outcomes. Identically zero expressions
remain ties. A successful pair persists for a neighborhood of $t$, so
one rational sample per open interval suffices even at multiple roots.
