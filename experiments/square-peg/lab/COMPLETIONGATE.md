# Intersecting a segment with the missing fourth corners

Status: Experimental

~~~sh
python3 completiongate.py examples/completiongate.json
python3 -m unittest test_completiongate
~~~

Supply a simple open `path` or a simple closed `polygon` and a list of
`segments`, each given by two distinct endpoints. Use integers or
rational strings. Each segment is parametrized from 0 to 1.

* `nondegenerate` gives the union of the exact parameter intervals
  where the segment point completes a square of positive side. The
  two `closed` flags say whether each endpoint is included. Each
  component has a witness with the first three clocks on the trace.
* `on_trace` gives the parameters admitting a collapsed square.
  They can also admit positive squares.
* `including_collapsed` gives the union of both sets.

On a choice of three trace edges and one test segment the four
square equations are affine. After cutting by the parameter cube,
project the cell to the segment parameter. To exclude collapsed
squares it suffices to test all segments between pairs of cell
vertices, including singletons. Indeed, each slice at a fixed
parameter is convex. Its vertices lie on edges or vertices of the
original cell. If the side vector vanishes at all those points
it vanishes on the slice. When endpoint side vectors are opposite
multiples the checker removes their single interior cancellation
point before merging intervals.

The [example](examples/completiongate.json) gives a hit at $1/2$,
a full overlap, a miss and a half-open interval $(0,1]$. For the
collar argument of [L213](notes/completiongate.md) it is essential
that the three old vertices be on the original curve. Polygonal
experiments test individual paths. A segment missed on one polygon
cannot certify a passage through arbitrarily thin collars on a limit.
