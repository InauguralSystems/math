# L64 · Open paths winding near a nonconvex loop

Status: Proof draft

Depends on: L5, L6, L8, L28

## Statement

Fix a simple polygon and a point inside it. Suppose square-free continuous paths stay arbitrarily close to the polygon while their lifted argument oscillations about the point tend to infinity. Then the polygon carries a simple closed family of labelled counterclockwise squares on which each vertex makes one net lap. This family visits every boundary point and attains every square direction. If some boundary point lies on at most three squares, advancing the labels can be made to act by a quarter turn of the family.

If there is no such family, sufficiently large winding oscillation in a sufficiently small neighborhood forces a square with side bounded below. This also holds near a regular $C^1$ Jordan loop if the first vertex parameter lifts continuously to the real line on its labelled square space.

## Argument

Deformation to an equilateral triangle gives odd parity on the cyclic quotient. A lift selects a representative of every orbit by the least of the four lifted parameters. Match those four lifts to a lifted projection of the path in an annular collar. The additional four equations have degree one, transferring the odd degree to the open path.

For polygons the square space is a finite union of polytopes. A failed lift gives a winding walk. Projection to the cylinder of directed sides and splitting at repeated vertices gives a simple essential circuit. At low multiplicity L28 forces half-turn invariance. Lifting a circuit of odd label advance from a quotient graph gives the symmetric family.

## Scope

An essential family obstructs this test. It need not give square-free paths.

[Full argument, A41](../../experiments/square-peg/lab/notes/lifts.md) · [Exact lift test](../../experiments/square-peg/lab/LIFTS.md)
