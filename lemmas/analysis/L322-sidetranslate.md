# L322 · A linear translation test for a prescribed rectangle ratio

Status: Proof draft

Depends on: L298, L300, L307, L308, L309, L311, L314

## Statement

For a null-trace Jordan curve set $\mu(v)=\lambda[\det(u,v)]$. Then $\lambda(k)\ge\max_v(\mu(v)-|v|^2/(2k))\ge A-\rho^2/(2k)$, where $\rho$ is the infimum length of a displacing translation. Equality at the first inequality gives rectangles with sides $-iv/k,v$ at every maximizer.

## Argument

Linear shear translates both endpoints. Displacement removes every match, so its level is the full area. Complete the square in the padding inequality and use local constancy to exclude a maximizing vector without the required rectangle.

## Scope

The lower bound can also be tested by integrating widths of intersections along translation paths. Sharpness in general is open.

[Proof, A293](../../experiments/square-peg/lab/notes/sidetranslate.md)
