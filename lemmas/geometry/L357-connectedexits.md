# L357 · Connected exits exclude every matched group on the first opposite spirals

Status: Proof draft

Depends on: L72, L341, L345, L350, L354

## Statement

Under L354's assumptions, take the first opposite-spiral limits of L345 with the model asymptotics of A317 §1. No four-slot match of A325 §1 can occur. Thus there are turn-calm tails at arbitrary density on both arms, with either handedness, comparable radii on comparable parameter bands and roundings shrinking in slot units.

More generally, either edge test of A328 §1 forces an old square in a connected decoration.

## Argument

Follow the actual arm from each of two neighboring exits, including all later coils encountered. The required other two positions have equal squared radial excesses when the runners do. A sign change on that constraint gives nonzero degree. Bounded angle lifts transfer the two target circles to actual deep turns. The four angles of a square of offsets sum to $\pi$ after the adjustment in A328. The tangent lines of the first opposite spirals lose a definite amount on the $B,C$ edge when angles are folded into $[0,\pi/2]$. This forces one of the crossings.

## Scope

The connected test can use slots beyond all four original exits. It imposes no 25% condition, no bound on turn counts and no nonsingularity of the rotating offsets. Other tangent patterns can give no angular loss.

[L362](L362-roundexits.md) extends the matched-group exclusion on the first opposite spirals to independent profiles.

[Proof and margins, A328](../../experiments/square-peg/lab/notes/connectedexits.md) · [Checks](../../experiments/square-peg/lab/test_connectedexits.py)
