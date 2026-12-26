# L323 · Two convex formulas for the directed action

Status: Proof draft

Depends on: L306, L307, L308, L309, L322

## Statement

For a convex body of area $A$ let $F_k(u)=|K\cap(K+u)|+k|u|^2/2$. Then $\lambda(k)=\max_e\min_{s\ge0}F_k(se)=A-\min_v F_{1/k}(v)$ for unit $e$. Every optimal translation $v$ gives an inscribed rectangle with consecutive vectors $-iv/k,v$.

## Argument

Integrate the linear action along each ray to compute it from overlap. Use the closed contour of minimizing displacements for the upper bound and the area in a strip of parallel chords for the reverse inequality.

## Scope

A thin bent polygon rules out the ray formula in general at small ratios. The rational checker gives bounds on convex polygons and verifies four corners when the translation score meets the upper bound.

[Proof, A294](../../experiments/square-peg/lab/notes/convexaction.md)
