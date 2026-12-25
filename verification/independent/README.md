# Independent replays of three traversal checks

**Scope.** These scripts were written by Claude, an AI model, while reviewing revision `cef3a45` at the repository owner's request. Each was written from the text of the corresponding note alone and shares no code with the scripts it parallels. They are finite controls. They cannot promote a proof draft, and no proof status changed.

They are kept outside [check.py](../check.py), so the suite and command counts in the [replay notes](../README.md) are unchanged.

## Run

From this directory, with Python 3.10+ and assertions enabled. The two sampling scripts need NumPy.

```sh
python3 -I comb_independent.py
python3 -I spiral_bruteforce.py
python3 -I arrowhead_bruteforce.py
```

A nonzero exit means an assertion failed. The reference run used Python 3.13.18 and NumPy 2.5.3 on Linux.

## What each script tests

| Script | Claim tested | Method | Reference result |
|---|---|---|---|
| [comb_independent.py](comb_independent.py) | [The comb](../../experiments/square-peg/traversal/Comb.md), C26. Every observer has a continuous graph of readings from strict chords. | Exact rationals. Rebuilds the 75-edge polygon in both reflected normal forms, checks simplicity and orientation, then rebuilds each witness chord from the note's formulas. Tests boundary membership of $P,Q$, strict interior membership of $R,S$ and the exact reading. | 41,879 strict chords at 491 observers with no failure. Includes offsets of $10^{-24}$ from walls and floor, the joins at $t_0$, $-100$ and $-101$, and observers beside notch walls in the overlap band. About one minute. |
| [spiral_bruteforce.py](spiral_bruteforce.py) | [The capped spiral, §2](../../experiments/square-peg/traversal/L12_joint.md). Every weak chord's bent path misses $z=0.77-0.05i$. | Floating point. Samples 3,298 boundary points, tests the added corners in untwisted coordinates and measures the distance from $z$ to each bent path. | Over 175,335 sampled weak chords the bent path stays 0.0442 from $z$. The certificate in the note needs 0.017. The straight bases come within 0.0009. |
| [arrowhead_bruteforce.py](arrowhead_bruteforce.py) | [The arrowhead control, §2](../../experiments/square-peg/traversal/Connector_criterion.md). The circular connector misses the observer box on every weak base. | Floating point. Samples 3,600 boundary points and tests the center and the four box corners. | Over 231,130 sampled weak chords the phase of $(z-Q)/(z-P)$ stays at least 0.0158 rad from that of $15-4i$. A straight base passes through the center. |

## Limits

- The comb script samples observers and readings. The argument in the note addresses all observers. A pass here tests the stated formulas and inequalities at the sampled points only.
- The two sampling scripts can refute a miss. They cannot certify one, since a hit could fall between samples. They do not test perturbed or redrawn curves. The interval and rational certificates in the notes are the evidence for those statements.
- Agreement between these scripts and the originals does not validate the topological deductions that use the results.
