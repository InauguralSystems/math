# Two annuli with different centers

Status: Proof draft

[A42](notes/offsets.md) · [L65](../../../lemmas/geometry/L65-offsets.md)

The checker tests two polygonal paths for the adjacent-pair square criterion of A42. All radial and angular comparisons are exact. The optional [square search](SEARCH.md) provides a separate witness.

```sh
python3 -B offsets.py examples/offsets.json
python3 -B offsets.py --witness - < examples/offsets.json
python3 -B -m unittest -v test_offsets
```

## Input and example

Supply `levels`, a list of two objects, each with a `center` given as `[x,y]`, a positive `radius` and a `path` of at least two such vertices. Coordinates and radii may be integers, decimals or quoted fractions. Every consecutive pair of vertices defines a closed straight segment. The checker accepts either path orientation, changes of angular direction, repeated visits and self-intersections. It reports the levels in order of increasing nominal radius.

The [example](examples/offsets.json) uses centers $(0,0)$ and $(0,9/10)$ and radii $1,2$. The paths wind in opposite directions by $3/2$ turns each. The allowed radial error is $9/200$ about each nominal radius. A successful test gives a side of at least $2/3$.

## What is checked

With $d$ the distance between the two centers, the test requires $0<d\le R_1$ and $R_1\le R_2\le2R_1$. Each path must lie within radial error $d/20$ of its own circle and have lifted angle oscillation at least $17/12$ turns about its own center.

The checker uses [annuli.py](annuli.py) to compute the minimum and maximum squared distances and the floor of twelve times the angle oscillation. Squared distance can attain a minimum inside a segment. When the perpendicular projection of the center falls in the segment, that point is included. For either squared distance extremum $s$ the test

$$
 |\sqrt{s}-R|\le d/20
 \quad\Longleftrightarrow\quad s+R^2-d^2/400\le 2R\sqrt{s}
$$

uses a sign check followed by squaring if needed. Irrational center distances cause no rounding error.

On each segment avoiding the center, angle is monotone or constant. The whole-turn corrections and comparisons of endpoint angles use determinants and dot products. The value `floor_twelfths` includes the entire range of the lift even if the angular change between the first and last vertices is zero. A path through its own center receives `null` for this quantity and cannot pass.

## Reading the result

Exit 0 means `certified`. The result includes `side_squared_lower_bound` equal to $4R_1^2/9$. Exit 1 means `inconclusive` and exit 2 indicates a file or input error. Rational values are strings.

The optional `--witness` assigns $A,B$ to the first path and $C,D$ to the second. The corresponding [search.py](search.py) labels are $(X,Y,Z,W)=(A,C,D,B)$. The search can inspect the product of the two squared segment counts. It returns the largest sample found or `null`. In a continuous family the search can sample just one square per segment combination, so its largest sample need not maximize the side. For a certified input `meets_bound` records whether this sample also attains the certified lower bound. The independent search leaves the exit code for the geometric test unchanged.

The finite test concerns the actual polygonal paths supplied. The estimates for moving centers and slowly shrinking levels in [A42 §§4–6](notes/offsets.md) require continuous hypotheses beyond these checks.
