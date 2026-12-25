# Widths and vertical fibres of nested convex polygons

Status: Proof draft

[A33](notes/width.md) · [L56](../../../lemmas/analysis/L56-width.md)

The checker uses rational arithmetic to test finitely many convex polygon snapshots. It verifies their nesting and aspect ratios, then measures one block in a common frame along a starting diameter. It makes no inference about interpolation between samples, a continuously moving point, or the existence of a square.

~~~sh
python3 -B width.py examples/width.json
python3 -B width.py - < examples/width.json
python3 -B -m unittest -v test_width
~~~

## Input and results

Supply `snapshots` as a list of at least two polygons in chronological order. Each polygon is a list of vertices around its boundary. Either direction and a single closing copy of the initial vertex are accepted. Use integers, decimals or quoted fractions for coordinates. Consecutive collinear edges are allowed if they move forward along the boundary. The optional `block` is a pair of strictly increasing zero-based indices, inclusive. It defaults to the whole list.

~~~json
{
  "snapshots": [
    [[0,0],[1000000000,0],[1,1]],
    [[0,0],[2000000000,0],[2,2]]
  ],
  "block": [0,1]
}
~~~

The checker accepts contact between nested boundaries. Each inclusion records `strict` separately. A failed containment includes a vertex outside an oriented edge of the proposed outer polygon. Rational outputs are strings. Squared lengths and squared ratios preserve exact comparisons even when the lengths are irrational.

| Exit | Meaning |
| --- | --- |
| 0 | `verified` is true for the finite checks |
| 1 | The input is valid and one or more checks fail |
| 2 | Input, polygon validation or file error |

Nesting and the aspect condition apply to the entire list. The growth and common-frame checks apply only to the selected block.

## Diameter, minimum width and area

After normalizing to counterclockwise order, the program checks that every vertex lies in the closed left half-plane of every directed edge. Together with distinct vertices and positive area, this verifies that the supplied order traverses the convex boundary. It also allows exact containment tests by checking all vertices of one polygon against the other's edges.

The Euclidean diameter $D$ is the maximum vertex-pair distance, by convexity. The minimum width $B$ is the minimum distance between parallel supporting lines over all directions. A minimum occurs normal to an edge. Between consecutive changes of the two supporting vertices the width is the dot product of a fixed vertex difference with a rotating unit normal. Its second derivative in the angle is the negative of the positive width, so it has no interior minimum on such an interval.

For each directed edge $ab$, the squared width in its normal direction is
$$
 \frac{\big(\max_{p\in K}[b-a,p-a]\big)^2}{|b-a|^2},
$$
where $[u,v]=u_xv_y-u_yv_x$. The checker reports a minimizing `width_edge` and `opposite_vertex`, as well as a `diameter_pair`. The aspect test is $D^2\ge10^{18}B^2$. Shoelace area is checked against $|K|\le DB$ by squaring. Indeed a rectangle aligned with a minimizing normal encloses $K$ with dimensions $B$ and at most $D$.

## One block in a fixed frame

Use subscripts $s,t$ for the first and last snapshots of the block. Both growth checks compare squared ratios with 4. Nesting then bounds every intermediate diameter and width by the corresponding final values. Choose a diameter $pq$ of $K_s$, with ties broken lexicographically, and let $v=q-p$. The program works with scaled orthogonal coordinates
$$
 U(z)=v\cdot(z-p),\qquad V(z)=[v,z-p].
$$
Both physical coordinates are multiplied by $D_s$. This avoids taking any square roots.

For a snapshot $K_i$ let $h_i$ be its physical vertical span. Both $p$ and $q$ lie in $K_i$. Joining them to a highest and a lowest point gives two triangles in $K_i$ with disjoint interiors, allowing a zero area on one side. Their summed area is $(\max V-\min V)/2$. The program checks the chain
$$
 \frac{D_s h_i}{2}\le |K_i|\le |K_t|\le D_tB_t\le4D_s B_s
$$
and directly compares `vertical_span_squared` with the reported `span_limit_squared` of $64B_s^2$.

A vertical fibre is the intersection with one line of constant $U$. Its length is the top minus the bottom $V$ coordinate divided by $D_s$. Between successive vertex abscissas both endpoints vary affinely, so a maximum occurs at a vertex abscissa. All such levels are tested, including both ends of vertical edges. The output gives `max_fibre_squared`, the maximizing `scaled_abscissa` and two `fibre_endpoints` in the original coordinates.

For every direction the longest parallel chord has length at least $B_i$. To see this, the support function of the convex difference body $K_i-K_i$ at a unit vector is the width of $K_i$ in that normal direction. It is at least $B_i$ everywhere. The supporting half-plane description therefore puts the closed disk of radius $B_i$ in $K_i-K_i$. A vertical vector of length $B_i$ is a difference of two points in $K_i$, as required. The checker compares the maximum fibre length against both $B_i$ and $h_i$.

## Scalene example

The [example](examples/width.json) has three strictly nested scalene triangles. Their three squared side lengths are distinct in every snapshot, so none has a reflection line. The diameter direction changes after the first snapshot. The initial diameter is $2\cdot10^9$ and the initial minimum width is 1. The last triangle has vertical span 2 in that frame. Its longest vertical fibre runs from $(700000000,-117/320)$ to $(700000000,8/5)$, with length $629/320$. This is strictly larger than its minimum width.
