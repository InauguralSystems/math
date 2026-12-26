# Testing two cones between radial cutoffs

Status: Proof draft

Run from this directory.

```sh
python3 coneband.py examples/coneband.json --details
python3 -m unittest test_coneband
```

Give a counterclockwise simple `polygon`, an interior disk `center` with at least two nearest points, a marked `clock` in edge units between consecutive contacts and two distinct rational unit `rays`. Use fraction strings. The arc is the one between consecutive contacts containing the mark. Its diameter is computed from the endpoints and intervening vertices. The checker computes the squared sine of the half-angle from one quarter of the squared distance between the directions.

For each edge the script partitions its parameter interval at all roots of the two circle tests and of the linear and quadratic cone tests, using [A136](ARCHULL.md). Failure within the open annulus is open in the edge parameter, so one exact rational sample in every complementary interval suffices, even at a tangency. `failed_clocks` gives a witness for each offending edge. Endpoint assignments are checked independently. The reported margins bound the constants used in [A161](notes/coneband.md) after scaling by the sine of the half-angle.

The example bends outside the cones inside the free inner disk. A true `criterion_met` certifies only the geometric hypothesis on this arc. In a hypothetical curve with no all-good square it would force a zero arc integer. A polygon already has squares.
