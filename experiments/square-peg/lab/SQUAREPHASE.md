# Signed areas at the four vertices of a polygonal square

Status: Proof draft

~~~sh
python3 squarephase.py examples/squarephase.json --details
python3 -m unittest test_squarephase
~~~

Use a simple polygon with rational coordinates, in either orientation.
The [component solver](COMPONENTS.md) considers every traversal order.
The checker integrates $(x\,dy-y\,dx)/2$ by exact rational arithmetic.
It checks the two opposite-side identities of [L209 §6](notes/squarephase.md)
against shoelace sums on the four forward paths closed by their chords.

* `rows` lists isolated squares once per geometric orbit.
* `families` lists the remaining component orbits. The distance
  `gap` of the phase to a multiple of the area, and the corresponding
  fraction `gap_fraction`, are constant throughout the orbit by L209 §7.
  The other data inside `sample` describe just one square.
* With `--details`, clocks run one unit per edge. The four letters
  mark geometric counterclockwise order, starting at the least point
  in lexicographic order. The clock order starts at the same point.
  The signed areas use the input orientation.

The [example](examples/squarephase.json) has 12 isolated squares.
The unit square at clocks $0,3,6,7$ has chord areas $10000,10000,0,0$.
Replacing 100 by $m$ and 99,101 by $m-1,m+1$ respectively gives a unit
square with chord areas $m^2,m^2,0,0$ on a polygon of area $2m^2+1$.
After normalizing area, these squares shrink while their phase
fraction stays maximal at one half. The polygonal limit pinches the
square to a point and fails injectivity. This tests why a bound on
side length alone does not estimate phase across unrelated polygons.

The checker enumerates the available phase distances. It does not
identify the sheaf-theoretic critical value for a limit curve.
