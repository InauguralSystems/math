# A102 · An exact parallelogram slice

Status: Proof draft

[Mathematical note](notes/halfturn.md) · [L125](../../../lemmas/topology/L125-halfturn.md)

Run from the lab directory with Python 3 and the standard library.

```sh
python3 halfturn.py examples/halfturn.json
python3 halfturn.py - < examples/halfturn.json
python3 -m unittest -v test_halfturn
```

Give a simple polygon as an array of coordinate pairs under `polygon` or `xy`. A final repeated starting vertex is optional. The optional `u` defaults to `"1/2"` and must be strictly between zero and one. Integers, finite decimals and rational strings such as `"1/3"` are exact. The tool checks simplicity with [components.py](components.py). Clockwise input is reversed keeping the starting vertex fixed.

## Reading a witness

One edge takes one clock unit. Four successive times $t_A<t_B<t_Y<t_Z<t_A+n$ on an $n$-edge polygon give the slice
$$
          (t_B-t_A+t_Z-t_Y)/n=u,\qquad A+Y=B+Z.
$$
Each connected component has a `witnesses` object with at most one example of each kind. The keys `rectangle` and `rhombus` refer to nonsquares. A square uses its own key. All witnesses have strictly positive area in the order $A,B,Y,Z$.

Each pair $[x,y]$ in `times`, `area`, `dot` or `squared_length_difference` represents $x+y\sqrt r$ with the shared nonnegative `radicand` $r$. To recover a vertex at time $t$ on a reported edge $k$, interpolate from polygon vertex $k$ to vertex $k+1$ with fraction $t-k$, reducing the **vertex indices** modulo $n$. The lifted edge numbers and times can exceed one lap. Taking $e=B-A$ and $f=Z-A$, the three reported tests are $\det(e,f)$, $e\cdot f$ and $|e|^2-|f|^2$.

The pentagon example gives one cyclically invariant component with 20 vertices. It has both a nonsquare positive rectangle and a nonsquare positive rhombus. The tests reconstruct both from the reported irrational clocks. At $u=1/3$ on this same polygon the search finds a rectangle only. The no-square hypothesis of the note does not hold on these polygons.

## Method and limits

For each ordered edge tuple, the slice is the intersection of the closed four-dimensional unit box of edge fractions with three rational linear equations. [search.py](search.py) enumerates all vertices of that intersection. It suffices to check chronological order at one vertex. At a first exit from strict cyclic order an adjacent pair would coincide. The parallelogram equation forces the opposite pair to coincide too and injectivity then gives $u=0$ or $1$.

Connected components use one graph vertex per distinct clock tuple modulo a lap, joining vertices within each nonempty ordered cell. Adjacent boxes meet along faces, so any nonempty shared face has a shared vertex. The count `cells` includes point cells and separate boxes meeting at the same point. At $u=1/2$ the flag `cyclic_invariant` tests preservation of the component by shifting all four labels once. For other slices this shift takes $u$ to $1-u$ and the flag is null.

On a point or segment cell the two shape tests and the area are quadratic polynomials in an affine parameter. The tool solves each test with exact square roots and compares signs by rational squaring. If a test vanishes identically, it samples the two ends and midpoint. Area cannot vanish at a rectangle or rhombus here, since that would repeat a vertex, and the other test is either identically zero or has at most two roots. Roots of the other test are also inspected.

Cells with more than two vertices still enter connectivity. Their shape tests are skipped and counted in `unsupported_cells`. If `witness_search_complete` is false, missing examples are inconclusive. Otherwise completeness concerns the presence of each kind, without counting or listing all solutions. The checker uses all ordered parallelograms, including collinear configurations for connectivity. It does not impose the note's lifted-angle selection or certify a topological degree. Enumeration takes order $n^4$ edge tuples and is intended for small polygons.
