# Power spiral and moving observers

Status: Proof draft

| Question | Result | Finite checks |
|---|---|---|
| Can two all-good squares on the same conformal levels have different limits? | [L193](../../../../lemmas/analysis/L193-powerclock.md) · [Derivation](powerclock.md) | [Uniform interval contractions, order and lifts](spiral_certificate.py) |
| How do clock gaps and physical sizes change with the observer? | [L194](../../../../lemmas/analysis/L194-movingclock.md) · [Derivation](movingclock.md) | [Clearance, clock gaps, rates and a transverse arc](spiral_observer.py) |

## Replay

Run from this directory with Python 3.10+ and assertions enabled. The inputs are embedded rational boxes and the explicit path coefficients. The checks require only the standard library.

```sh
python3 spiral_certificate.py
python3 spiral_observer.py
python3 -m unittest -v test_powerclock
```

The first command checks the three nested depth ranges of [L193 §2](powerclock.md). At depth at most $10^{-20}$ the certified side of the shrinking family divided by $d^{1/25}$ lies in $[2.67317568,2.67317569]$. The other side lies in $[0.48481355,0.48481356]$.

The second command repeats the contractions on the boxes needed for [L194](movingclock.md). At effective depth at most $10^{-14}$ the moving path gives the far square a minimum gap above $0.10$ turns. Allowing any conformal clock on the same level disk gives an optimum in $(0.137080,0.137082)$ for the far branch and below $0.012$ for the tip branch. The tip gap divided by the remaining clock depth tends to a common constant in $(23311.45,23311.47)$ on every exhausting sweep.

## How to read the checks

These scripts adapt the project’s two standalone power-spiral certificates. Numerical search supplied the candidate boxes and suggested the path coefficients. Rational arithmetic tests the inclusions directly. The geometric interpretations, the lift argument, the limit, and the passage from a speed inequality to nested domains require the linked mathematical arguments. The checkers do not enumerate other squares.

Keep $d$ (remaining centered depth) distinct from $1-r$ (remaining depth in the moving clock). Here $H$ denotes the minimum hyperbolic half-distance sinh over all pairs as in [L191 §2](../../lab/notes/sizelaw.md). [L3](../../../../lemmas/analysis/L03-time-separation.md) uses the same letter for a different clock statistic.
