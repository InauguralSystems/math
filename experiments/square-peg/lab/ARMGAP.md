# Check separation over a finite interval of radii

Status: Proof draft

[Proof, A145 §5](notes/armgap.md) · [Folded example](examples/armgap.json)

Run from the lab directory.

```sh
python3 armgap.py examples/armgap.json --details
python3 -B -m unittest test_armgap
python3 review.py --armgaps armgaps.pdf
```

In `incoming` and `outgoing` list nonzero vertices in the open upper half-plane, read from the origin, which is implicit. The joined arc must be simple. Supply strictly decreasing positive `radii` starting at a radius both arms reach. Coordinates and radii are integers or quoted rationals.

For each interval $[a,b]$ the tool clips each arm against the four exterior half-planes of the square of half-width $7a/10$. It minimizes squared distance from the resulting pieces to the entire opposite arm, in both orders. The pieces do not intersect that arm, so one of the closest points can be taken at a segment endpoint. The minimum `relaxed_squared` is exact for the relaxed condition. The square root is rounded down to a multiple of $10^{-9}a$. The sum of these lower distances times $1/a-1/b$ gives `integral_lower`. The field `half_lower` facilitates comparison with the angular deficit in radians in A145.

The example gives $4881655711/6000000000$ as a lower bound for the finite integral. The calculation refers to the supplied polygonal arms. It does not transfer that bound to unknown interpolations, test the side degree or infer divergence.
