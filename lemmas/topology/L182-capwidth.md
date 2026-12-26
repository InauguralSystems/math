# L182 · Width forced on a single arc between disk contacts

Status: Proof draft

Depends on: L178, L181

## Statement

Exclude all-good inscribed squares. Suppose an arc between two contacts of an interior disk of radius $r$ has nonzero L181 count. For each $0\le p<r$ set $c=\sqrt{r^2-p^2}$. In some orthonormal frame about the center, the open cap bounded by the arc and its chord contains two points at a common height above $p+2c$ with horizontal coordinates bracketing $[-c,c]$. In particular the symmetric convex hull about the center has area greater than $(4+2\sqrt5)r^2$.

## Argument

Use the joint arc degree at angular cut $\pi$. Move the observer toward the far edge by $p$ in the rectangle frame. At a hit the base spans a disk chord and the far vertices cannot hit the endpoints. Perturb the two distance outputs toward the interior to obtain the cap assertion. Finite additivity gives a square if every arc of a contact partition fails a necessary test.

## Scope

The disk may vary between arcs. The concentric annulus bound alone is covered by [Matschke, Theorem 1.3](https://arxiv.org/abs/1001.0186). The arc tests leave open the possibility of a nonzero contribution.

[Proof and criteria, A159](../../experiments/square-peg/lab/notes/capwidth.md) · [Width checker](../../experiments/square-peg/lab/CAPWIDTH.md)
