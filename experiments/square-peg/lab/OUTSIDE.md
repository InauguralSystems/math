# Comparing the two strict regions

Status: Proof draft

[Proof and formal tables](notes/outside.md) · [L131](../../../lemmas/topology/L131-outside.md) · [Original inside count](ROUTE.md) · [Example polygon](examples/outside.json)

From this directory run

```sh
python3 outside.py examples/outside.json --details
python3 -m unittest -v test_outside test_route
python3 review.py --outside outside.pdf
```

Use a simple counterclockwise polygon with rational coordinates and three increasing, zero-based vertex indices in `supports` on its convex hull boundary. Use `-` to read JSON from standard input. PDF generation is optional and uses the [review dependencies](README.md).

The program uses the [L104 loop](notes/route.md) and exact rational intersections. It classifies the fourth corner $R$ by winding. A square on a tested loop, a collinear contact, a target hitting a vertex, or a hit at a step endpoint gives `regular: false` and no polygon totals. This includes the extra diagonal test on the loop with its endpoints swapped.

* `signed` uses entry of the tested vertex **into the interior** as $+1$ on both readings of $R$. `mod_two` reduces each total modulo two.
* `S` and `D` are the L104 counts. `S_out` and `D_out` use the exterior winding flags of §3. `T` and `J` test the boundary triangle alone on the exterior. `H` and `K` count failures detectable only with the interior direction to $R$. The checker requires $S=-T-H$ and $D=-J+K$.
* `loop_checks` tests the signed balances (8)–(11) for every label, using the transposed loop in (11). `three_gaps_on_this_loop` reports (2) separately. Polygons may have squares off the tested loops, so this last identity and the odd parity conclusions need not hold.
* `--details` includes the contacts and the transposed diagonal. The times are in edge units, in order $U,P,Q$. The labels are $(a,b,c,d,n,g)$ inside and $(a,c,g,h,j)$ outside. The boundary triangle uses $(a,c,g)$ and `t` is $t_0=c+g-a$.
* `formal_controls` checks two signed tables against the same equations, including (2). They have identical exterior counts and different interior parities. They test the logic of these equations alone.

In the example, the contacts at $(0,15/2,19/2)$ have zero boundary angle defects. At $P$ the direction to $R$ makes one extra turn. Look for `P_ok: false` at these times in the side and diagonal lists. The signed totals are $H=-1$ and $K=1$. The second polygon in §6 is a regression test for the change in a boundary angle across an exterior interval.

The [two orientation tests](APERTURE.md) explain the additional signed totals $X,Z,W$ from A109 and give geometric conditions for the two corrections to vanish.

The [two exterior windings](SPLITPOLE.md) recover $D$ by retaining both angles along the mixed diagonal. A110 excludes the second formal table with this additional identity.
