# L113 · Changing color on each arm of a diameter

Status: Proof draft

Depends on: L83, L105, L108, L111, L112

## Statement

On a square-free Jordan traversal each closed arm between mutually farthest points must have a pivot with two farthest choices for which exactly one of the two switch integers of L111 is odd. For a diameter pair at least one such pivot is in an open arm, and there are at least two distinct pivots in total. The split degree at such a tie is odd.

## Argument

Color a directed excluded chord by the parity of its exchange integer in L112. Opposite directions have different colors. At a fixed pivot the difference of exchange integers equals a signed difference of split degrees. The compact farthest correspondence on each closed arm gives a finite ordered sum of switch vectors equal to the exchange pair. If both open arms between diameter tips have constant colors, endpoint limits either force equal colors on opposite directions or give two disjoint diameter segments.

## Scope

An even cycle of excluded chords has an alternating integer test. The arm test can detect a square even when both totals of L111 are equal and odd. Endpoint ties are allowed, and these restrictions leave the general problem open.

[Full argument, A90](../../experiments/square-peg/lab/notes/color.md) · [Exact checker](../../experiments/square-peg/lab/COLOR.md)
