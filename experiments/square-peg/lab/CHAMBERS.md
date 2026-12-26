# Three boundary arcs of the lifted disk

Status: Proof draft

[A58](notes/chambers.md) · [L81](../../../lemmas/topology/L81-chambers.md)

[chambers.py](chambers.py) classifies the missing square corner relative to one lift of a polygon's interior. It uses the whole-diagonal reference of [A56](FIBER.md) to identify that lift, computes the crossing signs on all three boundary arcs and exhibits the corresponding passages through the far quadrant.

~~~sh
python3 -B chambers.py examples/chambers.json
python3 -B chambers.py - < examples/chambers.json
python3 -B -m unittest -v test_chambers
~~~

## Four states on one polygon

The [example](examples/chambers.json) uses the 14-edge polygon and gap $15/28$ of A56. The three arcs $x,y,z$ run from $A$ to $B$, from $B$ to $D$, and from $D$ back to $A$. The suffix is $y$. The first three numerical columns give the signed crossing counts on the preferred lifts. The final columns describe this example.

| State | $x$ | $y$ | $z$ | Components | Sum of contact degrees |
| --- | ---: | ---: | ---: | ---: | ---: |
| I | 0 | 1 | 0 | 4 | 2 |
| X | −1 | 1 | 0 | 1 | −1 |
| Y | 0 | 0 | 0 | 8 | −2 |
| Z | 0 | 1 | −1 | 1 | 1 |

State I means the preferred lift of the missing corner $C$ is inside this lifted disk. States X, Y and Z put it across the corresponding boundary line. The separate field `c_inside` tests ordinary interior membership in the plane. In this example all four states occur with $C$ inside the polygon.

The first contact has state Z and physical coordinates $A=(0,0)$, $B=(10,0)$, $C=(10,10)$ and $D=(0,10)$. Its two preferred passages are

* $z$ through $(10,13),(13,13),(13,10)$,
* $y$ through $(15,10),(15,13),(10,252/19)$.

The first passage lies strictly inside the convex hull of the suffix. On the diagonal from $C$ outward the preferred $z$ hit at $t=3/10$ precedes the preferred $y$ hit at $t=31/100$. The earlier $y$ hit at $t=1/5$ has nonempty word `d` and lies on a different lift. Contact 9 gives the other double passage, in state X.

## Input and degree convention

Use the [A54](SUFFIX.md) input format. Supply a simple counterclockwise `polygon` and a `gap` strictly between zero and one. An optional `status` must be `Proof draft`. A repeated first vertex at the end is allowed. Use integers, decimals or quoted fractions. Every edge takes the same fraction of a lap.

The fixed `gap` is the forward time from $A$ to $D$, equal to $x+y$. Thus `z_gap` is $1-\mathtt{gap}$. The checker gives the degrees for this fixed $z$ only. It uses [A55](MARKED.md) and A56 to retain contacts with marked $ABD$. Indices are zero-based in the original A55 report. A component's `time_pairs` list records the entire contact graph in laps. `sample` and `sample_gaps` refer to its first knot. The state is constant on a connected component when $C$ misses the whole boundary. The `states` summary gives the number of components, sum of signed contact degrees and parity for each state.

## Computing the preferred words

Normalize as in A56 to $A=0$, $B=-i$, $D=1$, $C=1-i$. Use each of the three rays

$$
 C+t(C-P),\qquad P=A,B,D,\qquad t>0.
$$

The `probe` field specifies $P$. The normalized directions are southeast, east and south, respectively. Each connected hit has a `time_interval` and `t_endpoints`, both in traversal order. Tangencies contribute zero. Across a collinear overlap the entry and exit sides determine a single signed crossing by the determinant rule of A56.

Choose an empty-word hit at `anchor_time` on the **complete** diagonal of the suffix. It can be inward. Compare it to a hit on any arc using a loop from $C$ to the anchor along the diagonal, along the boundary to the hit, then back to $C$ on its probe. For a hit on $x$ travel backward past $B$. For a hit on $z$ travel forward past $D$. In both cases replace the passage through the puncture by a short turn on the interior side of the polygon. This joins the preferred lifts of the two arcs because they bound the same lifted disk.

The program makes one forward trace from the earliest to the latest required time. At each intervening puncture it turns clockwise from the ray toward the preceding point to the ray toward the next. This follows the interior sector of a positively oriented polygon, even at a reflex vertex. Split the turn into angles of at most a quarter turn and join successive points by segments. Use a radius in the maximum norm at most one eighth of each adjacent sample distance and the side scale $L=\|D-A\|_\infty$. For each nonincident edge at Euclidean distance $q$ also bound the radius by

$$
 \frac{q^2L}{8(L^2+q^2)}\le q/16.
$$

This uses only rational squared distances. The turn stays inside the polygon apart from its boundary endpoints. An arbitrarily thin channel needs no numerical tolerance.

Read cut words along this trace as in A56. If the prefix at the anchor is $u$ and the prefix at a hit is $v$, the reduced word $u^{-1}v$ selects the lift, including when the hit precedes the anchor. The empty word gives a preferred hit. The program checks every outward suffix word against A56, verifies equality of signed sums across probes for every arc and word, then uses the empty-word sums in the state table.

## Geometric checks and limits

The field `passages` reports actual parameter intervals and polygon points. For a required arc, take consecutive preferred hits on opposite bounding rays with no intervening hit on either bounding ray. The open interval must stay in a single component of the complement of those rays. Test its midpoint for strict membership in the far quadrant $\Re X>1,\Im X<-1$. This quadrant misses the cuts, so the entire passage has the preferred lift.

For X and Z, `radial_pairs` gives a preferred side hit and a farther preferred suffix hit on each probe. The checker verifies this radial ordering for every preferred side hit, checks the suffix winding about its first point is one and tests strict inclusion of all side-passage vertices in the [suffix hull](directional.py). Convexity extends this last test over the segments.

An extra affine search checks whether $C$ meets **any** of $x,y,z$ anywhere on each marked component, including between sample knots. In that case the checker supplies a `square` witness with its arc and four lifted times. The affected state and global summary are left undefined. Other marked components are still classified. Unmarked triangles are listed by index and excluded from this search. The program makes no global assertion about squares at other gaps.

* Exit 0 means `computed`.
* Exit 1 means `square_at_gap` on a marked contact.
* Exit 2 indicates invalid input or a file error. Rational results are strings.

The [tests](test_chambers.py) cover all four states, reflection exchanging X and Z, near-coincident edges, tangencies and overlaps, and squares on each of the three arcs.
