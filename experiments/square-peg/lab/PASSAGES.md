# Testing two polygonal passages for a square

**Proof draft** · [A19](notes/passages.md) · [L42](../../../lemmas/analysis/L42-passages.md)

The checker compares the vertical gaps between two disjoint polygonal arcs in three slabs. A passing result verifies the sufficient conditions of A19 with exact rational arithmetic. The draft predicts a square with two adjacent vertices on each arc and a horizontal center coordinate between the two outer tests.

~~~sh
python3 passages.py examples/passages.json
python3 passages.py - < examples/passages.json
python3 -B -m unittest -v test_passages
~~~

## Input and output

Give `lower` and `upper` as arrays of vertices, each in traversal order. Either arc may start at its right end. Both arcs must be simple, disjoint, and span the same horizontal interval $[l,r]$. Each must touch the lines $x=l$ and $x=r$ only at its endpoints. Give `centers` as three strictly increasing horizontal test coordinates inside that interval. Use integers, decimals or quoted fractions.

The program sets `height` to the largest ordinate minus the smallest across both arcs. This is the least strip height $H$ after a vertical translation. There is no need to center the inputs vertically. The output reports the three slab intervals, the height ranges and gaps on each slab, the two end tests' corner windows and any obstructing edges. Rational numbers are printed as strings.

| Exit | Meaning |
| --- | --- |
| 0 | `certified` under the proof draft, with `case` equal to `H` or `L` |
| 1 | `inconclusive` with a list of failed conditions in `reasons` |
| 2 | Invalid input or file error |

A failed sufficient condition leaves existence undecided. For example, two long horizontal segments at constant separation fail both strict inequalities even though they admit a family of squares.

## Exact checks

The two outer centers must clear the strip ends by strictly more than $H/2$. In each closed slab $[x-H/2,x+H/2]$, the checker includes every vertex inside the slab and interpolates every edge that crosses a slab boundary. This includes return visits and both ends of vertical segments. For the two resulting ordinate intervals $[a_1,a_2]$ and $[b_1,b_2]$, the checker computes
$$
 d_x=b_1-a_2,\qquad D_x=b_2-a_1.
$$
All three $d_x$ must be strictly positive.

At each outer test with a positive gap, both arcs must be single graphs in open neighborhoods of the two closed intervals
$$
 [x-D_x/2,x-d_x/2],\qquad [x+d_x/2,x+D_x/2].
$$
After orienting each arc left to right, the checker flags any vertical or leftward edge whose horizontal projection touches either interval. Indices in `obstructing_edges` start at zero in this orientation. Even a single endpoint contact matters because the graph property must hold on an open neighborhood. If there are no such edges, finiteness gives a slightly larger neighborhood with only rightward crossings. Each vertical line there is met exactly once, since a second crossing would require a return. Reversals elsewhere are allowed.

The output `margins` gives the two differences
$$
 H_{\rm margin}=d_0-\max(D_-,D_+),\qquad
 L_{\rm margin}=\min_{i\in\{-,+\}}\{d_i^2-(D_i-d_i)^2\}-D_0^2.
$$
One must be strictly positive in addition to the preceding checks. The first has units of length, the second units of area.

## Worked examples

The [supplied example](examples/passages.json) has height $25/4$. Its upper arc doubles back inside the left slab, between the possible corner windows. Both arcs double back in the middle slab. The exact gaps are

| Center | $d_x$ | $D_x$ |
| --- | --- | --- |
| 6 | 2 | $5/2$ |
| 16 | $39/8$ | $25/4$ |
| 26 | 2 | $137/64$ |

The left corner windows are $[19/4,5]$ and $[7,29/4]$. The margin in case H is $19/8$. An independent [segment search](SEARCH.md) finds a square with horizontal center $12099/707$.

For case L, the following input gives height 4, end gaps 4 and middle gap 2. The L margin is 12.

~~~json
{
  "lower": [[0,0],[32,0]],
  "upper": [[0,4],[9,4],[13,2],[19,2],[23,4],[32,4]],
  "centers": [6,16,26]
}
~~~

The [tests](test_passages.py) cross-check both cases using `search.search` with `Q` and `P2` on the lower arc and `T` and `P1` on the upper arc. This asks for the indicated adjacent pairs. The passage checker itself tests the hypotheses only. Use the segment search for actual polygonal witnesses.
