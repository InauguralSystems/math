# L51 · Signed areas and nested excursions on the original curve

Status: Proof draft

Depends on: none

## Statement

For a subarc $C$ of a Jordan curve, let $n_C$ be the winding of its closure by the straight return, taken as zero on the trace. Write $A(C)=\int n_C$ when $n_C$ is absolutely integrable. Fix one direction of parallel lines. If the curve has zero trace area and $A(C)$ tends uniformly to zero on shrinking subarcs with integrable winding returning to one such line, the curve is Liouville regular and inscribes rectangles of every similarity class.

Consequently, on a hypothetical square-free Jordan curve there is an $\epsilon>0$ and a single boundary point independent of the direction, with arbitrarily small such returns in every neighborhood of that point satisfying $|A(C)|>\epsilon$ in each direction. For each, in one half-plane there is a finite family of same-sign excursions with total Jordan area above $\epsilon/8$. Each has at least $\lfloor\epsilon/(4d^2)\rfloor$ enclosing excursions of that sign, where $d=\operatorname{diam}C$.

## Argument

Approximate the domain from inside using barriers made of finitely many equal disks centered on its boundary. Exposed radii give disjoint short segments back to the original curve. The loop between corresponding short arcs bounds a region in the shrinking collar. Two additional triangles compare their straight closures. This bounds the absolute integral of the winding difference uniformly, so a failure of equicontinuity of the approximating primitives produces large signed areas on the original curve.

Split a small arc into an initial return, a complete crossing and a final return in the prescribed direction. The crossing and the polygonal correction cost at most three squared diameters. On each side, the domains bounded by the individual excursions and their closing segments are nested or disjoint. Count their signed contributions pointwise and integrate the excess above the stated depth.

## Scope

The common line can change with scale. These conclusions allow very thin or clustered domains. They do not force a square on the nested arcs.

[Full argument, A28](../../experiments/square-peg/lab/notes/depth.md) · [Polygonal depth test](../../experiments/square-peg/lab/DEPTH.md)
