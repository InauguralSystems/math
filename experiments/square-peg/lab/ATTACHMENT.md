# Attaching the first square-free spiral

Status: Proof draft

[A47](notes/attachment.md) · [L70](../../../lemmas/analysis/L70-attachment.md)

This checker takes a simple polygonal arc, tests the whole arc for squares, and computes exact separation distances for attaching one scaled spiral at its tip. The output gives its scale and number of turns. It does not discretize the spiral or certify a second attachment.

```sh
python3 -B attachment.py examples/attachment.json
python3 -B attachment.py - < examples/attachment.json
python3 -B -m unittest -v test_attachment
```

## Inputs and geometry

Supply an ordered list `arc` of at least two distinct endpoints and any intervening vertices, and a positive `target_over_pi`. Coordinates and target may be integers, decimals or quoted fractions. The checker rejects zero-length edges, overlaps and extra intersections. There is no automatic closing edge.

Let $K$ be the supplied arc, $p$ its last point and $K_0$ its part up to and including the start of the last segment. For a single segment $K_0$ is its initial point. Write $J$ for the positive quarter turn. Define

$$
 T=\{A+C-B:A,B,C\in K,\ C-B=J(B-A),\ \{A,B,C\}\cap K_0\ne\varnothing\}.
$$

All ordered triples are allowed, including repetitions. Thus $K_0\subset T$ via collapsed triples. In any square with just one new vertex and at least one old vertex on $K_0$, the three old vertices can be enumerated in counterclockwise order starting just after the new one. The new point must lie in $T$.

## Exact computation

[search.py](search.py) checks $K$ with all four corner assignments ranging over the entire arc. If it finds a square, the output gives a witness. Otherwise [annuli.py](annuli.py) computes $d^2=\operatorname{dist}(p,K_0)^2$ using endpoint and interior segment minima.

For each ordered edge triple except three copies of the last edge, the three segment parameters lie in the unit cube. The two real equations in $JA-(I+J)B+C=0$ cut out a convex polytope. The solver from [search.py](search.py) enumerates its vertices using an extra parameter fixed at zero. This includes rank-deficient systems and contacts on box faces. Since completion $A+C-B$ is affine, the convex hull of the completed vertices is its entire image for this triple. [directional.py](directional.py) computes the squared distance from the tip to this hull, including possible nearest points inside a segment. Taking the minimum over the individual hulls gives $\operatorname{dist}(p,T)^2$. The number of edge triples is cubic in the number of edges. The preliminary square search can inspect a fourth power of that number in combinations.

The output reports one minimizing triple in `closest_edges` with zero-based indices and the corresponding hull relative to $p$. For a single input segment the computation prepends a constant edge at its initial point to represent $K_0$.

## Scale and area

The rational radius $\eta$ satisfies $0<\eta^2<\min(d^2/25,\operatorname{dist}(p,T)^2)$. The checker chooses $\lambda=\eta/4$ and the smallest positive integer $N$ with $N\lambda^2\ge\mathtt{target\_over\_pi}$. To interpret the output, write $e$ for the complex unit vector from $p$ toward the preceding vertex. The attached arc is

$$
 p+\lambda e\left[(1+\exp(-10\exp(t)))e^{it}-(1+\exp(-10))\right],
 \qquad 0\le t\le 2\pi N.
$$

It starts at $p$, stays within $3\lambda<\eta$ of $p$, and places the old terminal segment on the compatible ray of A46. The area of the spiral alone after straight closure is strictly greater than $\pi N\lambda^2$. This interpretation uses the proofs of A46 and A47.

In the [example](examples/attachment.json), the path traces almost three sides of a square of side 10. The tip is $(1/10,10)$. An ordered triple $(1/20,0),(10,0),(10,199/20)$ has completion $(1/20,199/20)$, giving the computed minimum squared distance $1/200$. The nearest point lies in the interior of a completion segment. The checker returns $\eta=7/200$, $\lambda=7/800$ and $16794$ turns for an area target of $9\pi/7$.

Exit 0 means `certified`, exit 1 means `contains_square`, and exit 2 indicates malformed data or a file error. Rational quantities are strings.
