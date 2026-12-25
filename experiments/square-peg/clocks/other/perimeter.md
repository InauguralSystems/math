# A simple limiting shape with maximum arclength separation going to zero

For an inscribed square, H is the larger of the two shorter cyclic traversal gaps between opposite vertices, in units of a full lap. This example forces the **maximum over all inscribed squares** to zero under normalized arclength. The same polygons have maximum H exactly 1/2 under a common reference clock. The distinction between geometric and parameterized convergence is essential.

## Polygon sequence

Start with the triangle (0,0), (1,0), (0,1). For each integer k ≥ 4, replace the bottom segment from x = 1/8 to x = 1/4 by 16k² equal downward triangular teeth of height h = 1/(8k). The base of each tooth is split into two equal horizontal steps. The bottom remains a graph, so the polygon is simple and its Hausdorff distance from the triangle is at most h.

For arithmetic, put S = 256k² grid units per unit of physical length. Each horizontal tooth step has length 1 in grid units, and its vertical rise or fall is M = 32k. There are A = 32k² steps, giving a corrugated arc length W = A√(1+M²)/S. The rest of the perimeter has length U = 15/8 + √2. In particular W ≥ 4k, and U < 7/2.

## Why a square cannot straddle the corrugation and the upper sides

Write B for the entire bottom graph, including (0,0) and (1,0). Assume a square has a corner P = (x,y) on the corrugated part. Then 1/8 ≤ x ≤ 1/4 and −h ≤ y ≤ 0. Each corner outside B must lie on the left side or the hypotenuse. Its distance from P is at least 1/8. We consider the possible numbers of corners on B.

- **Three.** Among any three square vertices the vertical range is at least half the diagonal. Indeed the two perpendicular side vectors meeting at their middle corner have vertical components whose squared sum is the squared side length. This would force the diagonal to be at most 2h ≤ 1/16.
- **Two, opposite.** The other diagonal must have the same midpoint, impossible since both its endpoints are strictly above y = 0.
- **Two, adjacent.** Let Q be the other bottom corner. The opposite side is the translate of PQ by a vector (a,b) with |a| ≤ h and b > 0. P + (a,b) has positive horizontal coordinate so lies on the hypotenuse. Thus b = 1 − x − y − a ≥ 3/4 − h. The absolute horizontal component of Q − P equals b. It must be positive since Q has nonnegative horizontal coordinate. Then the coordinate sum of Q + (a,b) is at least 1 + b − h > 1, which is impossible.
- **One.** Two of the other three corners must lie on one straight side. This is a supporting line, so the two are adjacent. If it is the left side, the corner adjacent to P on the parallel opposite side must be (x,y+x), which is on neither upper side. If it is the hypotenuse, the other corner on the parallel line through P must be (0,x+y). Translating by (x,x) toward the hypotenuse would give coordinate sum 3x+y ≤ 3/4, again impossible.

Thus every square that touches the corrugation has all four vertices on B.

## Exact upper bound and matching witness

A square on a graph cannot have a vertical edge. Its uniquely leftmost and rightmost corners are opposite and have intermediate heights. Neither can be at y = 0, the maximum possible height of B. Both therefore lie inside the corrugation, as do the two other vertices.

Use local grid coordinates measured from the left endpoint of the corrugation. The height function is the period-two triangular wave

    f(z) = −M (1 − |(z mod 2) − 1|).

Write b for the horizontal span of the square and d for the absolute vertical difference between its two horizontally extreme vertices. Then its vertical span is b, and its two vertically extreme vertices have horizontal separation d. The function f has Lipschitz constant M, so b ≤ Md. Also b ≤ M. The number M is an even integer period of the extended triangular wave. Hence the height difference d at horizontal displacement b is bounded by M(M−b), by comparing to the displacement M. Combining the two inequalities gives

    b ≤ M³/(M²+1).

Equality holds. Set b = M³/(M²+1), d = M²/(M²+1), c = (M+1)/2. Use a square centered at (c,−M/2) with diagonal vectors (b,d) and (−d,b). Since M is divisible by four and A ≥ 4M, the four endpoints lie in the corrugation and substitution in f gives exactly their four heights. The script verifies all four coordinates and the six squared distances with rational arithmetic.

Distance along the corrugation is horizontal displacement times √(1+M²)/S. The endpoints of either diagonal are separated there by less than half a lap since b ≤ M ≤ A/4. The longer of those two gaps in physical units at the maximizing square is

    b√(1+M²)/S = 4M/√(1+M²) > 7/2.

Any square avoiding the corrugation has all its corners on the complementary arc of length U < 7/2, so cannot do better. This proves the exact maximum

    Hmax = [4M/√(1+M²)] / (W+U) < 1/k.

Under the **equal-edge clock** used in the initial experiment, each of the A corrugation steps and the four remaining edges takes the same time. The same witness and bound give exactly Hmax = b/(A+4) < 1/k, since b > 4. Its clock also loses continuity in the limit, as the first edge alone covers distance 1/8 in time 1/(A+4).

The maximizing square shrinks physically. Meanwhile the square with corners (0,0), (1/2,0), (1/2,1/2), (0,1/2) remains inscribed at every level.

## What happens to the limiting curve

With the normalized **reference triangle clock**, assign each point on B the time x/(2+√2), keeping the triangle's other two sides unchanged. The parameterized polygons converge uniformly to an injective map of the circle around the triangle since the maximum positional error is at most h. The fixed square above has its first and third corners half a lap apart under this clock, so Hmax = 1/2 exactly.

With **normalized polygon arclength** starting at (0,0), reaching (1/8,0) takes time 1/[8(W+U)] → 0 even though the two points stay 1/8 apart. This precludes a uniformly convergent subsequence with continuous limit. Changing the starting point cannot restore uniform equicontinuity. There is no contradiction with the implication for uniformly convergent injective parameterizations.

So simplicity of the limiting image permits collapse of this statistic under a fixed rule such as normalized arclength. Uniform convergence of the actual timed traversals to a simple parameterized curve is a stronger requirement. This example does not settle that stronger question.

## Reproduce

Run `python3 perimeter.py`. The script iterates through the tooth edges and checks the exact matching square and inequalities for seven levels. The proof handles all other squares analytically. CSV decimals are rounded for presentation. The maximizing square coordinates are exact fractions.
