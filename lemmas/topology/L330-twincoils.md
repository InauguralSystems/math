# L330 · Coils on opposite arms defeat every shortest bridge

Status: Proof draft

Depends on: L72, L212, L222, L327, L328

## Statement

There is a square-free two-armed Jordan arc, smooth and regular off its tip, for which every sufficiently deep closest-pair trim of L328 creates squares with one open-bridge vertex and the other three on the retained pieces. As both initial trims approach the tip the supremum of the absolute alternating primitive sums tends to infinity. Modulo any fixed positive period those sums approach every residue. Symmetric trims supply both sides.

## Argument

Use opposite logarithmic spirals, with rate just above the fold determined by $u^3+u^2+u=1$. Move the pivot around an interleaved spiral. Its completed corner sweeps much farther in log radius than the two remaining old vertices. Reciprocal spacing keeps both of them between coils on the other arm. Each preserved turn gives a hit. The phase advances in small steps through an arbitrarily large interval. At the prescribed half-turn separation, distinct radii and the rank argument of [C37](../../experiments/square-peg/lab/notes/spiralphase.md) exclude all but countably many rates before the protected insertions.

## Scope

Restoring the flattened arms below a cut gives square-free rectifiable tails on the same patch. Thus even failure of every closest bridge leaves calm tails possible. Only the local patch is square-free. The closing arc carries a square.

[Construction, A301](../../experiments/square-peg/lab/notes/twincoils.md) · [Rational checks](../../experiments/square-peg/lab/twincoils/check.py)

[L336](../analysis/L336-bridgeturns.md) chooses spacings for which every closest bridge passes the turn-calm test. [L338](L338-twopivots.md) rebuilds the tip to defeat that rule too.
