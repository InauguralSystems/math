# L166 · Equal area for the two completed corners

Status: Proof draft

Depends on: L162

## Statement

For continuous simple arcs or Jordan traversals $S(s),Q(q)$, the square completions $P=S+i(Q-S)$ and $R=Q+i(Q-S)$ sweep equal plane area counted with multiplicity over every open set of parameter pairs $(s,q)$. If both traces have zero area the equality holds separately for stable positive and negative hits. For completions from a diagonal the two signs exchange.

## Argument

On a product box compute the mass as the supremum of sums of absolute determinants of chord increments on grids. The lower bound uses degree on a quotient torus. Finite grid mass reduces the upper bound to arclength coordinates or a single transverse variation. The signed determinants agree cell by cell for the side maps. On null traces, looking at the two signs separately avoids subtracting infinite masses.

## Scope

The area law itself is independent of earlier records. The application to L162 puts a lower bound of $|N|$ times the area of an interior target region on one sign of coverage in an exterior pocket. Multiplicity can be unbounded. The parity comparison is open.

[Proof, A143](../../experiments/square-peg/lab/notes/pairarea.md) · [Exact area and overlap](../../experiments/square-peg/lab/PAIRAREA.md)
