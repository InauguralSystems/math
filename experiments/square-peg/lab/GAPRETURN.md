# Endpoint returns on a polygon

Status: Proof draft

[Proof, A140](notes/gapreturn.md) · [Record L163](../../../lemmas/topology/L163-gapreturn.md)

Run from this directory with Python 3.10 or later.

```sh
python3 gapreturn.py examples/gapreturn.json --details
python3 -m unittest test_gapreturn
python3 review.py --gapreturns gapreturns.pdf
```

Give a simple counterclockwise polygon in `polygon`, with integers or quoted rational coordinates. For every open gap between contacts with the hull boundary the checker tests both orientations. The reflected case reverses the clock and negates the vertical coordinate. Gap indices in the outer list refer to the original polygon. Within each case the gap starts at clock zero and each edge takes one unit of time.

For the indicated endpoint $V$, take $R=V+w$, $S=V-iw$ and $Q=V+(1-i)w$. Each entry of `labels` lists the pairs $(h,j)$ realized by the two named targets on the open gap. For RS and RQ the third target must be strictly inside the polygon. For SQ the pole $R$ must be strictly inside this gap's exterior pocket. With `--details` one sample per pair and reading gives $w$ and the two clocks in the order named.

The three preimages in the $w$ plane are polygonal. Intersect two open gap paths, cutting also where the third sign can change. The SQ sign uses the closed pocket boundary, including its chord. Test the breakpoints and a midpoint of each intervening overlap. On a strict cell the pole labels are constant by continuity of the lifts. At a boundary pole compute the defect along a path avoiding it. For an interior target enter along the last straight segment from the boundary. At an exterior pole use the winding of a forward arc closed by a straight segment.

The list `possible` retains a nonzero pair only if all required RS and RQ hits exist and the simultaneous SQ test passes. At a common required endpoint SQ must occur there with that same pair. For split requirements a reflected SQ with the reversed pair is allowed. These are existence tests. They omit the degree and connectedness requirements.

In the [example](examples/gapreturn.json) the original orientation gives these exact values at $A$.

| Reading | Two gap clocks | Pair |
|---|---|---|
| RS | $17/5,29/5$ | $(-1,0)$ |
| RQ | $9/7,22/7$ | $(-1,0)$ |
| SQ | $5,4$ | $(-1,0)$ |

This pair would require RS and RQ at $B$. Both are absent. The reflected orientation has only the zero pair. The field `excludes_odd_D_assuming_no_square` expresses a conditional exclusion from A140. It makes no assertion about the actual parity on a polygon with squares.
