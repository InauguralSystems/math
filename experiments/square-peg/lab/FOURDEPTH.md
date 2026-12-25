# Four signed depths at a fixed interior observer

Status: Proof draft A116 / L139

[Proof](notes/fourdepth.md) · [L139](../../../lemmas/analysis/L139-fourdepth.md) · [Example](examples/fourdepth.json)

Run from the lab directory.

```sh
python3 fourdepth.py examples/fourdepth.json --details
python3 fourdepth.py - < examples/fourdepth.json
python3 -m unittest -v test_fourdepth
```

The checker computes a local Jacobian and solves one inverse problem with specified nearest edges. It does not enumerate every choice of edges, determine the global degree, or check whether the observer lies on some inscribed square.

## Forward and inverse input

Supply a simple counterclockwise `polygon` and strictly interior `observer` $O$, with rational coordinates. Either supply `z` as a nonzero side vector and `t` as a rational in $(0,1)$ or supply `edges` and `depths_squared` as described below. Fractions can be entered as strings.

The order of all four-entry depth and edge lists is **X, Y, H, R**. With $J$ the positive quarter turn, use
$$
 X=O-tJz,\qquad Y=X+z,\qquad H=Y+Jz,\qquad R=X+Jz.
$$
The checker requires $X,R$ strictly exterior and $Y,H$ strictly interior. Each nearest point must be unique and strictly inside an edge, excluding vertex projections and ties. For a forward sample it also runs the inverse calculation and checks that the sample is recovered.

In inverse mode, `edges` lists four zero-based edge indices and `depths_squared` gives four positive rational numbers $Q_i$. The target simplex coordinates are proportional to $\sqrt{Q_i}$. For example, pipe this input to `python3 fourdepth.py -` from the lab.

```json
{
  "polygon":[[-4,-5],[4,-5],[4,-2],[1,-2],[1,2],[-1,2],[-1,-2],[-4,-2]],
  "observer":[0,0],
  "edges":[5,0,0,3],
  "depths_squared":[9,25,25,49]
}
```

The recovered vector is $(0,-4)$ with $t=2/5$, multiplier $1/5$ and simplex coordinates $(3,5,5,7)/20$. Its signed Jacobian is $-3/64$.

To solve, write $d=X-O$ and let $C_i$ be $0,I,I+J,J$ respectively. If edge $i$ starts at $a_i$ with vector $e_i$, put $n_i=\pm Je_i$ using signs $-,+,+,-$. With $k>0$ the unknown common multiplier, solve
$$
 n_i\cdot(O+d+C_i z-a_i)=k\sqrt{Q_i|e_i|^2}.
$$
These four equations in $(z_1,z_2,d_1,d_2,k)$ determine a line when independent. The condition $d\cdot z=0$ cuts it by a quadratic. Recover $t=-d\cdot Jz/|z|^2$ and verify each candidate against the full polygon, including the nearest-edge choices. The output `inverse` lists all accepted candidates for these edges. The tool rejects dependent equations, nonrational right-side coefficients, an identically vanishing quadratic and nonrational real roots. With a forward sample the products under the square roots are perfect squares since they are squared signed edge determinants.

## Jacobian and labels

Write $D_i$ for the four positive distances, $s=\sum D_i$ and $\xi_i=D_i/s$. For each displacement $w_i$ from the nearest point to the corresponding corner $P_i$,
$$
 L_i=d\log D_i=\frac{w_i\cdot dP_i}{D_i^2}
$$
has rational entries in coordinate order $(z_1,z_2,t)$. The reported `coefficient` is the determinant of the three rows $L_i-L_4$ for $i=1,2,3$. The oriented determinant of the first three normalized coordinates is exactly
$$
 \det D(\xi_1,\xi_2,\xi_3)=\text{coefficient}\,\xi_1\xi_2\xi_3\xi_4.
$$
Indeed the change from the first three coordinates to $\log(\xi_i/\xi_4)$ has determinant $1/\prod\xi_i$. Irrational values are kept as radicals using the displayed sum $s$, with `determinant_times_s4_squared` recording $(s^4\det D\xi)^2$. When all depths are rational the checker also differentiates the quotient directly.

The checker expands the coefficient using the four omitted-row minors in order with signs $-,+,-,+$. The squared determinants of the corresponding **unnormalized** depth triples are compared to $|z|^2$ times $4,2,2,4$ respectively. Multiplying each absolute bound by its omitted depth and summing gives $|\det D\xi|\le 2|z|/s^3$. Use `--details` for the rational logarithmic rows and squared triple determinants.

The labels are $e_R(O,Y),e_R(Y,H),e_X(Y,H),e_X(Y,O)$. Each path goes from an interior target to a first boundary encounter, along a boundary arc, then to the other interior target. The two exterior poles stay off these paths. Closing with a straight return computes the excess turns by winding, as in [A111](notes/sight.md).

## Example and signs

The example uses the [A115](examples/sideflux.json) polygon, $O=(3,1)$, $t=2/3$ and $z=(19/10,-33/8)$. The nearest edges are $(7,1,4,4)$ and the squared depths are
$$
 (1/7200,\ 81/58000,\ 29241/174400,\ 2209/43600).
$$
The labels are $(0,0,0,-1)$ and the coefficient is $-689824000/24111$. Changing only $z$ to $(13/4,-3/4)$ gives a positive coefficient $41096/9$ with the same labels. These local signs need not agree across different points.
