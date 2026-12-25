# L11 · Local crossing tests

Status: Proof draft

Depends on: L1, L5

Local boundary crossings can force four compatible contacts. Each criterion below is sufficient under its own hypotheses.

## Four crossings

Use centers $A=(-1,1), B=(1,1), C=(1,-1), D=(-1,-1)$ in **clockwise** order. Give the top rectangles horizontal axes and the bottom rectangles vertical axes, half-width $\delta$ and half-length $L$ with $0<3\delta\le L<1$. Assume a compact connected boundary crossing between the short ends of each rectangle.

For points in the crossings let $h=y_B-y_A$ and $w=x_C-x_D$. The square equations predict

$$
x_A=x_D-h,\quad x_B=x_C-h,\quad y_C=y_B-w,\quad y_D=y_A-w.
$$

Each prediction differs from its nominal position by at most $3\delta$. For path crossings the errors thus have opposite weak signs on corresponding faces of the parameter cube. Poincaré–Miranda supplies a common zero. For compact connected sets use arbitrarily fine chains, join successive points within each convex box and pass to a convergent subsequence. The two adjacent side vectors are $(w,h)$ and $(h,-w)$, so the side is at least $2-2\delta$.

The [four-crossing demonstration](../../experiments/square-peg/crossings/Four_Crossings.html) gives a sharpness control. Fix $y_A=1+\delta$, $y_B=1-\delta$, $x_C=1+\delta$, $x_D=-1+\delta$ on straight crossings. Both predicted top contacts shift right by $3\delta$, beyond the ends when $L<3\delta$.

## Independent directions and two arcs

For disjoint boxes in [L1](L01-square-completion.md) order write the residual as $\Phi(p)+Tt+Nv$ in longitudinal and transverse coordinates. Assume each path crosses between $t_j=\pm L_j$ with $|v_j|\le\delta_j$. If $T$ is invertible and $|T^{-1}\Phi(p)|+|T^{-1}N|\delta\le L$ entrywise, the same face argument applies after multiplying by $T^{-1}$. The [circle calculation](../../experiments/square-peg/observer/local.md) reaches equality. [Check its matrices](../../experiments/square-peg/observer/circle.py).

For a horizontal base and a continuous return arc strictly above it except at endpoints and between the endpoint verticals, split the return at maximum height. Shear the left portion by $(x,y)\mapsto(x+y,y)$. The paths reverse endpoint order in the horizontal strip and intersect at positive height $h$. Undoing the shear gives upper contacts separated by $h$ and hence a square on the base. The [rough-base variant](../../experiments/square-peg/observer/cross.md) uses [L5](../topology/L05-isolated-parity.md) and additional height-band and endpoint margins. Its [folded example](../../experiments/square-peg/observer/folded.py) gives a side bound of $0.9$. Generic pairs of arcs carry no such guarantee.

[Square peg inventory and notation](../../conjectures/square-peg/Square_Peg_Lemmas.md)
