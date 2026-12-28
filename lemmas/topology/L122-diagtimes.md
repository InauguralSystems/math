# L122 · Where the charged components meet the diagonal

Status: Proof draft

Depends on: L83, L90, L94, L95, L101, L102, L104, L121

## Statement

If a Jordan curve has no inscribed square, there are two boundary parameters $u,v$, possibly equal, common to all six square multipliers. For each multiplier and each charged component in the torus of ordered parameter pairs, some sequence $(s_n,t_n)$ in that component converges to $(u,u)$ or $(v,v)$. Both coordinates must converge along the same sequence. For each multiplier the cyclic list of charged components splits into two consecutive blocks assigned to $u$ and $v$ respectively, allowing empty blocks.

The conclusion applies in both parity cases of L104. In addition, the signed degrees of the component maps to the interior sum to zero separately at each pair of angular defects, without the square-free hypothesis.

## Argument

The odd side count gives one component of sides with the other corners interior spanning all clock gaps. Use a small inward move at each endpoint in turn. The resulting two regions in the real-clock tree are fixed along this component. A short path between them as the side shrinks forces every intervening surface to approach the same point on the diagonal. The two end paths together give a generator.

For the balance, one defect extends over interior regions and the other over exterior regions. The two-sheet bound of L102 then forces cancellation at each pair of labels.

## Scope

Separate projection closures in L121 are replaced by joint diagonal limits. No argument here excludes the required limits on arbitrary Jordan curves.

[Proof and the separating component alternative, A99](../../experiments/square-peg/lab/notes/diagtimes.md) · [Exact test of the six cycles](../../experiments/square-peg/lab/DIAGTIMES.md)
