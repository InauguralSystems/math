# L24 · Squares forced by winding in three annuli

Status: Proof draft

Depends on: L1

Two winding paths at different distances from a point can force a square with one corner on a prescribed outer crossing.

## Statement and proof sketch

Fix a common center and $0<d\le r/10$. Use continuous paths on compact intervals and measure angular range $H$ as maximum minus minimum of a continuous lift in turns. Suppose $P$ stays at radii in $[r,r+d]$, $Q$ in $[2d,r/2]$, and $T$ joins the two boundary circles of $[1.3r,1.6r]$ within that annulus. Require
$$
 H(P)\ge H(T)+7/6,\qquad H(Q)\ge H(T)+2/3.
$$
Then there is a square with one diagonal from $Q$ to $T$ and both remaining corners on $P$. Its side is at least $(\sqrt7-1)r/(2\sqrt2)$.

Take independent radii $a,b$ on $P$, $x$ on $Q$ and $y$ on $T$. The sum equation $x^2+y^2-a^2-b^2=0$ has opposite signs on the two end faces for $T$. Place the outer point on the positive real ray. Choose the inner direction with sine $(a^2-b^2)/(2xy)$, of absolute value less than $1/2$. Completing the diagonal by L1 gives the other radii $a,b$ when the sum equation holds. The three model angles vary by less than $1/6$ turn each on a given branch. Integer shifts and the two inner-direction branches give opposite face signs for the three angle differences. Poincaré–Miranda then gives a simultaneous match. The sum equation gives $y\ge\sqrt7r/2$, yielding the stated size.

## Scope and control

The paths may backtrack. Counting the choices as distinct geometric squares needs injectivity on each path, as explained in the full argument. A curve lacking the three paths need not pass this test. The [winding input](../../experiments/square-peg/lab/examples/winding.json) also admits an independent exact polygonal search.

[Full argument and scope, A1](../../experiments/square-peg/lab/notes/cross-scale.md) · [Lab guide and controls](../../experiments/square-peg/lab/README.md)
