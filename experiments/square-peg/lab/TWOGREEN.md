# Counting a boundary degree by integrating over two boxes

Status: Proof draft

[Proof](notes/twogreen.md) · [L137](../../../lemmas/analysis/L137-twogreen.md) · [Example](examples/twogreen.json)

Run from this directory.

```sh
python3 twogreen.py examples/twogreen.json --details
python3 -m unittest -v test_twogreen
python3 review.py --area area.pdf
```

Supply a simple counterclockwise rational polygon and choose `side` or `diagonal` for `model`. Give the lower left and upper right points of two axis-aligned rectangles. The field `box` sets $B$ for the completed corner $P$, and `gate` sets $G$ for the other corner $R$. Use `-` for standard input.

The checker calculates two signed areas independently with rational arithmetic.

* `projected` integrates the Jacobian of $P$ on polygon edge pairs clipped by both boxes.
* `flux` integrates on pairs of box edges. It computes the inverse points $X,Y$ and clips the parameter cell by triangles of the original polygon. With `--details` each term lists the two edge indices starting at the bottom and going counterclockwise, the signed kernel including edge lengths, the qualifying fraction of the cell and their product.

If no edge pair maps to $\overline B\times\partial G$, `clear` is true. A third calculation counts signed roots over a regular target inside $B$ with $R\in G$. The checker requires both areas to equal the degree times the area of the box. A sequence of targets on a small parabola avoids the finite family of projected edge lines. If separation fails, only the area comparison is reported.

In the example the degree is $-1$ and both areas are $-1/4$. Set `gate` to `[[6,0],[9,4]]` to obtain $+1$. For `side` with `gate` set to `[[4,0],[6,3]]` clearance fails and both areas are $15/64$, so their ratio to the box area is not an integer.
