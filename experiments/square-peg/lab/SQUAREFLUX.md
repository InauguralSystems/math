# Checking the two area fluxes

Status: Proof draft

[Argument](notes/squareflux.md) · [L136](../../../lemmas/analysis/L136-squareflux.md) · [Example](examples/squareflux.json)

Run these commands in the lab directory.

```sh
python3 squareflux.py examples/squareflux.json --details
python3 -m unittest -v test_squareflux
python3 review.py --area area.pdf
```

Use a simple counterclockwise polygon with horizontal and vertical edges, a rational unit vector `direction` off the coordinate axes and diagonals, and a nonnegative rational length `side`. Use `-` for standard input. These restrictions are for the exact edge algorithm. A113 (1) applies to every bounded measurable set in every direction.

The program computes the two sides of (1) separately.

1. For the areas it overlays translated polygons, tests the midpoint of each rectangular cell and sums the areas of the qualifying cells.
2. For the fluxes it integrates the outward normal on each original edge where the remaining translated points fall inside. At a tested length, all possible cut points are given by translated vertex coordinates. The velocity multiplier uses the outward normal and the vector from the opposite corner toward the moving one. This accounts for the minus sign in the gradient of an indicator.
3. As the side length increases, the order of all translated vertex coordinates is fixed between consecutive crossings. Edge contributions are affine on those intervals, so midpoint integration is exact. The direction condition makes all four projected speeds distinct on each axis. After the last crossing the copies separate.

The fields `inside_flux` and `outside_flux` use half the sum over the four pivots. Compare them with `area4` and twice `mean_area3` minus `area4`. In the example they are $291/25$ and $841/50$. With `side` set to zero both are $26$. The polygon boundary has area zero, so changing its membership does not affect these integrals. The two conventions for a general Jordan disk can give different answers.
