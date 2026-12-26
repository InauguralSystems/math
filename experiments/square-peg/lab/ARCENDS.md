# A105 · Parallelograms anchored at the ends of an arc

Status: Proof draft

[Mathematical note](notes/arcends.md) · [L128](../../../lemmas/topology/L128-arcends.md) · [Shape tests](SHAPEARCS.md)

Run from the lab directory using Python 3 and the standard library.

```sh
python3 arcends.py examples/arcends.json
python3 arcends.py - < examples/arcends.json
python3 -m unittest -v test_arcends
```

For a proper polygonal arc $[L,R]$, this tool tests the union of the two endpoint conditions
$$
 L\le t_A<t_B<t_Y<t_Z\le R,\qquad
 A+Y=B+Z,\qquad t_A=L\text{ or }t_Z=R .
$$
It finds the connected components of that union, checks whether the endpoint chord occurs again strictly inside the arc and searches each component for six positive shape tests and a square. It uses all ordered parallelograms, including collinear ones for connectivity. The tool does not compute the preferred lift or local degree and does not assume square exclusion.

## Input and output

Supply a simple polygon under `polygon` or `xy`. Integers, finite JSON decimals and fractions such as `"1/3"` are exact. A final copy of the initial point is optional. The required `arc` is a list of **two distinct zero-based vertex indices**, omitting the repeated closing point from the numbering. Follow the input order from the first index through the second, wrapping as needed.

One edge takes one time unit. For clockwise input the checker reverses the polygon at its first vertex and swaps the endpoints of the selected arc to retain its geometric trace. All output clocks are on this counterclockwise polygon. The field `normalized_arc` gives the unwrapped times $[L,R]$ with $0\le L<n$ and $L<R<L+n$ for period $n$.

* `repeated_chord_times` is null exactly when there are no times $L<s<t<R$ with $p(t)-p(s)=p(R)-p(L)$. Otherwise it gives one exact pair $[s,t]$.
* In each component `anchors` records which endpoint conditions occur. The field `both_ends_times` gives a simultaneous witness or null. A component containing both types of anchors must also contain a simultaneous witness.
* `witnesses` gives at most one example for each test that occurs in the component. Each witness gives its own `anchors`, with `A` denoting $t_A=L$ and `Z` denoting $t_Z=R$.
* `cells` counts the ordered edge boxes with a nonempty strict locus, separately on each endpoint face. The counts `planar_cells` and `cells_touching_collisions` record two-dimensional cells and cells whose closures meet a collision. The component vertex counts exclude collisions. The two endpoint faces are glued along their common configurations.

The keys use $w=(Z-A)/(B-A)$. The open rays `i_to_0` and `i_to_infinity` are rectangles with the second side shorter or longer, respectively. The keys `acute_unit_arc` and `obtuse_unit_arc` give rhombi with the indicated angle at $A$. The keys `i_to_1` and `i_to_minus_1` give open straight segments of shapes. The common endpoint $i$ has its own key `square`. The ray to infinity is included as an additional test beyond the bounded arcs of A105.

Each pair $[x,y]$ of coefficients in the witness represents $x+y\sqrt r$ with the shared `radicand` $r$. For time $t$ on edge $j$ interpolate with fraction $t-j$ between vertices $j$ and $j+1$, reducing their indices modulo $n$. The fields `dot`, `area`, `first_squared` and `squared_length_difference` follow [A103](SHAPEARCS.md).

The [demo](examples/arcends.json) wraps from clock 3 to 7 on the pentagon. One component has all six open-arc shapes and no positive square. Its repeated chord has times $45/8,41/6$ and vector $(3,5)$. A test on a different arc has both positive rhombus types and the shorter second side rectangle with only the first endpoint available.

## Why collision faces can be removed

Fix one anchored time. Choose the other three edge indices in nondecreasing order. Intersect the closed box of edge fractions with the two parallelogram equations and the endpoint equation. When two adjacent points use the same edge, also impose the order of their fractions. The checker enumerates possible tight order inequalities as equalities and uses [search.py](search.py) on the resulting systems, retaining just ordered vertices.

On this closed set any collision forces $t_A=t_B$ and $t_Y=t_Z$. Indeed the first equality implies the second by the parallelogram equation and injectivity on a proper arc, and conversely. If $t_B=t_Y$, the equation gives $A=Z$ so all four clocks coincide. The collision locus is therefore a single supporting face, possibly the whole cell. Strict points exist exactly when at least one vertex is strict. Deleting this face leaves a convex set. Shared faces of edge boxes or of the two anchor conditions obey the same argument, so their strict parts intersect exactly when they share a strict vertex. This proves the component calculation and the simultaneous endpoint test.

## Why all anchored cells are covered

Point and segment cells use the exact quadratic solver of [shapearcs.py](shapearcs.py), including identities. Collision points at segment ends have area zero and cannot pass a positive shape test.

A cell with more than two vertices is two-dimensional. Indeed with one fixed vertex, the other three edge directions are nonzero. Their signed columns have rank at least one, and dimension two requires them all to be parallel. Rotate into that common direction and write
$$
       e=B-A=x+i\alpha,\qquad f=Z-A=y+i\beta .
$$
The transverse offsets $\alpha,\beta$ are constant and $x,y$ parametrize the affine solution plane. Given $e,f$ and either fixed endpoint, the whole configuration is determined. If both offsets vanish there is no positive shape. Otherwise each positive $w$ has a unique inverse in the plane by
$$
          x=\frac{\beta-\alpha\Re w}{\Im w},\qquad
          y=x\Re w-\alpha\Im w.
$$

Start at any interior hit and continue its shape along the open test arc towards the terminal point $0,1,-1$ or $\infty$. If the inverse leaves the cell before the terminal point, it meets an edge, which is among the segments between pairs of vertices tested by the checker. A limit in the cell at $0$ or $\pm1$ would force all four clocks equal by order and injectivity, contradicting the nonzero offset. A limit at infinity requires $e=0$, hence $\alpha=0$. In that case every positive rectangle has $y=0$.

One extra linear section covers both this exception and an interior square. With $v$ the direction of the edge carrying $B$, take $v\cdot(f-i e)=0$. It contains every square and, when $\alpha=0$, is exactly $y=0$. Intersect it with the cell by linear interpolation and test the resulting point or segment. Thus `witness_search_complete` covers existence for all seven keys, including higher-dimensional cells, without enumerating every solution. The edge enumeration grows cubically with the number of edges in the chosen arc.
