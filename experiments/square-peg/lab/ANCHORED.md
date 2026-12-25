# Two starting points for whole boundary intervals

Status: Proof draft

[A43](notes/anchored.md) · [L66](../../../lemmas/analysis/L66-anchored.md)

The checker selects two of four marked points on a simple polygon. From either selected point, paths inside or outside the polygon to **any** point of either of two specified boundary arcs incur a cost inside one fixed region. It also computes how much the two ordinary signed areas differ over the whole of each terminal arc.

This is the finite calculation in A43 §§3–5. A convex polygonal hole replaces the open disk so that all integrations remain rational. The proof only uses that each vertical section of the retained region has at most two interval components. The checker makes no inference about nonregularity, infinitely many annuli or inscribed squares.

~~~sh
python3 -B anchored.py examples/anchored.json
python3 -B anchored.py examples/anchored.json --details
python3 -B -m unittest -v test_anchored
~~~

## Input

Use a JSON file or standard input. Coordinates and times may be integers, decimal numbers or quoted fractions. Rational outputs are strings. See the [spiral example](examples/anchored.json).

* `polygon` is a simple polygon in either traversal order, with an optional final copy of the first point. A time $i+t$ denotes fraction $t$ along edge $i$ in the given order, starting at edge zero.
* `anchors` gives four increasing times starting in $[0,n)$ and spanning less than one period of $n$ edges. The full path from the first to the fourth gives the convex hull $H$, which must have positive area. Times above $n$ wrap around.
* Optional `hole` is a convex polygon in either order. Remove its open interior from $H$ to form $K$. The path from the first mark to the fourth must stay out of the open hole.
* `roots` gives two disjoint nondegenerate boundary intervals on the complementary arc. Each is a pair $[a,b]$ with $0\le a<n$ and $a<b<a+n$. These whole arcs must miss $K$. Intersections are tested by clipping each edge to $H$ and checking that any clipped portion is strictly inside the hole.
* Optional `axis` is a nonzero horizontal direction. Its default value `minimum` selects a supporting edge of $H$ whose perpendicular width is least.

The `times` array starts with the four marks and then gives both ends of each terminal arc, in traversal order after the marks. One period is added when necessary. For axis $(u,v)$ the coordinates in `--details` are $X=ux+vy$, $Y=uy-vx$. Integrals are divided by $u^2+v^2$ to restore physical units.

## Integrating the restricted counts

On a generic vertical line order the polygon contacts by height. For a chosen directed arc $E$ between marked times, a gap between consecutive contacts is a transition when exactly one endpoint belongs to $E$. Its sign is the indicator of $E$ at its lower endpoint minus the indicator at its upper endpoint. Interior and exterior gaps alternate, starting with an interior gap.

Retain only gaps whose entire closed segment is in $K$. In particular, a gap spanning the hole is discarded even if its two endpoints lie in $K$. The sums $T_+$ and $T_-$ accumulate signed interior and exterior transitions below a variable height, taking the step at each midpoint. The `interior_sums` matrix gives
$$
 P_K(x,q)=\int_K T_+\,dA
$$
for all eight marked times. The checker counts all pairs separately and tests additivity. Since the terminal arcs miss $K$, moving $q$ along either terminal arc leaves the retained signs unchanged.

Within a vertical slice a retained transition contributes its sign times the length of the part of the slice **above** its midpoint. This includes any higher component of the slice. The checker subdivides at vertex abscissas and crossings between the polygon, hull and hole boundaries. On each resulting horizontal interval the membership tests and orders are fixed. Every retained midpoint is in the same component as its two contacts. The contributing lengths are affine, so evaluation at the middle abscissa integrates them exactly. A second area computation clips the hull against the half-planes of the hole.

With `--details`, each cell gives its interval, retained sections and potentially contributing gaps on the middle line. A contact's rank counts how many of the eight marked positions precede it, starting the traversal at the first mark. Equal-rank gaps are omitted since they contribute to no tested pair.

## Two costs and two areas

Let $h$ be the total length of a slice of $K$ and $N_\pm$ the number of retained transitions on each side. Each transition separates the two marked endpoints on its side as in [A38](GATES.md). The output fields `interior_cost` and `exterior_cost` are the forced weighted costs $\int h N_\pm\,dX$. Since signs alternate in at most two blocks,
$$
 \min_\pm\int h N_\pm\,dX\ge |P_K(x,q)|-2|K| .
$$
The right side is `signed_lower_bound`. Dividing the smaller forced cost by the vertical span of $H$ gives a lower bound on length inside $K$ for either side. The checker reports its square. The limiting statement for intrinsic distances uses A43 §3.

Let $m$ be the smallest absolute $P_K$ between distinct candidate marks. Each candidate's score is the smaller absolute value to the two terminal arcs. At most one candidate per terminal arc scores strictly below $m/2$ against that arc, by additivity. The checker selects two with scores at least $m/2$.

For candidates $a,b$ in order and $q$ anywhere on a terminal arc the straight-closure signed areas satisfy
$$
 A(a,q)-A(b,q)=A(a,b)+\tfrac12\det(b-a,q-a).
$$
The checker compares this with the polygonal shoelace sums. The difference is affine on each terminal edge, so its exact range is determined by the vertices and endpoints. The `area_difference_ranges` field gives the two ranges. Half the smaller distance of these ranges from zero is `area_magnitude_bound`. At each $q$ at least one of the two areas has magnitude at least this large. Which area achieves the bound can vary.

| Exit | Meaning |
| --- | --- |
| 0 | `verified` is true. Checks pass, $m>0$, and the selected pair gives strictly positive signed cost and area magnitude bounds on both terminal arcs. |
| 1 | A check failed or the strict bounds were inconclusive. |
| 2 | Invalid input or file error. |

Among eligible pairs the program prefers ones meeting both strict bounds, then the largest area magnitude bound and then the largest smaller score.

## Example

The [spiral](examples/anchored.json) gives $|H|=154448$, removed area $12$ and $m=312680$. The selected times are 18 and 34. The signed cost bound is 97498 for either starting point, both terminal arcs and both sides. The exact area difference ranges are $[507276,507284]$ and $[504064,510456]$, giving an area magnitude bound of 252032.

The [tests](test_anchored.py) cover clipped and split sections, all orderings of triples, wrapping, reversal, oblique coordinates, exact area differences and independent winding checks on both types of gaps.
