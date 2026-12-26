# Changes of farthest vertex

Status: Proof draft · [A88](notes/farthest.md) · [L111](../../../lemmas/geometry/L111-farthest.md)

The checker implements the Euclidean polygon test of A88 §2. It compares the two **signed** winding totals, including switches that run backward along the curve. In the supplied example both totals are odd, but one is $+1$ and the other $-1$. Their difference forces a square.

```sh
python3 farthest.py examples/farthest.json --witness
python3 farthest.py - < examples/farthest.json
python3 -m unittest test_farthest
```

Use a counterclockwise simple polygon under `polygon` or `xy`. Vertices are two rational coordinates. The closing vertex is optional. Coordinates may be integers, decimals or fraction strings. The checker uses exact arithmetic. Vertex indices start at zero and one time unit traverses one edge.

## Following the farthest points

The pivot $P$ follows the original traversal. Along an edge each pair of squared distances to two vertices has an affine difference. The checker intersects the inequalities for a vertex to be farthest over the entire polygon. The resulting nontrivial intervals are reported under `legs`. Persistent ties use the least vertex index. At each cut use the choices on the two incident open intervals. An additional vertex attaining the maximum only at the cut is included in the event's `ties`.

When the chosen vertex changes, the pivot pauses at its exact rational time, possibly inside an edge. The moving point $Q$ follows the arc from `old` to `new` avoiding the pivot. Each entry of `events` gives this arc's length in edges and direction $+1$ or $-1$. The total signed length must equal one lap. The times for $Q$ continue through the seam, so intervals can decrease or go beyond the input period.

For a switch the checker also computes the nearest point of the moving arc to the pivot. It projects onto each closed segment and reports `minimum_squared` and a minimizing time. The flag `enters_inner_disk` tests whether twice that minimum is strictly below `radius_squared`, the squared farthest distance. An interval with both completed corners interior requires this flag. A square hit may occur at equality.

## Signed contributions

The `plus` test uses directed side $(A,B)=(P,Q)$ and `minus` uses $(A,B)=(Q,P)$. In either case put $D=A+i(B-A)$ and $C=B+i(B-A)$. The two signed-distance coordinates belong to $D,C$ in that order. In the notation of A88 these are $U,V$ for `plus` and $V,U$ for `minus`.

The checker cuts the two affine target paths at all boundary contacts, keeping both ends of any collinear overlap. On each open piece a midpoint decides the two inside tests. The field `runs` lists maximal intervals with both targets strictly inside and the boundary corner at each end. A switch `CD` contributes $+1$, a switch `DC` contributes $-1$ and a return to the same axis contributes zero. Intervals are already read in the direction traveled. No further sign adjustment is needed.

If both targets are on the boundary simultaneously, the field `hits` lists the connected components of such times. Each entry gives a closed interval, possibly a singleton, and the exact square at its first time in traversal of the switch. The square vertices and their input times are in counterclockwise geometric order. Affected weights and winding totals are null. All other events are still checked.

## Outcomes

* `square_on_switch` gives a direct square in the event data.
* `unequal_windings` or `even_winding` contradicts the necessary equality of the two totals to one odd integer.
* `inconclusive` means both totals agree and are odd. This test leaves the existence question undecided.

A successful test also reports a squared side lower bound by [A85 §4](notes/faces.md). The same gap argument works because each loop has degree one in the ordered chord cylinder. At every step one clock is fixed and the other moves monotonically without meeting it. Thus their smallest circular separation occurs at a step endpoint. The checker caps this gap at one quarter lap, then uses [sectors.py](sectors.py) to minimize squared spatial separation over **all real times** with at least this gap and divides by two.

With `--witness`, after a successful winding comparison the checker independently searches the square solution cells as in [faces.py](faces.py). The direct switch witnesses are always included, even without this option. The optional search can be more expensive than the winding calculation.

## Controls

The supplied eight-vertex example has five changes, including one at time zero. Only the last, at pivot time $971/190$, has a nonzero contribution. The vertex changes from 1 to 3. The two totals are $+1,-1$, the squared side lower bound is $512/73$ and a separate exact square has squared side $259920/10201$.

This input has a nonzero **backward** switch.

```json
{"polygon":[[3,0],[10,10],[0,5],[-2,2],[-9,0],[-3,-3],[0,-7],[9,-9]]}
```

At pivot time $379/48$ the second clock runs from vertex 4 down to vertex 1. Its `plus` contribution is $+1$, on the descending interval from $127/48$ to $223/96$. The tests also cover a persistent tie, a three-way tie, equal odd totals and a continuous interval of exact squares.
