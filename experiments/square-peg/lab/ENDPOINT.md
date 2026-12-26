# A15 · Checking winding from the two endpoints

Status: Proof draft

[The endpoint note, §2](notes/endpoint.md) gives the winding of a simple open arc closed by its straight return. The checker evaluates equation (2) at one observer and independently counts crossings on the closed path. It uses exact rational arithmetic and integer turn counts with Python 3.10 or newer.

~~~sh
python3 endpoint.py examples/endpoint.json
python3 -B -m unittest -v test_endpoint
~~~

The [example](examples/endpoint.json) winds five times counterclockwise around the origin. The perpendicular ray first hits edge 17 at parameter `1/6`, giving the point `["1", "-2/3"]`. Both winding calculations return 5. Reversing the vertices gives −5.

## Input and controls

Pass a JSON file or use `-` for standard input. The `arc` array lists the vertices in order, with no repeated closing point. The observer `z` is a single point. Coordinates can be integers, decimals or quoted fractions.

~~~sh
echo '{"arc":[[0,0],[0,2],[2,2],[2,0]],"z":["1/2",1]}' | python3 endpoint.py -
~~~

This clockwise example gives −1. Moving the observer to `[1,3]` gives a missed ray and winding zero. A tangent hit can also give zero. The tests cover both, vertex hits, collinear hits, vertical and horizontal chords, oblique rotations, reflections and an intentionally wrong half-turn sign.

The arc must be simple with at least two vertices. The checker rejects zero-length edges, backtracking, nonadjacent intersections and observers on the arc or anywhere on the line through the endpoints. The straight return may intersect the arc. Simplicity checking takes quadratic time in the edge count. The two winding calculations take linear time apart from rational arithmetic costs.

## Reading the result

The ray starts at the observer and points perpendicular to the endpoint line away from it. The closest forward intersection is `first_hit`. Its edge index starts at zero and its parameter runs from zero to one. A shared vertex is reported on the earlier edge. If an edge lies on the ray, the checker considers both endpoints. A miss gives null hit, sign and corrections, with endpoint winding zero.

For a hit at $p$, let $a,b$ be the arc endpoints. Compare the incident directions from $p$ towards the preceding and following points, measured counterclockwise from $z-p$. The output `sigma` is +1 if the preceding direction comes first and −1 otherwise. Dot and cross products determine all branch choices.

The four entries in `turn_corrections` count signed crossings of the argument cut at the positive horizontal axis. They are the integer corrections to angles in $[0,2\pi)$, so each entry alone need not equal the angular change in turns.

1. `from_a` follows the vectors from $a$ to points on the suffix from $p$ through $b$.
2. `to_b` follows the vectors to $b$ from points on the prefix from $a$ through $p$.
3. `chord` follows the return from $b-p$ to $a-p$.
4. `half_turn` rotates $a-p$ to $p-a$ by two quarter turns with the sign `sigma`.

The final direction agrees with the first, so the angular remainders cancel. The sum is `endpoint_winding`. For `direct_winding` the checker uses the downward ray from the observer on the original arc and return, counting vertex crossings with a half-open rule.

Exit code 0 means the integers agree, 1 means a mismatch, and 2 indicates invalid input or a file error. Agreement checks this one polygonal instance. It gives no certificate for an infinite series, a general Jordan curve, or an inscribed square.
