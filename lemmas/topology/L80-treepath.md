# L80 · The crossing words form a path in a tree

Status: Proof draft

Depends on: L77, L78, L79

## Statement

Use the signed counts $k_g$ of L79 at a marked triangle whose open suffix misses the fourth corner. For the free group $G$ of meridians $a,b,d$ at the triangle vertices, put $H=\langle a,bd\rangle$. On the set of left cosets draw the edges
$$
 g^{-1}dH\longrightarrow g^{-1}H\quad (g\in G).
$$
These form a tree. Keep only nonzero counts and reverse edges of negative sign. The result is one simple directed path from $dH$, possibly empty.

## Argument

The lifted suffix lines divide the universal cover into regions. Each line separates, so the adjacency graph is a tree. The stabilizer of the region near the first vertex can be computed on a straight chord, giving $H$. The nonzero counts give precisely the edges separating the outer end of the ray from the missing corner.

## Scope

When only powers of $b$ or only powers of $d$ contribute, the identity count is one exactly for strictly positive ordinary winding. A letter in a contributing word forces suffix directions from its vertex to escape every closed sector of aperture 270 degrees. For any persistent nonidentity contribution, nested connected sets approaching zero gap have to shrink to a single boundary point. These restrictions allow both values of the identity count.

[Full argument, A57](../../experiments/square-peg/lab/notes/treepath.md) · [Exact path reconstruction](../../experiments/square-peg/lab/TREEPATH.md)
