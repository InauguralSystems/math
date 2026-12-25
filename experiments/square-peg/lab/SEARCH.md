# Exact square search on polygonal paths

Status: Proof draft

Run these commands in the directory containing `search.py`. Python's standard library is sufficient.

```sh
python3 search.py search-example.json
python3 search.py --either-order --max-cases 1000000 search-example.json
python3 -m unittest -v test_search.py
```

The example has one square. Its diagonals join $(0,0)$ to $(2,0)$ and $(1,1)$ to $(1,-1)$. The side length is $\sqrt{2}$, so the output field `side_squared` is `"2"`. Each point lies halfway along its segment.

## Inputs

For a whole polygon give one object such as `{"polygon":[[0,0],[4,0],[0,3]]}`. The key `xy` also works with the integer coordinates in the observer archive. The path is closed automatically in either format. Coordinates are always in the given units. No metadata scale is applied.

For separate paths each path has at least two points in traversal order. Consecutive points define closed straight segments. Repeat the first point at the end to close a path. Numeric JSON coordinates, decimal strings and fractions such as `"1/3"` are accepted. The command reads a file or standard input with `-`.

```json
{
  "P1": [[0, 1], [2, 1]],
  "P2": [[1, -2], [1, 0]],
  "Q": [[-1, 0], [1, 0]],
  "T": [[2, -1], [2, 1]]
}
```

The solver places $X$ on Q, $Y$ on T, $Z$ on P1 and $W$ on P2, with $Z-W=i(Y-X)$. These labels make $XY$ and $ZW$ the diagonals. The flag `--either-order` also tests exchanging P1 and P2. Supply one path `P` in place of the pair to choose $Z$ and $W$ independently on that path. To search an entire polygon for every assignment, give the same explicitly closed vertex list for `P`, `Q` and `T`.

```python
from search import search

path = [[0, 0], [4, 0], [0, 3], [0, 0]]
report = search({"P": path, "Q": path, "T": path})
print(sorted(s["side_squared"] for s in report["squares"]))
# ['144/49', '3600/1369']
```

## Method

For a fixed choice of four segments write each vertex as $A+t(B-A)$, with its own $0\le t\le1$. Splitting the following two complex expressions into real and imaginary parts gives four linear equations for the four parameters.

$$
2Z-X-Y-i(Y-X)=0,\qquad 2W-X-Y+i(Y-X)=0.
$$

A binary tree on each path groups consecutive segments and bounds their contributions to each equation. Split the group with the most segments until only single segments remain, skipping a whole product of groups whenever the sum interval for any equation excludes zero. This preserves boundary contacts. For individual segments, bound each equation on the unit cube by adding the separate minima and maxima of the four contributions. If a bound excludes zero, reject that combination. For each surviving combination, clear coordinate denominators and perform integer Gaussian elimination. A full-rank solution is feasible precisely when all four parameters are in the unit interval.

For a consistent system with rank $k<4$, intersect its affine solution space with the unit cube. This bounded polytope, if nonempty, is the convex hull of its vertices. Each vertex is determined by the independent rows together with $4-k$ independent active box constraints. The solver tries the choices of parameters to fix at zero or one. It can stop once two different labeled corner tuples and a positive square are found. Every interpolated parameter tuple is feasible, and the difference $Y-X$ can vanish at most once along a segment joining distinct tuples that includes a positive square. Thus a varying tuple gives infinitely many positive squares. If every vertex collapses, the linear condition $Y=X$ holds throughout. If all corner tuples coincide, even many parameter values yield just one geometric configuration. This handles constant segments and isolated boundary contacts.

## Reading the output

- `squares` contains distinct noncollapsed witnesses. The key for deduplication is the sorted tuple of the four exact points. Changing the first corner or the segment that owns an endpoint cannot increase the count.
- The `paths`, `segments` and `parameters` arrays use $X,Y,Z,W$ order. Segment indices start at zero. Parameters interpolate from the first endpoint toward the next. Coordinates, squared sides and residuals are exact rational strings.
- Each `residual` is the largest absolute real component of the two displayed expressions, evaluated again in original coordinates. The solver raises an error for a nonzero value. `max_abs_residual` is null for an empty result.
- `counts.combinations` equals `interval_rejected + linear_systems`. Only the latter systems are ranked, so `singular` counts rank-deficient systems among them. Each ranked system belongs to one category among `infeasible`, `collapsed_only`, `single_square` and `ambiguous`.
- `ambiguous` counts segment combinations with infinite geometric families. Each contributes one witness before deduplication. The `families` array records each such combination and its zero-based `witness_index` in `squares`. Families can overlap. The sample order can differ from the stored square's labels if deduplication occurred.
- When `finite_list_complete` is true, the list covers all positive squares with the tested path assignments. Otherwise `unique_witnesses` counts only the distinct samples returned. For example, the boundary of a unit square has a continuous family of inscribed squares as the orientation varies.

## Limits

The number of combinations is the product of the four segment counts for each tested assignment. Searching one $n$-segment polygon therefore has $n^4$ possible combinations before pruning. `--max-cases` rejects an oversized job before enumeration. Exact arithmetic also becomes slower with long coordinate denominators. JSON decimal literals are read exactly as written. For the Python API, float inputs are converted via their decimal string representation.

A result concerns only the supplied straight segments. A sampled curve can gain or lose squares when replaced by its polygonal approximation. This search does not certify the original curve or prove a statement for all Jordan curves. It assumes no particular traversal order, simplicity, or annular bounds.
