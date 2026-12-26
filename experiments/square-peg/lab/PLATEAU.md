# A winding plateau between two radial endpoints

Status: Proof draft

[A45](notes/plateau.md) · [L68](../../../lemmas/geometry/L68-plateau.md)

This checker applies the plateau test to one polygonal path. The optional [square search](SEARCH.md) provides an independent geometric witness.

```sh
python3 -B plateau.py examples/plateau.json
python3 -B plateau.py --witness - < examples/plateau.json
python3 -B -m unittest -v test_plateau
```

## Input

Supply a JSON object with a list `path` of at least four vertices, two increasing interior vertex indices `marks` counted from zero, and a nonnegative integer `N`. The optional `center` defaults to `[0,0]`. Points are pairs of integers, decimals or quoted fractions. Every two consecutive vertices specify a straight segment. The checker adds no closing edge. It allows self-intersections, repeated visits and reversals of angle or radius.

For marks $i,j$ and last index $k$, the three consecutive pieces include both endpoints of their respective index intervals $[0,i],[i,j],[j,k]$. The [example](examples/plateau.json) uses marks $1,29$. Its first and last pieces are radial. The net angle change is exactly $7/4$ turns, attaining the threshold for $N=0$. The certified squared side bound is $1786950$. An independent witness has squared side $2024072$.

## Exact tests

Let $[m^2,M^2]$ be the range of squared distance from the center along the entire path and $[a,b]$ the range along the middle piece. The checker requires all of the following.

* $m^2>0$ and $4M^2\le 5m^2$.
* One endpoint of the entire path has squared radius strictly below $2a-b$ and the other strictly above $2b-a$.
* On each of the first and last pieces the oscillation of the lifted angle is at most $N+1/6$ turns.
* The absolute net change of the lifted angle along the entire path is at least $4N+7/4$ turns.

[annuli.py](annuli.py) includes interior segment minima of squared distance. The angle on a segment avoiding the center is monotone or constant. Signed crossings of the positive ray determine the lift, with directions ordered on the half-open turn starting at that ray. Dot products and determinants compare angles without rounding. If the center lies on the path, the checker leaves the angles undefined and the test fails.

The fields in `floor_twelfths` give the floor of twelve times each quantity measured in turns. The end oscillations must have floors strictly less than $12N+2$. This implements the inclusive bound exactly, since two rational rays cannot differ by $1/6$ of a turn modulo whole turns. Their determinant divided by their dot product would be $\sqrt{3}$. For the absolute net angle the floor must be at least $48N+21$. The sign of the net angle appears separately as `net_sign`. A retraced loop contributes zero net change even if its angular oscillation is large.

## Output and scope

Exit 0 means `certified`. The squared side is then at least $99m^2/50$. Exit 1 means `inconclusive`, with the unmet conditions in `failed`. Exit 2 indicates a file or input error. Rational quantities are serialized as strings.

With `--witness`, [search.py](search.py) can inspect up to the fourth power of the segment count in combinations. All four corners range independently over the same supplied path. The result includes its largest sampled square or `null` if none was found. The vertex keys in counterclockwise order are `X,W,Y,Z`. The segment indices and parameters are in search order `X,Y,Z,W`. For a continuous family, one sample per segment combination can miss the largest side. The optional search leaves the certification status unchanged. An inconclusive plateau test does not imply absence of squares.
