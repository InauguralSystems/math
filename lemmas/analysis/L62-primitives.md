# L62 · All normalized primitives of a regular Jordan curve

Status: Proof draft

Depends on: L58, L60, L61

## Statement

Let $\gamma$ be a positively oriented Liouville regular Jordan curve of period one and let $\mu$ measure the planar area of its trace on parameter sets. The normalized primitives on a period are exactly
$$
 f(t)=f_+(t)-\nu([0,t)),\qquad 0\le\nu\le\mu .
$$
Here $f_+$ comes from the interior conformal approximation. The exterior approximation corresponds to $\nu=\mu$. Uniqueness is equivalent to zero trace area. The regularity criteria of L58 and L60 hold even when the trace has positive area.

## Argument

Closing an approximated arc with a crosscut bounds the resulting integral in magnitude by the squared diameter of the loop. This extends the shrinking-crosscut estimate to either side without assuming a null trace. The radial argument then supplies the interior and exterior primitives.

For endpoints accessible by straight segments from inside, the areas of simple approximations to the closed loop have lower and upper limits between its open and closed areas. These differ by the trace area of the arc. Apply this to both complementary arcs. The interior and exterior primitives attain the respective extreme bounds because their period increments do so. Extend to all endpoints by continuity.

For any dominated measure, use the exterior primitive on an initial part of each mesh interval carrying the requested mass and the interior primitive for the rest. Finite concatenation and uniform approximation give the claimed primitive.

## Scope

The formula classifies primitives when they exist. It does not force regularity.

[Full argument, A39](../../experiments/square-peg/lab/notes/primitives.md) · [Switching test](../../experiments/square-peg/lab/PRIMITIVES.md)
