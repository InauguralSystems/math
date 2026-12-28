# L178 · An integer on arcs between disk contacts

Status: Proof draft

Depends on: L174, L175, L176

## Statement

Assume no inscribed square has all four corners good. Let $s\in\mathbb R$ lift the boundary parameter of the far vertex $S$ in the rectangle order $V,S,Q,R$, and let $O$ be an interior point. Off the incidence set at lifted angle $5\pi/4$, the pair $(s,O)$ carries a locally constant integer $N(s,O)$. Advancing one lap gives $N(s+1,O)=N(s,O)+Y$, where $Y$ is the odd signed degree of L175.

Restricting to forward spans below half a lap near the boundary gives a second integer with the same lap increment. At any boundary contact of an interior disk, its value on a short inward radius is independent of the disk chosen. Differences give an additive integer on oriented arcs between such contacts, with odd total. There is one boundary point whose every neighborhood contains an arc of odd value. Every sufficiently close inward approximation respecting the two endpoint radii forces a short-span rectangle on that arc.

## Argument

Count intersections along paths in the product of the lifted clock and the open Jordan disk. Fixed-end homotopy and the angle limits at the ends of the gap cylinder give the increment. Interior tangent rays can be joined through observers at which the same angle is impossible. Nested partitions localize the odd total.

## Scope

The rectangle has its observed vertex on the selected arc. All its vertices can be confined to the prescribed neighborhood. The count is only finitely additive. Concentration at a shrinking end remains possible.

[Proof and localization, A155](../../experiments/square-peg/lab/notes/contactlift.md) · [Lifted angle checker](../../experiments/square-peg/lab/CONTACTLIFT.md)
