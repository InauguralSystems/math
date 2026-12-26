# Marked triples and diagonal crossings

Status: Proof draft

[A55](notes/marked.md) · [L78](../../../lemmas/topology/L78-marked.md)

[marked.py](marked.py) computes two crossing parities on a simple polygon. It uses [A54's contact solver](SUFFIX.md) to find every ordered right triangle at a fixed clock gap. At each diagonal crossing it tests whether **all four** chronological triples lift to the preferred sheet. The optional [square search](SEARCH.md) independently enumerates short labelings and checks the resulting parity.

~~~sh
python3 -B marked.py examples/marked.json
python3 -B marked.py --squares - < examples/marked.json
python3 -B -m unittest -v test_marked
~~~

## Example and input

The [example](examples/marked.json) has nine edges and gap $9/16$. It illustrates why the words matter. The 14 contact components all have marked base triples. Two components each have three diagonal crossings, of which just one is retained. On one of these components the ordinary suffix winding is $-1$ and the retained outward parity is zero.

| Count at gap $9/16$ | All labelings | Marked labelings |
| --- | ---: | ---: |
| Positive short square labelings | 30 | 29 |
| Outward degree modulo two | 0 | 1 |

The single excluded labeling has span $661/1188$. Its `AXD` and `BXD` words are both `B`. At gap $9/10$ on this same polygon four contacts have base word `ba`. Of 73 short labelings, 66 are marked. In the convex [A54 example](examples/suffix.json) all six contacts and their hits are marked.

The JSON fields are `polygon`, `gap` and optionally `status` set to `Proof draft`. Supply a simple counterclockwise polygon as a list of coordinate pairs. A repeated first point at the end is optional. Coordinates and the gap may be integers, decimals or quoted fractions. The gap $h$ lies strictly between zero and one. Each edge takes an equal fraction of a lap, including collinear subdivisions. Times in the report are in laps and may exceed one to preserve order across the clock origin.

## Reading the words

Write $p$ for the traversal. For each chronological triple $P,Q,R$, follow the shape

$$
 z=\frac{Q-P}{R-P}\in\mathbb C\setminus\{0,1\}.
$$

Start with $Q_0,R_0$ immediately after $P$ on the same edge so that $z=1/2$. With $P$ fixed, move $R_0$ to $R$ along the polygon, then move $Q_0$ to $Q$. Both moves preserve strict chronological order. On each edge the sign of the imaginary part is the sign of the affine determinant $\det(R-P,Q-P)$. At a real shape the dot product $(R-P)\cdot(Q-P)$ locates the cut by comparison with $0$ and $|R-P|^2$. The first move cannot produce a real shape above one because that would place the moving point inside the initial segment $PQ_0$.

A downward crossing of $(-\infty,0)$ contributes `a`, and an upward crossing of $(1,\infty)$ contributes `b`. Uppercase denotes inverse. Across a collinear run, even across the switch between moves, the entry and exit sides determine the crossing. A real run cannot change cuts because the two punctures are avoided. The checker uses [free reduction](word.py) to cancel adjacent inverse letters. An empty word indicates a marked triple. The `canonical` field on a hit or square labeling means all four words are empty.

## Contacts and degrees

A component's `time_pairs` are the consecutive knots $(s,t)$ of its contact graph. The sample at its first knot has

$$
 a=p(s),\quad d=p(s+h),\quad b=p(t)=a-i(d-a),\quad c=d-i(d-a),\qquad s<t<s+h.
$$

On the suffix from $b$ to $d$, intersect $x=p(v)$ with the ray $x-a=\rho(c-a)$ for $\rho>0$. Each `hits` entry records a whole connected intersection, including an isolated point, tangency or overlapping segment. On a segment the endpoints in `rho_endpoints` follow traversal order. Injectivity makes $\rho$ monotone there. The determinant $\det(c-a,x-a)$ gives `crossing` equal to $+1$ from negative to positive, $-1$ in reverse and $0$ for a touch.

For each hit the program evaluates the words of $ABX,ABD,AXD,BXD$ at its first time. Here the capital letters denote the corresponding points after normalization by $(z-a)/(d-a)$. All four shapes avoid both cuts along the hit, so one evaluation suffices. At $\rho=1/2$ the collinear triple $BXD$ has shape $1/2$, safely between the cuts.

* `total_parity` counts retained crossings on the whole ray modulo two. The checker verifies that it equals one precisely when `ABD_word` is empty.
* `inward_parity` and `outward_parity` count retained crossings with $0<\rho<1$ and $\rho>1$ separately. The signed outward count before filtering is also checked against A54's `suffix_winding`.
* `inward_mod2` and `outward_mod2` weight those parities by the component's `signed_degree` and sum modulo two. The unfiltered result is `unmarked_D_mod2`.

[A55](notes/marked.md) explains why the two parities are constant on a connected contact component with no square at this gap. A54 checks the **entire** component for a missing corner on the suffix. If any square occurs there, even an unmarked one or one away from the sample, the checker conservatively leaves the affected split and both global degrees undefined.

## Independent comparison and limits

With `--squares`, the program runs [search.py](search.py) and examines each cyclic choice of first vertex in the positive geometric order `X,W,Y,Z` of that search. It requires the same forward order on the polygon and first-to-last span strictly below $h$. In `short_labelings`, `square` is the zero-based search index, `first` is the starting search label, and the four times are relabeled $A,B,X,D$ for the word calculation. Several labelings of one square can contribute.

A verified comparison checks both the raw and marked short-labeling parities against the two outward counts. The comparison is `inconclusive` for a continuous family of squares, a counted square with a vertex at an edge endpoint, or a square at the specified gap. In that case the list is diagnostic and `canonical_short_parity` is null. These finite checks do not establish the existence of a marked square on an arbitrary Jordan curve.

* Exit 0 means `computed`, including when the optional comparison is inconclusive.
* Exit 1 means `square_at_gap` with a boundary witness.
* Exit 2 indicates invalid input or a file error. Rational outputs are strings.

The [tests](test_marked.py) cover cut transport, tangencies, overlaps, a square inside a contact family, nonempty words and exact comparisons on either side of a span threshold.
