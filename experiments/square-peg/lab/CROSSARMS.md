# Comparing paths on two complementary arcs

Status: Proof draft · [A89](notes/crossarms.md) · [L112](../../../lemmas/topology/L112-crossarms.md)

The checker computes the two integers $k_+,k_-$ along each of two chosen paths. It also compares the paths separately between consecutive meetings. In the supplied example both paths give $(0,1)$, but their local differences force a square side across the arms in **each of two disjoint parameter regions**.

```sh
python3 crossarms.py examples/crossarms.json --witness
python3 crossarms.py - < examples/crossarms.json
python3 -m unittest test_crossarms
```

## Input

Use a counterclockwise simple polygon under `polygon` or `xy`. Coordinates and times may be integers, decimal numbers or rational strings. The closing vertex is optional. The checker uses exact arithmetic.

* `marks` gives two distinct vertex or fractional edge times $a,b$ in $[0,n)$ for $n$ edges. If omitted the checker uses the first diameter pair in lexicographic vertex order. On using the chord in either direction at least one further corner must be strictly exterior, as in [A82](notes/split.md).
* `schedules` gives exactly two lists of nodes $(s,t)$ in the unit square. Each runs from $(0,0)$ to $(1,1)$ with both coordinates nondecreasing. A single clock may pause. Repeated consecutive nodes and the two collapse points $(0,1),(1,0)$ are excluded. Join nodes by straight segments in these coordinates.

The first clock runs along the positive arc from $A=p(a)$ to $B=p(b)$ and the second along the complementary arc from $B$ to $A$. With $l=(b-a)\bmod n$, the physical points are
$$
      P=p(a+ls),\qquad Q=p(a+l+(n-l)t).
$$
If schedules are omitted, the first visits $(3/4,0),(1,1/4)$ between the endpoints. The second is its reflection across $s=t$.

## Outcomes

* `different_counts` gives a nonzero winding on at least one region between paths. Every entry in `differences` certifies a side between the **open** arms, with orientation given by `direction`. The two global counts may agree if several regions contribute opposite signs.
* `square_on_schedule` reports a direct square. Any affected value of `k` is null and the first exact hit is recorded under that schedule and direction, even if another direction certifies a local difference.
* `even_sum` gives an even value of $k_++k_-$ for a complete schedule. The schedule followed by its transpose makes one circuit in the ordered chord cylinder. Odd winding would be necessary in the absence of a square. This conclusion allows the square anywhere on the polygon.
* `inconclusive` means the two paths passed the necessary tests. It carries no conclusion about the absence of a square.

For `plus`, the counterclockwise geometric square starts with $P,Q$. For `minus`, it starts with $Q,P$. An output `pair` always lists $s,t$ in the original arm order. The optional `--witness` searches for exact samples for successful winding tests. This additional search can be more expensive than the comparison itself.

## Exact calculation

For the directed side $X,Z$, the two target points are $D=X+i(Z-X)$ and $C=Z+i(Z-X)$. The turn is measured on $(\delta(D),\delta(C))$, with signed distance positive inside. Exclusion places both endpoints outside the closed positive quadrant.

Subdivide each step at all polygon vertices of both clocks. Then $D,C$ are affine, so the checker can split at all boundary hits, including both ends of a collinear overlap. It tests the resulting breakpoints and a midpoint of each open piece. A stationary target needs no extra cuts. A simultaneous boundary hit gives the actual square directly.

The signs of the two distances distinguish the four axes and four open quadrants. Replace each open quadrant by its bisector and number the eight directions from 0 on the positive horizontal ray, increasing counterclockwise. Consecutive readings now differ by at most one eighth of a turn after unwrapping. Each piece stays within one closed quadrant or on an axis, so the replacement preserves every whole-turn correction. For an open path the checker subtracts the endpoint change on the branch with its cut in the first quadrant, then divides by eight to get $k$. In a comparison the endpoint errors cancel because the two paths meet.

## Why the localization works

Use $u=s+t$ as the common path parameter. Both schedules become graphs of $s$ over $[0,2]$. Split at every meeting, including tangencies and the ends of shared segments. On each maximal open interval of disagreement the first graph followed by the reversed second graph bounds a Jordan region. Its winding on the signed-distance pair is the reported `difference`. A nonzero winding forces a simultaneous boundary hit strictly inside that region. This works separately for each direction and does not require a parity argument.

The forward time gap from $P$ to $Q$ is affine on the entire parameter square. Its smallest circular value on a closed region is attained at a boundary vertex. The checker reports this gap in laps and uses [sectors.py](sectors.py) to minimize squared spatial separation over all real times with at least that gap. The two points are adjacent vertices, so the result directly bounds their squared side. For `even_sum`, the more general bound of [A85 §4](notes/faces.md) applies with a quarter-lap cap and a factor of one half on squared distances.

The optional search uses exact square solution cells from [components.py](components.py). Each cell is connected. A cell with an ordered side in a reported region cannot leave it without producing a hit on one of the two paths in that direction. Therefore a cell vertex suffices. The checker verifies nonzero parameter winding for the returned pair and checks the side bound.

## Examples

The minimal input below uses both defaults.

```json
{"polygon":[[0,0],[3,0],[0,3]]}
```

The two schedules give $(1,0)$ and $(0,1)$. Both sums are odd. The comparison finds a square of side $3/2$ with normalized arm pairs $(1/2,1/4)$ and $(1/2,3/4)$ for its two directed tests.

In [the supplied example](examples/crossarms.json) the paths cross at $(1/2,1/2)$. The two minus differences are $-1$ before that meeting and $+1$ afterwards. Each region gives squared side at least $900/53$. The witness search finds squared sides $3205261/40804$ and $6890/81$. Distinct regions in general can detect different sides of one square.
