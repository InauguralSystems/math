# Which squares contain the observer?

[Proof draft](Filled_Square_Draft.md) · [L13](../../../lemmas/topology/L13-filled-square-parity.md) · [Results](hull_audit.csv) · [Replay output](checks.txt)

The filled-square count uses open square interiors, with edge events handled separately. The older [observer calculation](../observer/README.md) uses circumdisks. The same 20 polygons contain 396 geometric squares. The parities disagree on 167 of 500 placements, so these measurements are distinguishable even with the same observer and curve.

Run `python3 test_hull.py` here with assertions enabled. The [edge reader](edge.py) computes the triple-contact bit. The [direct enumerator](direct.py) computes the reference squares. The test also rechecks the circumdisk reader and checks that a covering square has the predicted clearance. All 500 placements were regular in the test and matched the filled-square prediction. An on-edge or singular result is recorded and fails the required coverage count for this fixture.

The repeated observer files keep this folder independently runnable. The [repository check](../../../verification/check.py) requires them to agree with the original copies. Reuse makes this a paired comparison. There are 500 distinct placements across the two experiments.
