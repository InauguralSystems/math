# Replacing an edge interval while preserving all squares

Status: Proof draft

[A50](notes/nowhere.md) · [L73](../../../lemmas/analysis/L73-nowhere.md)

[The checker](nowhere.py) finds a safe interval around a marked point of a simple polygon. Within it one can insert the two spiral arms of [A49](INTERLEAVED.md) and keep exactly the same inscribed squares. The output gives rational cut points, a scale and a number of turns achieving a prescribed signed area magnitude on arm $V$.

~~~sh
python3 -B nowhere.py examples/nowhere.json
python3 -B nowhere.py --inventory - < examples/nowhere.json
python3 -B nowhere.py --inventory examples/obtuse.json
python3 -B -m unittest -v test_nowhere
~~~

## Input and example

Supply a JSON object with `polygon`, `p` and `target_over_pi`. The optional `status` must be `Proof draft`. The vertices of the simple polygon may run in either direction, with the first point optionally repeated at the end. The marked point `p` must lie strictly inside an edge. The target $H$ must be positive. Coordinates and target may be integers, decimals or quoted fractions.

In the [example](examples/nowhere.json) the polygon is the right triangle with vertices $(0,0),(12,0),(0,12)$ and $p=(11/2,0)$. The optional inventory gives exactly two squares.

| Squared side | Vertices |
| --- | --- |
| 36 | $(0,0),(6,0),(6,6),(0,6)$ |
| 32 | $(4,0),(8,4),(4,8),(0,4)$ |

The cuts are $(27/5,0)$ and $(28/5,0)$. The scale is $1/20$ and the 400 turns of $V$ give signed area magnitude greater than $\pi$ after straight closure. The first square has a side running through the cut interval. An inscribed square requires only its **vertices** on the curve, so it survives unchanged.

The [obtuse triangle](examples/obtuse.json) from A50 §5 has exactly one square of side $4/5$. At the base midpoint the cuts are at $x=\pm11/250$, the scale is $11/500$ and the turn count is 2067.

## The clearance calculation

Write $K$ for the polygon boundary, $E$ for the chosen edge and $K_0$ for the union of all other closed edges. With $J$ a positive quarter turn, set

$$
 T=\{A+C-B:A,B,C\in K,\ C-B=J(B-A),\quad
 \{A,B,C\}\cap K_0\ne\varnothing\}.
$$

This is the compact set of possible fourth corners, including collapsed triples. In particular $K_0\subseteq T$. Since $p\notin K_0$, membership $p\in T$ gives an actual square with vertex $p$. Conversely any such square gives an admissible triple because its other three vertices cannot all lie on one edge.

The checker starts the polygon just after $E$, traverses $K_0$ and ends with the full edge $E$. It translates all points by $-p$. This lets [attachment.py](ATTACHMENT.md) compute the nearest completion by considering every ordered edge triple except three copies of $E$. Each triple contributes the entire affine image of a box cut by linear equations. Distances are minimized over the separate convex hulls. `closest_edges` gives one minimizing triple in the original zero-based edge numbering, and `hull_relative_to_p` gives its hull relative to $p$.

The triangle has $d^2=\operatorname{dist}(p,K_0)^2=169/8$. One closest completion segment runs from $(0,12)$ to $(6,0)$. Its nearest point differs from $p$ by $(2/5,1/5)$, giving $\operatorname{dist}(p,T)^2=1/5$. Merely checking endpoints would overestimate this distance.

When $p\notin T$ take

$$
 L=\min\{d^2/25,\operatorname{dist}(p,T)^2\}=n/m,\qquad
 \eta=\frac{\lfloor\sqrt{nm}\rfloor}{2m}.
$$

Then $0<\eta^2<L$. No original square has a vertex in $B(p,\eta)$, since such a vertex would lie on $E$ and belong to $T$.

## The replacement

Let $v=(v_x,v_y)$ be the oriented edge vector. The cuts are

$$
 p\pm h v,\qquad h=\frac{\eta}{2(|v_x|+|v_y|)}.
$$

Their distance from $p$ is between $\eta/(2\sqrt{2})$ and $\eta/2$. Both lie strictly inside $E$, whose endpoints belong to $K_0$. Their coordinates remain rational even for irrational edge lengths.

Place the compact A49 arc by the direct similarity $z\mapsto p+\lambda(v/|v|)z$ in complex notation, with $\lambda=\eta/4$. The [A49 checker](interleaved.py) verifies its constants, gives disk radius at most $101\lambda/100$ and chooses $N=\lceil H/\lambda^2\rceil$. The disk fits strictly between the cuts. Connect each endpoint of the compact arc to the corresponding cut using the straight portion of its exterior ray. This centers the cut interval even though the two arm endpoints need not be symmetric. The arm $V$ makes $N$ turns, with radius strictly greater than $\lambda$, so the magnitude of its straight-closure signed area exceeds $\pi N\lambda^2\ge\pi H$. This area refers to $V$ alone.

An old square retains every vertex. A square using an inserted point but no point of $K_0$ is forbidden by A49 on the full straight line outside the replaced portion. If it uses a point of $K_0$ and only one new vertex, that vertex belongs to $T$, impossible in the disk. With at least two new vertices their separation is less than $2\eta$, so the square diameter is less than $2\sqrt2\eta$. A vertex on $K_0$ would then be at distance less than $(1+2\sqrt2)\eta<d$ from $p$. This proves preservation even for continuous families of original squares.

## Output and scope

* Exit 0 means `certified`. The output includes the safe radius and `slot` parameters.
* Exit 1 means `square_vertex`. A separate search fixes a vertex at $p$ and returns a square through it. No slot is supplied.
* Exit 2 indicates invalid input or a file error. Rational results are serialized as strings.

The completion calculation examines a cubic number of edge triples. The optional `--inventory` runs the independent [square search](SEARCH.md) on the original polygon, with up to a fourth power of its edge count in combinations. When `finite_list_complete` is false, the list contains samples of continuous families. Avoiding the sampled vertices alone is insufficient. For example a $10$ by $4$ rectangle permits a replacement at the midpoint of its right edge, while $(7,0)$ on the bottom edge belongs to a sliding square even when the inventory samples miss it.

The [tests](test_nowhere.py) include exact searches before and after removing the open interval, both rectangle cases, rotations, reflection and points arbitrarily close to forbidden vertices. The checker covers a single replacement. Infinite iteration and any regularity claims require the arguments of A50.
