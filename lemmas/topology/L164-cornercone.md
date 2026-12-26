# L164 · Two concentric chords at a hull corner

Status: Proof draft

Depends on: L104, L144, L157, L158, L160, L162

## Statement

Suppose each nonsupport gap of a Jordan curve projects between the ends of its hull chord. At each hull corner of exterior angle at least $\pi/4$, in a supporting upper half-plane, put the outgoing and incoming limiting directions of the positive curve in two ordered closed intervals. Let $g>0$ be their angular separation and $m$ the smaller of their two widths. If at every such corner
$$
                  \cot(g/2)-\cot(g/2+m)<2,
$$
then the curve has an inscribed square.

## Argument

Square exclusion makes the good side count odd by L158 and L104. One large hull turn must retain a nonzero entry degree between its arms at all scales. Translate the two endpoints independently on parallel rays and compare two cuts with opposite radial inequalities. A three-dimensional degree forces arbitrarily small inscribed rectangles with two pairs of equal radii around this corner. The chords have a common midpoint direction, so both ends spread by the same angle. Their separation forces a limiting cotangent drop at least two.

## Scope

Only cluster directions are used. The strict criterion does not decide equality or the case of overlapping direction intervals. The general parity comparison remains open.

[Proof, A141](../../experiments/square-peg/lab/notes/cornercone.md) · [Exact aperture check](../../experiments/square-peg/lab/CORNERCONE.md)
