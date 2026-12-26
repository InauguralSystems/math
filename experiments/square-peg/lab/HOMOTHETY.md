# Two homothetic square levels

Status: Proof draft

[A48](notes/homothety.md) · [L71](../../../lemmas/analysis/L71-homothety.md)

The checker applies the explicit square case of A48 to two polygonal paths near the boundaries of concentric, parallel squares. The optional [square search](SEARCH.md) independently finds a square with one adjacent pair on each path. For general convex bodies the constants in A48 depend on the body. This finite checker uses only the explicit constants for square levels.

```sh
python3 -B homothety.py examples/homothety.json
python3 -B homothety.py --witness - < examples/homothety.json
python3 -B -m unittest -v test_homothety
```

## Input and coordinates

Supply `levels`, a list of two objects giving a positive `radius` and a `path` of at least two vertices. Each consecutive pair defines a straight segment. Every vertex is a pair of coordinates given as integers, decimals or quoted fractions. The two levels can be supplied in either order. Their paths may self-intersect, stop or reverse.

The optional `center` and `axis` default to `[0,0]` and `[1,0]`. Given center $c$, nonzero axis vector $e$ and the positive quarter turn $J$, write a point in frame coordinates as $c+xe+yJe$. The gauge is $g=\max(|x|,|y|)$. A level $g=r$ is the square of side $2r|e|$ centered at $c$ with sides parallel to $e,Je$.

## Certificate

Order the two radii as $r\le R$. The checker requires $r<R<3r$. Set

$$
 h=\frac{\min(R-r,3r-R)}{8},\qquad \eta=\frac{h}{4}.
$$

Each path must have gauge within $\eta$ of its own radius and lifted argument oscillation about $c$ at least $3/2$ turns. Passing both checks certifies a square with squared Euclidean side strictly greater than

$$
 |e|^2 (R+r-2h)^2/2 .
$$

For the [example](examples/homothety.json) the axis is $(2,1)$, the radii are $32,64$ and both paths reach the allowed error $1$. They turn in opposite directions through exactly $3/2$ turns each. The squared side bound is $19360$ in the original coordinates.

The code uses $2g=|x+y|+|x-y|$. Along a straight segment the gauge is piecewise linear, so it suffices to test its endpoints and any crossings of $x=\pm y$. The minimum can occur strictly inside a segment. The [angle routines](annuli.py) use exact determinants and dot products to compute `floor_twelfths`, the floor of twelve times the lifted oscillation in turns. It must be at least 18. If a path reaches the center its angle is undefined and the test fails.

## Output

Exit 0 means `certified`. Exit 1 means `inconclusive`. Check `ratio_ok`, `gauge_ok` and `angle_ok` to locate unmet conditions. Failure of these sufficient tests does not exclude a square. Exit 2 indicates a file or input error. Rational values are strings.

With `--witness` the independent search uses the inner path for $X,W$ and the outer for $Y,Z$. The counterclockwise order is $X,W,Y,Z$. Segment indices and parameters are given in search order $X,Y,Z,W$. The search can examine the product of the two squared segment counts and returns its largest sampled square, or `null` if none was found. A continuous family can contribute only one sample per segment combination, so the sample need not maximize the side. The optional search leaves the certification status unchanged.
