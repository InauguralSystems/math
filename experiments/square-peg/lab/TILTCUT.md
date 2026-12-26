# Construct the two projection cuts

Status: Proof draft

[Proof, A144 sections 4–5](notes/tiltcut.md) · [Example](examples/tiltcut.json)

Run from the lab directory.

```sh
python3 tiltcut.py examples/tiltcut.json --details
python3 -B -m unittest test_tiltcut
python3 review.py --tiltcuts tiltcuts.pdf
```

Give `incoming` and `outgoing` lists of vertices in the open upper half-plane, each starting implicitly at the origin and ending at its first hit of a common outer circle. Include each first hit of one third that radius as a vertex. The incoming endpoint must have larger argument. The joined arc must be simple. In `rays` supply directions strictly inside the joint angular spread through the inner stops. Coordinates use integers or quoted rational numbers.

For each ray the tool constructs two paths from the incoming clock axis to the outgoing one. In each path the first leg holds the incoming endpoint fixed and the second holds the outgoing endpoint fixed. With `--details` the numbers `clock` count edges from the origin. The level `signed_height` is the determinant of the supplied ray and the stop. A leg with no projection of the required sign uses the outer radial stop. The checker verifies the strict radius comparison by squaring and checks the argument lift by counting crossings of the positive real ray along the actual path of the translation vector.

For ray `[3,2]` in the example, the positive stops at clocks 1 and 27/8 both have height 9. On the negative cut the incoming stop is radial, and the outgoing stop is at clock 1/2 with height −1/2. The reported inequalities concern all admissible hits on the corresponding cuts. There need not be any.

This tests the geometry of the two paths. It does not compute the local side reading, certify square exclusion or decide the global hypotheses for a Jordan curve.
