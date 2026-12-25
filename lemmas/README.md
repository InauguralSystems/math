# Lemma index

Each record states its assumptions, the argument and where it can fail. Dependencies refer to other local records. External theorems and longer arguments are linked in the individual notes.

[Problem map](../conjectures/square-peg/README.md) · [Notation](../definitions/README.md) · [Status definitions](../README.md) · [Counterexamples](../counterexamples/README.md)

| ID | Statement | Status | Uses |
|---|---|---|---|
| L1 | [Square completion and total collapse](geometry/L01-square-completion.md) | Elementary | — |
| L2 | [Physical limit](analysis/L02-physical-limit.md) | Standard | [L1](geometry/L01-square-completion.md) |
| L3 | [Time separation in a common clock](analysis/L03-time-separation.md) | Standard | [L2](analysis/L02-physical-limit.md) |
| L4 | [Local exclusion and the collinear residual](analysis/L04-local-exclusion.md) | Elementary | [L1](geometry/L01-square-completion.md) |
| L5 | [Persistence of isolated odd groups](topology/L05-isolated-parity.md) | Standard | — |
| L6 | [Chord history and local orientation](topology/L06-chord-history.md) | Proof draft | [L1](geometry/L01-square-completion.md) |
| L7 | [Connected collapse obstruction](topology/L07-connected-collapse.md) | Proof draft | [L1](geometry/L01-square-completion.md), [L4](analysis/L04-local-exclusion.md), [L5](topology/L05-isolated-parity.md) |
| L8 | [Separating families of actual squares](topology/L08-separating-families.md) | Proof draft | — |
| L9 | [Circumdisk clearance](geometry/L09-circumdisk-clearance.md) | Elementary | — |
| L10 | [Circumdisk parity](topology/L10-circumdisk-parity.md) | Proof draft | [L5](topology/L05-isolated-parity.md), [L9](geometry/L09-circumdisk-clearance.md) |
| L11 | [Local crossing tests](geometry/L11-local-crossings.md) | Proof draft | [L1](geometry/L01-square-completion.md), [L5](topology/L05-isolated-parity.md) |
| L12 | [One family must sweep every interior observer](topology/L12-eligible-chord-sweep.md) | Proof draft | [L1](geometry/L01-square-completion.md) |
| L13 | [Filled-square observer parity](topology/L13-filled-square-parity.md) | Proof draft | [L5](topology/L05-isolated-parity.md), [L9](geometry/L09-circumdisk-clearance.md) |

Regenerate with `python3 verification/catalog.py --write` from the repository root. The checker tests references and cycles. The mathematical implications still need review.
