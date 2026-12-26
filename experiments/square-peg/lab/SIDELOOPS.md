# Tracing the boundary sides

Status: Proof draft

[A128 / L151](notes/sideloops.md) joins two directed sides at a three-corner contact. The checker follows each resulting circuit exactly for regular polygon data.

```sh
python3 sideloops.py examples/sideloops.json --compare --details
python3 sideloops.py examples/sideloops.json --length 70 --compare
python3 -m unittest -v test_sideloops
```

Use a positive simple `polygon` without repeating its first vertex, an interior `observer` and a positive `length` strictly less than $\sqrt2$ times the observer clearance. Use integers or rational strings. A filename of `-` reads standard input.

## What is traced

On two nonparallel edges the clocks of $U,V$ are affine in the side vector. The circle of possible vectors splits at vertex hits and at the three-corner contacts of [L141](SMALLTURN.md). No component lying entirely inside the edge cell can be missed. A whole circle in that open cell would average to a solution with $U=V$ in both edge interiors, contradicting simplicity. On parallel edges, including one edge used twice, a fixed length gives at most two displacement vectors and the clocks run on line segments.

The checker orders angular events by the rational half-angle coordinate on each quadrant, with adjacent quadrants one unit apart. It compares quadratic numbers from different fields by isolating one radical and squaring after a sign check. Each open interval is tested at an exact rational parameter. At every retained end the valence must be two after adding the switches.

Position winding uses the starting vertex, with a segment at each switch. On one polygon edge the path can be replaced by the straight segment between its end positions. Heading winding counts wraps of the angular parameter, including the quarter-turn switches. The checker independently recomputes their difference using real angle defects and forward-arc windings.

## Reading a circuit

Each circuit is oriented to give positive `position` winding when possible, breaking a tie by nonnegative `heading` winding. The signed totals `angle` and `lap` add to `difference`, which is heading minus position. The number of switches is `changes`. Their signed sum is `net_changes`.

On interior circuits `by_bad_ends` sums the arc windings on portions between consecutive switches of equal sign, grouped by zero, one or two bad endpoints. The middle entry modulo two equals `mixed`, computed independently at bad middle poles. The `bad_diagonal` bit uses the direct diagonal arc winding. It can differ from `mixed` on a polygon with squares. Likewise the support-loop transfer to $S,D$ requires global square exclusion.

With `--details` the steps and switch visits use signed one-based indices into `arcs` and `triangles`. Each arc lists side sign, starting and ending point indices, heading wrap and an optional switch index, with these stored indices zero-based. Switch labels record the three arc windings, the order bit, the angle defect and, for interior contacts, the three good-pole tests. A direction of traversal opposite to a stored arc negates its wrap.

With `--compare` the checker runs independent [square enumeration](search.py) and the [quarter-turn test](QUARTERCUT.md). Vertex coincidences, tangencies and squares on the cut can give `regular=false`. The two comparisons can also be unavailable individually. No regularization or claim of global square exclusion is made by this program.

## Repeating the perturbation check

Run this from the lab directory. Skip invalid inputs and leave nonregular comparisons uncounted. An arithmetic mismatch stops the run. The expected counts are 65 direct comparisons and 61 with a sector comparison too. Three pair contacts and one triangle contact fall on the sector boundary.

```python
import json
from pathlib import Path
from random import Random
from sideloops import check

base = json.loads(Path("examples/exactleg.json").read_text())["cut"]["polygon"]
rng = Random(6701)
direct = sector = 0
for _ in range(120):
    polygon = [[50*x+rng.randint(-38, 38), 50*y+rng.randint(-38, 38)] for x, y in base]
    data = dict(polygon=polygon, observer=[350, 450], length=rng.randint(37, 119))
    try:
        result = check(data, compare=True)
    except ValueError as err:
        if not any(word in str(err) for word in ("polygon", "clearance", "interior", "nonadjacent edges")):
            raise
        continue
    if result.get("comparison"):
        direct += 1
        sector += bool(result["sector"])
        if not result["sector"]:
            print(result["sector_reason"])
print(direct, sector)
```
