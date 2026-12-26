# L150 · A parity test without an observer

Status: Proof draft

Depends on: L77, L149

## Statement

Fix any positive side length at which a Jordan curve has no inscribed square. The mod-two geometric count of larger inscribed squares equals each of the following counts.

* In a quarter-turn count three consecutive vertices on the curve with the last strictly inside. Add the count at the initial direction with the middle two on the curve and the other two strictly inside.
* Use the same formula with both occurrences of inside replaced by outside.
* Count geometric squares at the fixed length with all four vertices inside and equally distant from the curve.

The analogous exterior equal-distance count is the **complementary** parity. These are degrees, with the common regularization of A127 for angular endpoints.

## Argument

Count ends first in a quarter-turn of the length band and then on the angular boundary. For equal distances use the three differences of four signed squared distances. The common positive value gives the larger-square parity by continuation. Without a sign restriction, homotopy to a radial quadratic gives one orbit modulo two.

## Scope

These identities require no observer or clearance inequality. Under square exclusion one connected family of squares on exterior conformal levels covers every positive side length and every exterior level. Its small end can still collapse. The odd total of the two equal-value counts does not determine the interior parity.

[Proof and connected family, A127](../../experiments/square-peg/lab/notes/quartercut.md) · [Sector checker](../../experiments/square-peg/lab/QUARTERCUT.md)
