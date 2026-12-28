# L147 · Three points at a prescribed scale

Status: Proof draft

Depends on: L146

## Statement

Suppose a Jordan curve has no inscribed square in any order. For each fixed $\lambda>2$, in every sufficiently small band $[s,\lambda s]$ there are three points $U,V,W$ in chronological order on a short arc such that
$$
           M=\max(|U-V|,|V-W|)\in[s,\lambda s],
           \qquad M>\sqrt2\,|U-W|.
$$
The ratio $M/|U-W|$ can be taken arbitrarily close to $\sqrt2$ from above in that band. In a fixed positive period-one parametrization, the length of the parameter interval from $U$ through $V$ to $W$ tends uniformly to zero with $s$.

## Argument

L146 gives three consecutive corners of a square of side $s$ on the curve, with the last strictly outside and two odd exterior defects. Clip the side from the exterior corner to the third vertex. The two triangle orders force either a right trapezoid or an angular change of at least $3\pi/2$ about an endpoint. Move the endpoints and middle point along subarcs to bound both the longer leg and the base.

## Scope

Failure of the required triples in a sequence of bands suffices for a square. No general exclusion of these triples is known here.

[Argument and simultaneous bounds, A124](../../experiments/square-peg/lab/notes/sharparc.md) · [Exact examples](../../experiments/square-peg/lab/SHARPARC.md)
