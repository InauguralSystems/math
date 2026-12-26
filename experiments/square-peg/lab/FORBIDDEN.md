# A104 · Equal-radius angle tests

Status: Proof draft

[Mathematical note](notes/forbidden.md) · [L127](../../../lemmas/topology/L127-forbidden.md)

Run from the lab directory using Python 3.10 or later and the standard library.

```sh
python3 forbidden.py examples/forbidden.json
python3 forbidden.py - < examples/forbidden.json
python3 -m unittest -v test_forbidden
```

Give a simple polygon as `polygon` or `xy` with integer coordinates, finite decimals or rational strings. An optional list `vertices` selects zero-based indices from the input, with a repeated closing vertex omitted. By default all vertices are tested. Either orientation works.

## Interpreting the answer

For a mark $P$ let $M$ be its maximum distance to the polygon. The tool checks the following sufficient tests.

* `no_acute` lists marks with no two different points at the same positive distance $r<M/\sqrt2$ from $P$ forming an acute angle there.
* `no_obtuse` lists marks with no two different points at any equal positive distance from $P$ giving a negative dot product. This test also rejects straight angles.

These are certified subsets of the unavailable sets in A104. A pair witness explains why a sufficient test failed. It need not extend to a rhombus. Each witness includes the squared radius and two clocks. A clock `[k,h,s,r]` means the point on the input edge from vertex $k$ to the next at fraction $h+s\sqrt r$. The radical in a clock is independent of the squared radius.

The `criteria` object lists the applicable sufficient conditions. The alternating indices are in cyclic input order, starting at a mark that excludes an acute angle. The other keys give three marks of each kind or one mark of each kind with a graph neighborhood. All vertices of a simple polygon have such a neighborhood. An empty object is inconclusive. The example in §4 gives `no_acute` at 3 and 9, `no_obtuse` at 0 and 6, and the alternating list 3, 6, 9, 0. No regularity at the four points is needed for this alternating test.

## Why finitely many circles suffice

Center coordinates at the mark. Partition squared radii at zero, $M^2/2$, all vertex values, interior tangencies to edges, and transverse intersections between an edge and another edge rotated by a quarter turn. Include self comparisons. These events are rational.

Between events, the radial branches on each edge stay distinct and vary continuously. A zero dot product between branches requires a quarter-turn intersection since their radii agree. For coincident supporting lines after the rotation, equality persists throughout the interval if it ever holds. Indeed the two points on that line at a given radius are separated by the foot of its perpendicular from the mark, and neither branch can change sides without a tangency. Thus the dot sign on a pair cannot change inside the interval. The tool tests one midpoint and every positive event radius. It uses half-open edges to count each point once.

A branch comes from a quadratic, so a dot product takes the form $m+n\sqrt s$ with $m,n$ in one real quadratic field. For opposite signs compare $m^2$ with $sn^2$ there, using [A102](HALFTURN.md) for a single radical sign. No floating tolerance is used. The straightforward enumeration is intended for small examples.
