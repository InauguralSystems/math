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

## Signed windows at a clockwise angle

Run `python3 -B diamphase.py examples/clockwise.json` for the
[clockwise example](examples/clockwise.json). Replace `min_gap`
by `clockwise_window` with endpoints $0<l\le h<A$. This mode
considers only nonsquare rectangles. It chooses the labeling in
[L252](notes/tworectangles.md) for which $u=X-Z$ rotates clockwise
by a strictly acute angle to $v=W-Y$. It requires
$$
              (-B\bmod A)\in[l,h],\qquad
        -B=f(X)+f(Z)-f(W)-f(Y).
$$
Use ordinary area units and the full squared diagonal. In L252
the variable $r$ denotes the **squared** half-diagonal, so $D=4r$
before scaling. The window tests the primitive alone. The extra
term $-r\beta$ in that note tends to zero on shrinking scales.

The report's `min_gap` is the implied lower bound
$\min(l,A-h)$. On a witness the points and clocks are relabeled
in clockwise diagonal order, and `clockwise_residue` gives the
representative in $[0,A)$. An unresolved box keeps its original
edge order, before relabeling.

For any initial order write $d=u\cdot v$ and $k=\det(u,v)$.
If either vanishes, the diagonals give a square or a repetition.
Reversing one diagonal changes both signs. Exchanging diagonals
negates $k$ and the phase. Thus the required phase is the original
one multiplied by $-\operatorname{sign}(dk)$. Bound each possible
sign by pairing the first vector at **every** slice vertex with the
second at **every** slice vertex. By bilinearity this bounds the
value on the entire slice, including its interior. Keep all sign
combinations. For each, test the signed affine interval against
all period translates of $[l,h]$. Discard only when none intersect.
The independent bounds can give extra survivors.

On the example, $A=2$ and $D=13/4$. The window $[1/4,3/4]$ gives
`absent` after 399 nodes and 29 signed rejections. Replacing it
with $[5/4,7/4]$ gives an exact witness of residue $5/4$. Keeping
the first window and changing $D$ to $5/4$ gives a witness of
residue $1/4$. The polygon itself has squares. This comparison
illustrates information lost by the unsigned gap.

### What an infinite sequence could prove

Suppose simple polygons converge as traversals to a null Jordan
curve with a graph patch. Let $A_n$ be their areas, and choose
$D_n\to0$ strictly above the largest squared diagonal of a square
on each polygon. If the limit is square-free, [L253](notes/graphhalf.md)
and [L252](notes/tworectangles.md) imply that the normalized
clockwise residues include values tending to $\sigma$ and
$1-\sigma$, with $0<\sigma=a/\pi<1/2$ after normalizing the
limit area to $\pi$. Indeed $A_n$ tends to the positive enclosed
area by winding convergence, and rescaling to area $\pi$ multiplies
both the squared diagonal and the primitive by $\pi/A_n$.

Thus for **any** $0<h_n<1/4$ tending to zero, both windows
$$
       A_n[h_n,1/2-h_n],\qquad A_n[1/2+h_n,1-h_n]
$$
must eventually contain witnesses at the same $D_n$. A proof of
absence for either window on infinitely many indices would force
a square. The absent side could change with the index. Neither a
finite run nor an undecided box establishes this condition.

## Corrected area at one fixed diameter

For the [L256 test](notes/sharpcompare.md), run
`python3 -B diamphase.py examples/actionwindow.json`.
Use `min_gap` and `action_window` together. The former retains
the unsigned **primitive** test. The latter is a closed interval
$[l,h]$ of length strictly below $A$, repeated with period $A$.
The endpoints can be negative or cross the period boundary.
Use the same clockwise acute labeling as above and require
$$
     -B-\tfrac14 D\beta\in[l,h]+A\mathbb Z .
$$
Here $D$ is the full squared diagonal and $\beta$ is in radians.
The action and primitive both scale as areas under dilation.

At an actual solution with $d=u\cdot v$ and $k=\det(u,v)$,
$$
      \tan(\beta/2)=\frac{|k|}{D+|d|}\in[0,1].
$$
For each allowed sign combination take outward bounds on this
quotient from the independent ranges above. For arguments above
$1/2$ use
$$
      \arctan x=\arctan(1/2)+\arctan\frac{2x-1}{2+x}.
$$
The [alternating series bounds](actioncross.py) round outward on a
rational grid. Subtract the upper correction from the lower signed
phase and the lower correction from the upper signed phase. Reject
only if the resulting enclosure misses all translates. Accept a
vertex witness only when its entire enclosure lies in **one**
translate. In that case `action_bounds` reports the two bounds
before reduction modulo $A$. A boundary too close for the angle
precision can give `undecided` even at large depth.

In the [example](examples/actionwindow.json) the checker excludes
$[1/2,21/10]+2\mathbb Z$ in 961 nodes. Thus for $D=13/4$ and
primitive gap at least $1/4$, all qualifying clockwise actions
lie in $(1/10,1/2)$ modulo 2. Changing the action window to
$[1/4,1/3]$ finds a witness with primitive residue $5/4$ and
corrected value between $0.29449$ and $0.29450$.

### A sufficient condition from a dense set

Suppose a null Jordan curve of area $\pi$ has a dense set of
positive $r$ in some $(0,r_*)$ with the following property at
each such **fixed** $r$. There are converging polygonal
approximations of areas $A_n$ and tests with

* full squared diagonal $D_n$ with $\pi D_n/(4A_n)\to r$,
* positive primitive threshold $h_n$ with $h_n/A_n\to0$,
* an excluded action window of length $A_n(1-o(1))$, with
  arbitrary location.

Then the curve has a square. Indeed under square exclusion choose
a sufficiently small $r$ in that dense set where the levels in
L256 are strictly separated. This is possible because the strict
set contains an open interval at arbitrarily small scales.
The normalized squared half-diagonals eventually lie in a compact
interval of strict separation about $r$. Thus the two corrected
residues are uniformly separated there.
Both primitive gaps are also bounded below there, since the levels
are close to $a,\pi-a$ and the angular correction is at most
$r\pi/2$. The excluded window would confine both corrected
residues to a complementary arc tending to length zero.

It suffices to prove the property on a dense set within each of
a sequence of open intervals tending to zero. The polygons may
depend on $r$. A test at only one radius, or one shrinking radius
per polygon with no fixed-radius limit, does not give this
criterion. The exact rational checker covers only representable
inputs. The diagonal limit allows rational approximations.
