# Right angles on the two arms of a marked chord

Status: Proof draft

[Argument A94](notes/armdegree.md) · [L117](../../../lemmas/topology/L117-armdegree.md)

~~~sh
python3 armdegree.py examples/armdegree.json --witness
python3 -m unittest test_armdegree
~~~

Supply a simple counterclockwise polygon with rational coordinates. Use integers or quoted fractions for exact input. The optional `marks` are distinct times in one lap, measured in edges from vertex zero. Omitting them selects a diameter pair. Each completion of the marked chord must put at least one corner outside the closed polygon. A single hyphen reads JSON from standard input.

## Reading the result

Each row uses its own pivot $A$. The open arc from there to the other mark in positive order is $I$, and the arc back is $J$. At a contact,
$$
        U=A+i(Q-A),\qquad R=U+Q-A\text{ is interior}.
$$
The two letters in `parts` locate $U$ first and $Q$ second. For instance `IJ` means $U$ on the outgoing arm and $Q$ on the incoming one. Each degree is signed using the two increasing polygon times in that order.

| Field | Meaning |
|---|---|
| `same` | Sum of `II` and `JJ` |
| `cross` | Degree in `IJ` |
| `exchange` | Predicted exchange count under the no-square hypothesis, `same + 2*cross` |
| `total` | Sum of both predictions |
| `parity` | Residue of that sum modulo two |

The degree in `JI` is reported for comparison only. Even a family there extending to the pivot does not enter the formula. A simultaneous boundary hit supplies a square in any rectangle.

* `marked_square` supplies exact coordinates for a square at a mark.
* `even_total` gives the parity obstruction of A94. It proves existence without locating the square.
* `inconclusive` means a required count or exterior ray test failed, or the predicted sum was odd.

The optional `--witness` uses an independent search over all polygon sides. In the example at time 1 the two `II` pieces contribute $+1$ and $-1$. The `IJ` degree is $-1$, so this pivot contributes $-2$. At time 3 all four degrees vanish. The total is even. The independent search finds a square of squared side $360/2209$.

## Exact cuts

The calculation moves $U$ and tests $Q_*=A-i(U-A)$ on the second arc. The residual $Q-Q_*$ equals $i$ times the residual of A94, preserving orientation. The [rectangle calculation](SPLIT.md) cuts at boundary hits of the last corner and retains whole intervals where it is interior. The `pieces` list contains one degree per retained interval, possibly zero. No isolated-root assumption enters this calculation.

At the remote mark chord exclusion rules out any retained contact. At the pivot the square would collapse. The field `radius_squared` gives the minimum squared distance $r^2$ from the pivot to any other cut vertex or nonincident segment. Inside this disk the only boundary pieces are the two incident rays. For an incident segment of length $D$ cut the moving point at fraction $r^2/(4D^2)$ from the pivot. On the omitted part $U,Q_*,R$ all stay strictly inside the disk. Their directions are constant there. Thus checking coincidence with the second arm and the side of $R$ at the cut detects any family continuing to the pivot. Exact rational segment intersections retain the endpoints of overlaps.

Every polygon mark has a straight initial arm. Its graph axis may tilt by $22.5^\circ$, and A94 §4 allows a further tilt of strictly less than $22.5^\circ$ for the opposite ray. The exterior ray test accepts precisely interior angles below $225^\circ$. For outgoing and incoming vectors read away from the pivot, write $s$ for their determinant and $c$ for their dot product. The test is $s\ge0$ or $c<0$ and $s>c$.

These computations concern the given polygon. Passing on approximations does not give the same contact degrees on an arbitrary limiting Jordan curve.
