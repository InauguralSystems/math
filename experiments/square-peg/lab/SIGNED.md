# Exact signed return costs for polygonal passages

**Proof draft** · [A25](notes/signed.md) · [L48](../../../lemmas/analysis/L48-signed.md)

This test keeps cancellations in the integral of $y\,dx$ between visits to the same vertical line. A passing result predicts a square with two adjacent vertices on each passage and center abscissa between the outer tests. The [example](examples/signed.json) passes even though the [graph test](PASSAGES.md) and [return-area test](RETURNCOST.md) are both inconclusive.

~~~sh
python3 signed.py examples/signed.json
python3 signed.py - < examples/signed.json
python3 -B -m unittest -v test_signed
~~~

## Input and status

Use the [A19 input format](PASSAGES.md). Give `lower` and `upper` as arrays of vertices of two disjoint simple polygonal arcs. The arcs span the same horizontal interval and meet its end lines only at their endpoints. Either traversal direction is accepted. Give `centers` as three strictly increasing horizontal coordinates inside the interval. Use integers, decimals or quoted fractions. Arithmetic is exact and rational outputs are strings.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft, with `case` equal to `H` or `L` |
| 1 | `inconclusive`, with the failed conditions in `reasons` |
| 2 | Invalid input or file error |

A failed test leaves existence undecided. The checker evaluates a sufficient condition. Use the independent [segment search](SEARCH.md) to locate polygonal witnesses.

## Exact signed costs

The checker reuses A19's passage validation, strip height, clearance, slabs and vertical gaps $d_x,D_x$. After orienting each passage from left to right, start its primitive $f$ at zero. On a segment from $(x,y)$ to $(u,v)$ the increment is
$$
 \int y\,dx=(u-x)(y+v)/2.
$$
This also works along any fraction of an edge, using the interpolated endpoint. The sign of horizontal travel matters. At a fixed abscissa $s$, the largest absolute primitive difference between two visits is the maximum minus the minimum of the primitive over **all** contacts. Include visits that leave the slab in between. A vertical segment has constant primitive along its entire length, so its endpoints suffice.

For an end window $J$, let $S_\gamma(J)$ be the largest of these differences over $s\in J$. Only the two window endpoints and vertex abscissas in $J$ need to be tested. Between consecutive such levels the list of intersecting edges is fixed. The derivative of the primitive along a nonvertical edge as a function of $s$ is its ordinate, regardless of the direction of travel. Thus the derivative of a pairwise difference is the height difference of the two points. Distinct crossing edges cannot meet inside the open interval by simplicity. Their height difference has fixed sign, so the absolute primitive difference has its supremum at an endpoint. Limits there are actual contacts. Testing the closed event levels includes vertical segments, isolated tangencies and singleton windows. The computation takes $O(n^2)$ rational operations for $n$ vertices.

For each end, `signed_returns` has two records per passage, ordered by the two windows $[x-D_x/2,x-d_x/2]$ and $[x+d_x/2,x+D_x/2]$. Each record gives the exact cost `S`, an attaining `level`, the number of tested levels, and contacts `minimum` and `maximum` witnessing the primitive spread. The `time` coordinate is the zero-based edge index plus its interpolation fraction in the left-to-right traversal. Ties select the lowest attaining level, the earliest minimum and the latest maximum at that level. Translating the ordinates by $c$ adds $c(s-x_{\rm start})$ to every reading at $s$ and preserves the difference.

The end cost `E` sums the four signed costs. With the same strict clearance and positive-gap checks as A19, one of these two margins must be strictly positive:
$$
 H_{\rm margin}=d_0^2-\max_{i\in\{-,+\}}\{D_i^2+2E_i\},
 \qquad
 L_{\rm margin}=\min_{i\in\{-,+\}}\{d_i^2-(D_i-d_i)^2-2E_i\}-D_0^2.
$$
The `a19_case` and `obstructing_edges` fields are diagnostics. When a slab has a nonpositive gap, `margins` is `null`.

## Worked comparison

In the [example](examples/signed.json), the upper passage doubles back at the left test. Its first corner window is $[9/2,5]$. At $s=19/4$ the five primitive readings in traversal order are
$$
 19/2,\quad151/16,\quad19/2,\quad151/16,\quad19/2.
$$
The first and last readings agree, yet the spread is $1/16$. The exact window maximum is $1/4$, attained at $s=9/2$ and $s=5$. All other window costs vanish.

At $s=9/2$ the first-to-last return alone has convex hull area $7/16$. This makes even the true A23 hull cost too large for its high-gap comparison. The A23 checker uses the upper bound $1/2$. A25 instead uses $E_-=1/4$, yielding
$$
 H_{\rm margin}=(31/10)^2-3^2-2(1/4)=11/100.
$$
The [tests](test_signed.py) verify a square of side $31/10$ centered at horizontal coordinate $271/20$. The low-gap control also fails A19 and A23, passes A25 with margin $21/100$, and has an independently verified square of side $27/10$.

For a comparison on the earlier [A23 input](examples/returncost.json), run `python3 signed.py examples/returncost.json`. Its left end cost falls from the upper bound $11/80$ to the exact signed cost $1/8$. Both tests pass there.
