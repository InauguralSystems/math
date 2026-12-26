# Excluding rectangles at one diagonal length

Status: Experimental

~~~sh
python3 -B diamphase.py examples/diamphase.json
python3 -B -m unittest test_diamphase
~~~

Use a simple counterclockwise rational polygon under `polygon`, a positive
`diagonal_squared` $D$ and a `min_gap` $h$ in $(0,A/2]$, where $A$ is
the polygon area. The optional nonnegative integer `depth` is the maximum
number of binary splits along any branch, default $8$. Integers and
rational strings give exact input. JSON decimals are parsed as fractions.

The checker considers all diagonal angles and all orders on the
polygon. In output order $X,Z,W,Y$ it asks for
$$
 X+Z=W+Y,\qquad |X-Z|^2=|W-Y|^2=D,\qquad
 d_A(f(X)+f(Z)-f(W)-f(Y))\ge h.
$$
Here $f$ integrates $(x\,dy-y\,dx)/2$ from the first vertex and $d_A$
is distance to $A\mathbb Z$. A repeated corner would make the two
unordered pairs identical by the first two equalities, giving gap zero.
Thus qualifying corners are distinct and form a rectangle, since their
diagonals are equal and bisect one another.

For the [prescribed-diagonal test](notes/diamphase.md), the input is
the **full** diagonal squared, $D=4r^2$. The threshold is in area
units. To test a lower bound $g_n\ge c$ on this polygon use $h=cA$.
The raw phase above has the opposite sign to the one in the note,
which leaves $d_A$ unchanged.

## Decisions

* `absent` certifies that no such rectangle exists on this polygon.
* `witness` gives an exact rectangle found at a vertex of a tested
  slice. A clock $i+t$ means fraction $t$ along edge $i$ starting
  with edge zero. The last clock may represent the first point with
  primitive $A$.
* `undecided` gives the first surviving box at the depth limit.
  Its edge indices and local parameter intervals use the output
  order above. The two diagonal ranges are for squared lengths.
  A larger depth can help. The checker need not find an existing
  rectangle, especially one with irrational clocks.

The [example](examples/diamphase.json) certifies absence at $D=5/4$
and $h=3/4$ on a $2$ by $1$ rectangle. This diagonal length occurs
on every translated $1/2$ by $1$ rectangle spanning the horizontal
sides. Changing only $h$ to $1/4$ produces an exact witness at
equality. The test concerns just one polygon and one squared length.

## Why the exclusions are safe

First retain all unordered edge pairs whose squared chord range
contains $D$. The chord vectors form the convex hull of the four
endpoint differences. Then consider all unordered pairs of these
pairs, with repetitions allowed throughout. Swapping ends within
either pair preserves the phase and swapping the pairs negates it,
preserving the gap.

On four fixed edges the common midpoint equations are affine in
four clocks. Use integer elimination and the [cube vertex
solver](search.py) to intersect them with a closed clock box.
Every nonempty slice is a bounded polytope. At each vertex some
active box constraints complete the independent midpoint equations
to a full-rank system. Enumerating them covers lower-dimensional
slices as well, including when the midpoint equations have rank one.

The raw alternating primitive is affine on this slice. Its range is
the interval between its vertex extrema. The largest possible gap
is $A/2$ if this interval includes a half-integer multiple of $A$,
and otherwise is the larger endpoint gap. Reject only if this
maximum is strictly below $h$.

For each diagonal separately, its vectors form the convex hull of
their values at the slice vertices. The maximum squared norm occurs
at a vertex. The minimum is zero for a hull containing the origin,
and otherwise comes from a boundary vertex or an orthogonal
projection onto a boundary segment. The [hull routine](directional.py)
also handles a single point or segment. Reject if either closed
range excludes $D$.

For any remaining slice, a vertex meeting all three tests
simultaneously supplies a witness. Otherwise split a free clock
of largest attained span at the midpoint of its current box
interval. Substitution into the linear equations gives two closed
children covering the parent. If the depth limit is reached without
a decision, report the surviving box. Separate ranges can overlap
the targets at different points, so their overlap alone never
establishes existence.
