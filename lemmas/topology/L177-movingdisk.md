# L177 · An interior disk chosen at a far vertex

Status: Proof draft

Depends on: L176

## Statement

Let $\Gamma$ be a Jordan curve bounding $\Omega$. Suppose $h:\Gamma\to\Omega$ is continuous and
$$
 |X-h(X)|\le(1+\sqrt2)\operatorname{dist}(h(X),\Gamma)
 \quad\text{for every }X\in\Gamma .
$$
Then $\Gamma$ inscribes a positive cyclic all-good square of side at least $\sqrt2$ times the minimum clearance of $h$. A154 gives a sharper bound depending on the extent of the center set, with a sharp case for stadia.

## Argument

Exclude squares above the proposed size. Move the observer of L176 from a fixed center to the disk center at the opposite vertex, then toward that vertex along the long-side direction. The disk bounds the base length from below throughout. At the final incidence a nonsquare rectangle puts the opposite vertex strictly outside the allowed radius.

## Scope

For a fixed center the size and ratio are those of [Matschke, Theorem 1.3](https://arxiv.org/abs/1001.0186), which also treats generating loops without injectivity. Here the center can move along a nonconvex path. No assertion of priority or general existence of such a field is made.

[Proof and quantitative bounds, A154](../../experiments/square-peg/lab/notes/movingdisk.md) · [Moving disk checker](../../experiments/square-peg/lab/MOVINGDISK.md)
