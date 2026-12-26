# Right trapezoids at a prescribed clock gap

Status: Proof draft

[A133 / L156](notes/clocktrap.md) sends an observer to the boundary of the Jordan disk. This tool checks its fixed-loop signed identity on polygons.

```sh
python3 clocktrap.py examples/clocktrap.json --details
python3 clocktrap.py examples/clocktrap.json --gap 29/10
python3 -m unittest -v test_clocktrap
```

Give a simple counterclockwise polygon in `polygon` and a positive `gap` less than its edge count. Use rational strings or integers. A dash reads standard input. Each polygon edge has one unit of time. Divide the input gap by the edge count for the period-one convention of A133.

## Independent counts

* For the side count prescribe $T,P$ with $T$ at the input forward gap from $P$. Complete the square and count $S$ entering when $Q$ is strictly interior. On each interval of linear motion this is a linear crossing test.
* For the trapezoids split the first clock whenever $P$ or $T$ crosses a vertex. Choose edges for $S,Q$ and solve the two linear equations $Q=S+i(S-P)$ in three clocks using [the observer routines](SIGHT.md). On the resulting line $(T-P)\cdot(S-P)=0$ is quadratic. Retain only the open segment $T\in(P,R)$ where $R=P+i(S-P)$. Compute signs from the determinant of A133 (3) in the first clock and the fraction $v$.

All geometry uses rationals and real quadratic roots. The tool checks the two signed tables are negatives of each other for every pair of labels. `side` and `total` have rows `[at_T,at_P,count]` omitting zeros. When no missing corner lies on the boundary, `outside` uses `[at_R,at_P,count]`, and `inside_at_P` groups by the pair at $P$ alone. With `--details` the four exact times are in geometric order $P,S,Q,T$. The `order` string gives the cyclic traversal order from $P$.

A square on the prescribed loop or a degenerate intersection may return `regular=false` with a reason. A square with $T$ strictly between $P,R$ is included in the total and flagged by `boundary`. In that case the two strict tables are omitted. A verified total checks A133 §2 only. The exterior equality and interior cancellation use global square exclusion.

## Repeating the stress check

Run from the lab directory. The expected totals are 126 regular inputs with 915 roots, 581 exterior roots and 21 inputs with a missing corner on the boundary.

```python
from fractions import Fraction
import json
from pathlib import Path
from random import Random
from clocktrap import check

base = json.loads(Path("examples/exactleg.json").read_text())["cut"]["polygon"]
rng = Random(156)
regular = roots = exterior = boundary = 0
for _ in range(160):
    polygon = [[50*x+rng.randint(-38, 38), 50*y+rng.randint(-38, 38)] for x, y in base]
    data = dict(polygon=polygon, gap=Fraction(rng.randint(1, 599), 100))
    try:
        result = check(data)
    except ValueError as err:
        if not any(word in str(err) for word in ("polygon", "nonadjacent edges")):
            raise
        continue
    if result["regular"]:
        regular += 1
        roots += result["count"]
        exterior += result["exterior"]
        boundary += bool(result["boundary"])
print(regular, roots, exterior, boundary)
```
