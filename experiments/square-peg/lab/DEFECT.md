# Testing a box of errors in the square equations

Status: Experimental

~~~sh
python3 defect.py examples/defect.json --details
python3 defect.py examples/defect-local.json --details
python3 -m unittest test_defect
~~~

Give the simple polygon and a nonempty list of closed clock intervals
under `arcs`. Each pair runs forward, wrapping through the end if needed.
The endpoints must be distinct modulo one lap. Each edge takes one
clock unit. Use integers or rational strings throughout.

Choose P, Q, R, S independently in **one** listed arc, allowing coincidences.
With $m=(P+R)/2$ and $w=(P-R)/2$, the output coordinates are the real
and imaginary parts of $Q-m-iw$ followed by those of $S-m+iw$.
The test box is centered at zero with the given `radius` in each real
coordinate. The default subdivision `depth` is one.

The optional `min_gap` is a nonnegative rational in **area units**.
It discards tuples where the distance of
$f(Q)-f(P)+f(S)-f(R)$ to a multiple of the polygon area is smaller
than the threshold. The primitive uses $(x\,dy-y\,dx)/2$ in the
input coordinates. For nonzero errors the choice of origin can matter.
This is the quantity in L211 (2) before dividing by total area.

For the local test [L212](notes/localdefect.md) use `min_absolute`.
It compares the magnitude of the real alternating primitive sum to
the threshold in the lifted interval, including when the clock wraps.
The two filters are mutually exclusive. An open simple polygonal
`path` can replace `polygon` for the absolute or unfiltered test.
Its intervals are increasing and cannot wrap. Omitting `arcs` on a
path uses the whole path. The [local example](examples/defect-local.json)
gives one affine formula on the box of radius $1/8$, with exact absolute
range $[69/8,75/8]$. The lower endpoint passes the inclusive threshold.

Each choice of four edge pieces gives an affine image of a parameter
cube. The checker uses exact rational arithmetic.

* `covered` means every leaf box is contained in some full-rank image.
  With `--details` the certificate gives four affine clock functions
  per leaf in the original error coordinates. With the gap filter,
  it also gives the affine primitive sum and exact gap range.
* `uncovered` gives a point outside all images. The test includes
  singular cells by intersecting the preimage with the closed parameter
  cube and checking its vertices. When filtering, it uses the entire
  interval of primitive sums on this convex section, since the maximum
  gap may be attained between two vertex values.
* `undecided` leaves boxes for which neither argument succeeded.
  Greater depth can help. The number of boxes can grow by a factor of
  16 per level, and the number of cells is the sum of fourth powers
  of the counts of pieces per arc.

In the [example](examples/defect.json), the 81 cells include 11 singular
ones. Depth zero leaves the box undecided. Depth one gives 16 certificates
covering the box of radius $3/4$. Setting the radius to $9/4$ instead
gives the missing point $(-9/4,9/4,9/4,9/4)$.

For the short-tuple test in [L211](notes/defect.md), make sure every
short clock interval of interest lies in at least one listed arc.
For instance use windows of length twice the target span with starts
spaced at most one target span apart. Use the actual traversal timings
when converting to edge clocks. With `min_gap` set to 7, the
example still covers the box of radius $3/4$. A threshold chosen
too high can discard the phases guaranteed by L211. One missing point
on one polygon is a finite result. The lemma requires a sequence of missing errors tending to zero.
