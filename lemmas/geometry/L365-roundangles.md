# L365 · Four equal-height comparisons on aligned exits

Status: Proof draft

Depends on: L362, L363

## Statement

Consider aligned parallel positive exits, equal limiting radii
in unit coordinates, common hand and continuous strictly decreasing
positive limiting profiles as in A336 §1. On the four incoming
legs together or the four returning legs together, adjacent
lifted angles at squared radial excess $h$ differ by $O(h)$.

These pair inequalities alone permit a height difference at
equal angle of order $H^2\log(1/H)$ for profiles as tight as
L72, where $H$ is the larger radial height to leading order.

## Argument

Start the four angles on the same ray. The connected test puts
a one-sided bound on each difference. The four real differences
sum to zero. For the second claim perturb the inverse times of
two opposite slots by $H/8$.

## Scope

This is a comparison of limiting functions. The example testing
the inequalities is separate from the connected example in L363.
Neither gives a failure of turn-calm tails.

[Argument, A336](../../experiments/square-peg/lab/notes/roundangles.md) · [High-precision tests](../../experiments/square-peg/lab/test_roundangles.py)
