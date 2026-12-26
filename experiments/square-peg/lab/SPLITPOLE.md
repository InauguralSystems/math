# Comparing the two exterior windings

Status: Proof draft

[Proof and signed identities](notes/splitpole.md) · [L133](../../../lemmas/topology/L133-splitpole.md) · [Earlier balances](OUTSIDE.md) · [Example polygon](examples/splitpole.json)

From this directory run

```sh
python3 splitpole.py examples/splitpole.json --details
python3 -m unittest -v test_splitpole test_outside test_route
python3 review.py --outside outside.pdf
```

The input is a simple counterclockwise polygon with rational coordinates and three increasing vertex indices on the convex hull boundary, starting at zero. Use `-` for standard input. The code uses the same exact arithmetic, transposed diagonal and irregular cases as [outside.py](OUTSIDE.md). A result with `regular` set to false reports the obstruction and omits the polygon counts.

On the exterior diagonal $P$ is tested with $R$ strictly outside. Wind the forward arcs $UP,PQ$ around $R$ with straight returns. Read the signed totals as follows.

| Field | Meaning |
|---|---|
| `exterior_bad` | Either winding is nonzero, counting each hit once. This equals the interior `D`. |
| `exterior_good` | Both windings vanish. This equals $-D$. |
| `nonzero_sum` | The single winding on the diagonal is nonzero. |
| `cancellation` | Nonzero windings cancel. This equals the interior correction `K` of A108. |

With `--details` the three tables compare every four-tuple in A110 (4), including bins with net count zero. The two diagonal contact lists use clocks in the order $U,P,Q$, in edge units. In the interior list the endpoints have already been swapped. The formal controls run independently of the polygon. The controls numbered 0 and 1 are A108's pair, and 2 uses the alternative exterior rows in A110 §5.

The example uses supports 0, 3 and 11. The exterior hits with a nonzero pair have $(h,j)=(0,-1)$ and $(1,-1)$, each with sign $+1$. Thus $D=2$, including $K=1$. Change the supports to 0, 2 and 11 to recover the A108 loop with $D=0$ and $K=1$. The polygon has squares elsewhere. The checker reports `S_on_loop` separately because agreement of the two diagonal tests on one loop gives no global square exclusion.
