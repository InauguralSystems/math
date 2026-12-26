# Actual interior contacts in both triangle orders

Status: Proof draft

[A60](notes/orders.md) · [L83](../../../lemmas/topology/L83-orders.md)

[orders.py](orders.py) finds all right-triangle contacts of a polygon for a prescribed directed chord gap. It weights the signed local degrees by whether the missing corner lies inside the polygon. Both chronological orders contribute. No lift or marking test is imposed. The program independently computes a signed-distance winding and can compare with the local degrees of all square labelings, including noncyclic orders.

~~~sh
python3 -B orders.py examples/orders.json
python3 -B orders.py --all --squares - < examples/orders.json
python3 -B -m unittest -v test_orders
~~~

## A noncyclic example

The [sample polygon](examples/orders.json) has five vertices and gap $13/20$. With the default chord $AB$, the positive triangle order $ABD$ gives four contact components and the negative order $ADB$ gives two. Each order has one interior contact of degree $+1$. The signed-distance winding for $AB$ is $-2$.

The [independent square search](SEARCH.md) finds nine geometric squares. Only noncyclic square labelings contribute to the two default comparisons. For $x$ there is one $ACBD$ labeling with local degree $+1$. For $z'$ there are three $ADBC$ labelings with degrees $+1,+1,-1$. In particular both contact degrees are odd on this polygon. A60's parity statements for a hypothetical square-free curve use an additional global hypothesis.

## Input and all six gaps

Use a JSON object with a simple counterclockwise `polygon`, a `gap` $0<h<1$, and optionally `chord` equal to `AB`, `AD`, `BD` or `all`. The optional `status` must be `Proof draft`. Coordinates and gaps may be integers, decimals or quoted fractions. A repeated first point at the end is allowed. Each edge takes an equal fraction of a lap. The `--all` flag uses all three directed chords at the same $h$.

In a direct-similarity frame let $A=0$, $B=1$, $D=i$, $C=1+i$. Thus for a directed $AB$ the targets are $D=A+i(B-A)$ and $C=B+i(B-A)$. For $AD$ or $BD$ use the unique direct similarity taking the corresponding unit vertices to the two boundary points. The table gives the fixed **retained gap** $P\to Q$ and the **complementary arc** $Q\to T\to P$, where $T$ is the third triangle vertex. The last two columns are results on the example.

| Input chord | Gap name | Retained | Threshold | Complement | Interior degree | Square labelings |
| --- | --- | --- | --- | --- | ---: | ---: |
| AB | $x$ | AB | $h$ | BDA | 1 | 1 |
| AB | $z'$ | BA | $1-h$ | ADB | 1 | 3 |
| AD | $z$ | DA | $1-h$ | ABD | −1 | 7 |
| AD | $x'$ | AD | $h$ | DBA | 0 | 2 |
| BD | $y$ | BD | $h$ | DAB | 0 | 2 |
| BD | $y'$ | DB | $1-h$ | BAD | 0 | 4 |

Each `orders` entry solves $p(t)=T_*(P,Q)$ on this complement. A component's `time_pairs` are the successive knots of the graph of the $Q,T$ times, in laps. Times can exceed one to preserve order. The first knot supplies `sample_times` and `vertices`. The checker extends the [A54 affine intersection method](SUFFIX.md) to all six choices. It searches the entire graph for $C$ on **any** part of the trace. A hit supplies a `boundary_square` witness and leaves the affected degree undefined.

The oriented variables are the starting time of $Q$ and the increasing time of $T$. At fixed retained gap the time of $P$ differs from the first coordinate by a constant. For a component the local degree is the change in winding of the complementary arc closed by its chord about $T_*$. Indeed in coordinates normalized by the chord, both endpoint residuals are constant, so the two remaining sides of an isolating rectangle give exactly this difference. The total unweighted degree is zero. The sum over `c_inside` components is `interior_degree`, with `parity` its reduction modulo two.

## Independent winding check

