# L25 · A transverse inner crossing in place of winding

Status: Proof draft

Depends on: L1

The inner path may run straight out of the center. A transverse displacement can supply the face sign usually obtained from winding.

## Statement

Fix the origin and $0<d\le r/10$. Let $T$ cross from radius $1.3r$ to $1.6r$ within that annulus. Take two middle paths $P_1,P_2$ at radii in $[r,r+d]$, each spanning at least $7/6$ turn more than $T$ in continuous angular range. Require every radius on $P_1$ to exceed every radius on $P_2$. Let $Q$ join zero to $X_*$ inside the closed disk of radius $r/2$. All paths are continuous on compact intervals.

For every $Y$ on $T$ with $2r^2\le |Y|^2+|X_*|^2\le2(r+d)^2$, require
$$
 2\operatorname{Im}(\overline Y X_*)>(r+d)^2-r^2.
$$
Then a square has one vertex per path, with $Q,T$ opposite and side at least $(\sqrt7-1)r/(2\sqrt2)$. Reflection allows the uniform reversed inequality with negative right side.

## Argument and limitation

Use L1 to complete the diagonal from $X$ on $Q$ to $Y$ on $T$. At middle radii $a,b$, the two scalar radius conditions are
$$
 L=|X|^2+|Y|^2-a^2-b^2=0,\qquad
 M=2\operatorname{Im}(\overline Y X)-a^2+b^2=0.
$$
On the initial face $M<0$ by radial ordering. On the final face it is positive wherever $L=0$. Add $C(2q-1)L^2$ to $M$, where $q$ runs from zero to one on $Q$. Compactness makes both signs strict everywhere for large $C$, preserving joint zeros. The radial signs on $T$ and the two angular signs now give the other three coordinates for Poincaré–Miranda.

Shortening the inner segment in the [control](../../experiments/square-peg/lab/examples/transverse.json) to end at $(0,1/20)$ defeats the sufficient test while the exact segment solver still finds squares.

[Full argument and scope, A2](../../experiments/square-peg/lab/notes/transverse.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
