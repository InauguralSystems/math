# Outer-annulus windows on a Jordan polygon

Status: Proof draft

[Full argument](notes/shells.md) · [L82](../../../lemmas/geometry/L82-shells.md) · [Example](examples/shells.json)

Run from the lab directory with Python 3 and the standard library. The checker uses [components.py](COMPONENTS.md) for polygon validation, [search.py](SEARCH.md) for rational input and [sectors.py](SECTORS.md) for real-time separation and the optional square search.

```sh
python3 shells.py examples/shells.json --witness
python3 shells.py - < examples/shells.json
python3 -m unittest -v test_shells
```

## Input and window checks

Supply a JSON object with a simple closed `polygon` or `xy` and a nonempty `windows` list. Vertices are rational pairs given as integers, decimals or fraction strings. Either orientation and an optional repeated closing vertex are allowed. Number the vertices from zero before repeating the first. Each edge takes one time unit.

A window `[a,m,b]` runs along the traversal from vertex $a$ through the split $m$ to vertex $b$, wrapping through zero if necessary. It uses vertex $m$ as the center $O$. The longer form `{"indices":[a,m,b],"center":[x,y]}` allows an independent rational center. Check the following conditions.

1. The two ends $H_-,H_+$ have equal positive radius $R$ from $O$, and all intermediate vertices have strictly smaller radius. Convexity then gives the first-hit condition on the entire window.
2. The split has radius below $(\sqrt2-1)R$. Read each branch from that split **outward**, stopping at its first hit. Retain all visits at radii from $(\sqrt2-1)R$ to $R$, inclusive.
3. Radius is nondecreasing on each retained portion. Every retained point $Y$ on either branch has $(Y-O)\cdot(H-O)\le0$ for the **opposite** hit $H$.

The report lists directed edge indices with `shell_decreases` or `dot_violations`. A `core_decreases` entry means the decreasing part of that edge lies entirely below the inner threshold. Such a decrease is allowed.

The checks cover real points of edges. For squared radius $d$ compare $3R^2-d$ to $2\sqrt2 R^2$ by sign and squaring. On an edge $a+u(b-a)$ in centered coordinates, squared radius has initial derivative $2a\cdot(b-a)$ and increasing derivative thereafter. A decrease can affect the shell exactly when this derivative is negative and the start is in the shell. For the dot test clip the edge to the closure of its strictly positive-dot portion, if any. The maximum squared radius there occurs at one of its two rational endpoints. A rational squared radius cannot equal the irrational inner threshold for positive rational $R^2$, so closure adds no spurious violations.

## Coverage, size and sample

The checker requires every supplied window to pass and their **interiors** to cover the full parameter circle. It reports every vertex missed by the passing open windows. A covered vertex has the following open edge covered too, since all marks are vertices. This finite cover yields a quantitative test. A failure concerns these annotations only. Exit codes are 0 for a passing cover, 1 for an inconclusive cover and 2 for invalid input.

Use the two end marks of each window, excluding split indices unless independently marked as ends. For $n$ edges let $g$ be the least positive gap between successive distinct marks, including wraparound. Then `cutoff_edge_time` is $g$, and `tau_laps` is $g/n$. The report returns the minimum squared distance over **all real time pairs** of circular separation at least $g$ in edge time, an attaining pair and half that squared distance as `side_lower_bound_squared`. See [the separation calculation](SECTORS.md). With `--witness` the optional search looks for a traversal-ordered square on the given polygon meeting the bound. It can inspect up to $n^4$ edge quadruples. It does not separately verify the topological lift of that sample.

The example covers all 16 vertices by eight open windows. In the first window, the two branches double back inside the core of the disk centered at $(10,0)$ with radius 10. The first branch even passes to the other side of the center line there. The minimum squared separation is $1/13$ at times $34/13$ and $47/13$, giving the proposed squared side bound $1/26$. The outer corners give an exact square of squared side 400. The [independent test](test_shells.py) at gap $13/16$ uses [A56](FIBER.md) to verify the empty word for this square. Changing vertex 3 to $[19/2,5]$ moves a radial decrease onto the retained shell. Removing the four corner windows leaves all four corners uncovered.