Let $\delta$ denote signed distance, positive inside. For each input chord the field `distance_windings` gives the winding of the pair $(\delta(T_*),\delta(C_*))$ as the chord makes one lap. The ordered pairs are $DC,BC,AC$ for $AB,AD,BD$ respectively. This winding must be the **negative sum** of the two interior degrees for that chord. For $AB$ it is $-M_x-M_{z'}$. For $AD$ at the complementary input gap the two components exchange roles after a geometric relabeling.

No square roots are needed. The checker splits the clock at every endpoint of every time interval or isolated point where a target meets the polygon. It samples the two signs at these events and between consecutive events. On each open interval the pair stays in a fixed open quadrant or on one coordinate half-axis. Replacing the samples by their sign vectors and joining through the interval sample preserves winding by straight-line homotopy in that quadrant or half-axis. A simultaneous boundary hit makes the winding undefined.

## Why the comparison starts at zero

At a retained gap sufficiently close to one the complementary arc is so short that it has at most one bend. A contact requires a bend, since $Q,T,P$ are noncollinear. Write $V$ for the bend. Then $V=Q+r(T-Q)$ or $V=P+r(T-P)$ with $r\ge1$. The corner $C$ is also close to the bend, so the local polygon sector decides membership. Substitution of either expression in the unit frame gives the following strict signs for all $r\ge1$.

| Complement $QTP$ | $\det(V-Q,C-Q)$ | $\det(P-V,C-P)$ | $C$ inside |
| --- | ---: | ---: | --- |
| BDA | − | + | No |
| ABD | + | − | No |
| DAB | + | + | Yes |
| ADB | − | + | Yes |
| DBA | + | − | Yes |
| BAD | − | − | No |

The first three rows have a convex bend, so both left-half-plane tests must hold. The final three have a reflex bend, so either suffices. Thus the weight is constant on all contacts at each such gap. Even when interior contacts remain, their total signed degree is zero. This argument uses finiteness of the polygon to choose the gap uniformly.

## Signed square comparison

With `--squares` each geometric square from [search.py](search.py) receives all four cyclic geometric labelings in the positive order `X,W,Y,Z`. The field `square` is the zero-based search index, `first` identifies the search vertex labeled $A$, and `order` lists chronological labels starting at $A$. Remove $C$ to determine which triangle order applies. Keep the labeling exactly when its retained gap exceeds that row's threshold.

The oriented mixed-degree prism gives the sum of these local degrees in **time-coordinate order** $Q,T,P,C$. This is the report's `time_order`, independent of the chronological position of $C$. Indeed take variables $(e,s,t,\tau,\rho)$ for increasing retained gap, time of $P$, time of $T$, time of $C$ and outward radius. The initial face and $\rho=0$ face both have negative boundary orientation. The change from $(e,s,t,\tau)$ to $(s+e,t,s,\tau)$ has negative determinant. The two negatives cancel. The square residuals used by the search and those of the prism differ by an invertible complex linear change, preserving real orientation.

For an isolated square in four open edges the local degree is the determinant sign. At a polygon vertex the checker uses both incident rays and counts preimages of a small generic target on every incident cone. A backward ray contributes one orientation reversal. For a rational generic direction use $(1,j,j^2,j^3)$, avoiding the image of each singular matrix and the zero-coordinate hyperplanes of each invertible branch. Each exclusion rules out at most three values of $j$. Homogeneity permits an arbitrarily small target with the selected direction. The signed cone contributions sum to the local degree. A final column permutation puts the times in the required order.

Both `signed_sum` and `parity` are checked. An isolated square can have local degree zero. For example on $[(0,0),(4,0),(1,1),(0,4)]$ with $BD$ gap $1/3$, the $y$ comparison has seven retained labelings, three with zero degree. The signed sum is zero. A continuous square family makes the comparison `inconclusive`, as does a square at that order's threshold. The main calculation still handles contact intervals and vertex contacts.

* Exit 0 means all requested contact degrees are defined.
* Exit 1 means at least one requested order has a square at its gap. Other orders still report independently.
* Exit 2 indicates invalid input or a file error. Rational results are strings.

The [tests](test_orders.py) cover all six chronological square orders, local vertex multiplicity, complementary chords, near-one bends and exact gap thresholds.
