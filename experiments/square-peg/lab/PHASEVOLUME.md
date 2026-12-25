# Two signed evaluations of a phase degree

Status: Proof draft

[Proof](notes/phasevolume.md) · [L140](../../../lemmas/topology/L140-phasevolume.md) · [Example](examples/phasevolume.json)

Run from the square peg lab directory.

```sh
python3 phasevolume.py examples/phasevolume.json --details
python3 -m unittest -v test_phasevolume
```

Give a simple counterclockwise `polygon` and a rational `gap` strictly between zero and one. The default gap is half a lap. Traversal takes one time unit per edge. The program computes A117 (3) from two contact lists at the same traversal gap. It uses no observer.

Move $R,X$ one lap with $X$ the prescribed fraction of a lap ahead of $R$. In geometric order $R,X,Y,H$, test both $Y$ and $H$ against the polygon. For each hit with the other completed point inside, read the windings $k_Y,k_H$ of the arc from $R$ to $X$ closed by its straight return. At a boundary target take a short inward step crossing no other edge or return segment. Check the winding there against the sum of endpoint angle defects and verify $k_Y-k_H=j-c$.

The output key `labels` is $(-k_Y,j,c)$, where $j,c$ measure the lifted turns from $Y$ to $H$ based at $R,X$. The real phase equals the input gap minus $k_Y$. Each entry of $Y$ contributes $+1$ and each entry of $H$ contributes $-1$. Exits reverse these signs. The sums must agree for each label. The program returns `regular: false` on the listed degeneracies, including overlap, vertex contact, a hit at a moving-side breakpoint and an inscribed square at the chosen gap.

The example uses the polygon of A115 and A116 with gap $13/29$. Nine retained $Y$ contacts and seven $H$ contacts give the same table.

| Labels | $Y$ degree | $H$ degree |
|---|---:|---:|
| $(-1,0,0)$ | 1 | 1 |
| $(0,-1,0)$ | 0 | 0 |
| $(0,0,0)$ | −2 | −2 |

At gap $1/4$ the same polygon gives total zero. The different totals are consistent with inscribed squares at intervening gaps. The tool checks the local degree evaluations only. It makes no inference that the global hypothesis of A117 §5 holds.
