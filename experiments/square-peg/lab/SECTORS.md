# Exact endpoint sectors on a polygon

Status: Proof draft

[Full argument](notes/sectors.md) · [L75](../../../lemmas/topology/L75-sectors.md) · [Example](examples/sectors.json)

The checker tests a supplied cover using the full endpoint sector condition of §1 and computes the side bound in (2) over **real** times. With `--witness` it also looks for a square on the input polygon. It uses the standard library and the local [components](COMPONENTS.md) and [search](SEARCH.md) modules.

```sh
python3 sectors.py examples/sectors.json --witness
python3 sectors.py - < examples/sectors.json
python3 -m unittest -v test_sectors
```

## Input

Give a JSON object with the following fields.

- `polygon` or `xy` holds the list of vertices in traversal order. A repeated closing vertex is optional. Coordinates may be integers, decimals or rational strings such as `"3/5"`. Both orientations are accepted. The polygon must be simple.
- `intervals` is a nonempty list of pairs `[a,b]` of distinct zero-based vertex indices. Follow the traversal from `a` through `b`, wrapping through zero when needed. Each pair contributes two endpoint tests on its **closed** arc. The **open** arcs must cover the parameter circle.

Each edge takes one time unit, including the closing edge. For $n$ vertices the period is $n$. Multiply all times in laps by $n$ to obtain this clock. The marks are the distinct interval endpoints.

## Reading the result

`passes` requires both coverage and nonnegative dot products at both ends of every arc. Coverage at all vertices suffices because an open interval containing a vertex also contains the following open edge. At an endpoint $p$, `min_dot` is the least $(x-p)\cdot(y-p)$ over all pairs of arc vertices other than $p$, allowing $x=y$. This finite test suffices for the sign on the entire closed arc by separate affine interpolation. A failing test gives an obstruction to this cover only.

For a passing cover let $g$ be the smallest positive cyclic gap between marks, in edge time. The output gives $\tau=g/n$ as `tau_laps` and $g$ as `cutoff_edge_time`. The minimum squared distance for times at circular separation at least $g$ is `separation_squared`, with an attaining pair `minimizing_times`. The proposed squared side bound is half that value.

To compute the minimum, write two times as $i+u,j+v$, with $i\le j$ and $u,v\in[0,1]$. Clip the unit square to
$$
 g\le j-i+v-u\le n-g.
$$
The position difference is affine on this polygon. A minimum of its squared length occurs on the boundary. With full rank, an interior stationary point would be a zero difference at separated times, impossible by simplicity. With lower rank one can move to the boundary in a kernel direction without changing the difference. The checker intersects the four sides and two cutoff lines with the feasible set, then minimizes on each resulting segment by projecting onto its affine image and clamping the parameter. This includes singletons and constant images. All arithmetic is rational.

With `--witness`, the optional `square` uses the counterclockwise labels $X,Z,Y,W$ and follows the input's cyclic order for a positive traversal, reversed for a negative one. The search checks exact vertices of the feasible square cells until it finds such a sample meeting the side bound. Cyclic order is constant on a positive cell by simplicity. Squared side is convex there, so some cell vertex attains its maximum. This extra search may inspect up to $n^4$ edge quadruples. A missing sample on a passing input would require investigation.

## Controls

The nonconvex example has eight endpoint tests with zero minimum dot product. Its minimum squared separation is $256/13$ at edge times $66/13$ and $92/13$, giving squared side bound $128/13$. The optional search finds a square with squared side $2657332/57121$. Changing the second vertex to $[4,-1]$ preserves coverage and gives a negative dot product of $-8$.

The tests also check the three-mark case, a narrow polygon whose minimum occurs far beyond the time cutoff, and two closed arcs whose interiors miss their joining marks. These finite computations check the polygon and the formula. The parity and approximation arguments for arbitrary Jordan traversals remain proof drafts.
