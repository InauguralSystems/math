# Exact aperture check

Status: Proof draft

[Proof, A141](notes/cornercone.md) · [Record L164](../../../lemmas/topology/L164-cornercone.md)

Run from the lab directory with Python 3.10 or later.

```sh
python3 cornercone.py examples/cornercone.json --details
python3 -m unittest test_cornercone
python3 review.py --cornercones cornercones.pdf
```

Each entry of `corners` consists of four nonzero planar vectors in a supporting upper half-plane. Use integers or rational strings. Give the lower and upper angular bounds of the outgoing arm, then the lower and upper bounds of the incoming arm read away from the corner. Traverse the original curve counterclockwise. The bounds need only contain the limiting directions.

The tool checks the **numerical inequality on the supplied sectors**. The gap projections, the list of corners and the directional bounds for the curve must be justified separately. Touching or overlapping sectors fail this sufficient test. A failure says nothing against existence of a square.

For angular separation $g>0$ and smaller width $m$, `drop_vs_two` compares $\cot(g/2)-\cot(g/2+m)$ with 2. Only $-1$ passes. A zero width gives zero drop. Otherwise set $p=\cot g$, $d=\cot m$ and $c=p+\sqrt{1+p^2}$. The sign to test is the sign of
$$
         \tfrac12((c-1)^2-2d)=(p-1)p+1-d+(p-1)\sqrt{1+p^2}.
$$
The checker compares rational squares only after checking the signs. Use `--details` for the coefficients.

The three rows of the [example](examples/cornercone.json) share $c=4$ and vary just the final direction.

| Final ray | $\cot m$ | Drop | Strict test |
|---|---|---|---|
| $(-456,217)$ | $99/20$ | $340/179$ | passes |
| $(-42,19)$ | $9/2$ | $2$ | inconclusive |
| $(-19,8)$ | $4$ | $17/8$ | inconclusive |

The tests include a perturbation of a ray at forty-digit scale and a comparison with trigonometric evaluation on 1,365 ordered quadruples.
