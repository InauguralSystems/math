# When the exterior determines both parities

Status: Proof draft

[Argument](notes/aperture.md) · [L132](../../../lemmas/topology/L132-aperture.md) · [Example](examples/aperture.json) · [Signed counts](OUTSIDE.md)

From this directory run

```sh
python3 aperture.py examples/aperture.json
python3 outside.py examples/outside.json
python3 -m unittest -v test_aperture test_outside
python3 review.py --outside outside.pdf
```

Give a counterclockwise simple polygon under `polygon` or `xy` with rational coordinates. Use `-` for standard input. The checker finds maximal open arcs off the boundary of the convex hull. Each report uses the two endpoint indices of the closed arc in forward order. Indices start at zero.

* `large` tests the strict bound $L<Cd$ with exact arithmetic. The threshold polynomial acts on the ratio of squared diameters.
* `uncovered_time` is a witness off the closed gap outside every open disk with diameter endpoints on that gap. The time $j+t$ denotes fraction $t$ along edge $j$. A null result means coverage on the entire complementary open arc.
* `turns` tests the two orientations at each supported vertex outside the gap. A triple gives the ordered vertices in (2). Each sign in `signs` passes at all the tested vertices. Passing at the vertices alone does not test (2) along the interiors of the edges.
* `candidates` lists gaps passing the size and disk tests with at least one surviving sign. These are necessary tests for a nonzero correction under square exclusion. They give no existence assertion about the contacts.

The example has two nested octagonal turns in the gap from 8 to 29. Its squared diameter is 9650, compared with 11600 for the curve. Disk coverage holds. Only the negative sign survives the vertex test. Four alternate vertices of the outer octagon form a square. The polygon illustrates the geometry only.

The program `outside.py` also reports the integers $X,Z,W$ in [§5](notes/aperture.md). The signed side formula $S=W-X+Z$ is checked on each regular supported loop. The formula $D=-J-X-Z$ uses the three-gap identity, checked separately since the sample polygons have squares. The two formal tables have $(X,Z)=(0,0)$ and $(1,0)$ respectively.
