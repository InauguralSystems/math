# Testing two passages with repeated vertical-line contacts

**Proof draft** · [A23](notes/returncost.md) · [L46](../../../lemmas/analysis/L46-returncost.md)

This checker permits the passages to double back inside the possible corner windows of [A19](PASSAGES.md). It bounds the areas of subarcs that return to a common vertical line. Passing the corrected test predicts a square with two adjacent corners on each passage and center abscissa between the outer tests.

~~~sh
python3 returncost.py examples/returncost.json
python3 returncost.py - < examples/returncost.json
python3 -B -m unittest -v test_returncost
~~~

## Input and status

Use the [passage format](PASSAGES.md). Give `lower` and `upper` as lists of polygonal vertices. Both simple, disjoint passages span the same horizontal interval, meeting its two end lines only at their endpoints. Either traversal direction is allowed. Give `centers` as three strictly increasing horizontal test coordinates inside that interval. Coordinates may be integers, decimals or quoted fractions. All calculations use rational arithmetic.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft, with `case` equal to `H` or `L` |
| 1 | `inconclusive`, with a list of failed conditions in `reasons` |
| 2 | Invalid input or file error |

An inconclusive result leaves existence undecided. The [segment search](SEARCH.md) checks actual polygonal witnesses independently.

## Reading the results

The tool reuses the validation, slab heights, vertical gaps $d_i,D_i$ and corner windows of [A19](PASSAGES.md). It requires the same strict clearance and positive gaps. The original `a19_case` and `obstructing_edges` are diagnostics. A vertical or leftward edge in a window is allowed here.

For each end $i$ the output `return_bounds` has two entries per passage, one for each window in left-to-right order. Each `bound` is an upper bound on the total area of convex hulls of returns to one common line, uniform over the window. The field `interval` identifies a maximizing pair of consecutive tested levels, with a repeated endpoint for singleton windows. The two product fields show the bounds on that interval. The field `E` sums the four window bounds at this end.

The two margins have units of area. A strictly positive margin, together with the clearance and gap checks, certifies the corresponding case.
$$
 H_{\rm margin}=d_0^2-\max_{i\in\{-,+\}}\{D_i^2+2E_i\},
$$
$$
 L_{\rm margin}=\min_{i\in\{-,+\}}\{d_i^2-(D_i-d_i)^2-2E_i\}-D_0^2 .
$$
The program reports `margins` as `null` if any gap is nonpositive.

## The finite area bounds

Fix a level $s$ in a window. Cut the polygon at its first and last contact with $x=s$, keeping everything between them. Include both ends of any vertical edge on that line. Denote the resulting horizontal and vertical spans by $w,h$ and the two total variations by $V_x,V_y$. With fewer than two distinct contacts take both bounds to be zero.

Each return has its two endpoints on the same line. Its horizontal variation is at least twice its width, because its first coordinate starts and ends at $s$ and visits both extremes. Its vertical variation is at least its height. The return hull fits in its bounding rectangle. For a family of returns with disjoint time interiors the variations add to at most those of the retained path. Consequently the sum of the hull areas is bounded by both
$$
 h V_x/2,\qquad w V_y.
$$
These are upper bounds. The program does not optimize over all possible families of returns.

The finite list of tested levels consists of the two window endpoints and every vertex abscissa in between. Inside any open interval between successive levels the edges meeting the cut remain fixed. Orienting the passage from left to right, its first and last crossings are both rightward. If they coincide there is no return. Otherwise the fixed intervening vertices include one strictly to the right of $s$ and one strictly to the left. Thus $w$ is constant. The first and last edge pieces have horizontal lengths of the form $u-s$ and $s-v$, so $V_x$ is also constant. The vertical coordinates of the two moving cut points are affine in $s$. Therefore $h$ is convex and $V_y$ is affine, since the sign of each edge's vertical displacement stays fixed.

Both products attain their one-sided suprema at interval endpoints. The actual first-to-last path at a tested level contains each limiting path, including extra contacts at vertical edges or tangencies. Hence its products dominate the one-sided limits. The tool first takes the **larger endpoint value of each product separately**, then the smaller of those two bounds for the interval. It takes the largest interval bound over the window. This includes closed endpoint contacts and needs only $O(n^2)$ rational operations for $n$ vertices.

For polygons the exact-level version of [A23](notes/returncost.md) suffices. One can also recover the limiting definition there. Discard zero-area returns. Each remaining interval contains a polygon vertex in its time interior, so the number of intervals is bounded by the number of vertices. As the tolerance shrinks, compactness gives a subsequence with convergent common levels and interval endpoints. The limit is an exact-level family and its hull areas converge, since a polygonal subarc's hull varies continuously with its endpoints.

## Worked example

In the [example](examples/returncost.json), the upper passage meets $x=5$ along a vertical segment and then doubles back. A19 flags edges 1 and 2. The left test has gaps $2,11/4$ and its first corner window is $[37/8,5]$. At $s=5$ the first-to-last span has width $1/4$, height $11/20$, horizontal variation $1/2$ and vertical variation $11/20$. Both products equal $11/80$. This is the only nonzero window bound. The middle gap is 6 and the other end has gap 2. The corrected H margin is $2253/80$.

The [tests](test_returncost.py) independently verify a square of side 6 with center abscissa 15 in this example, and a square of side 2 with center abscissa 14 in the low-gap control. Both controls fail the A19 graph test.
