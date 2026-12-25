# Square exclusion and signed area of lacunary spirals

Status: Proof draft

[A46](notes/lacunary.md) · [L69](../../../lemmas/geometry/L69-lacunary.md)

[The checker](lacunary.py) gives a rational certificate that each spiral together with its exterior radial ray contains no nondegenerate square. It also bounds the signed area of the spiral closed by its chord. The two tests are separate. The chord is used only to measure area.

~~~sh
python3 -B lacunary.py examples/lacunary.json
python3 -B lacunary.py - < examples/lacunary.json
python3 -B -m unittest -v test_lacunary
~~~

## Input and example

Use positive integers, decimals or quoted fractions for the parameters `M` and `k`, which default to 10 and 1. The optional `status` must be `Proof draft`. Supply a nonempty list `blocks`. Each entry has a positive `scale` $\rho$ (default 1) and at least one of the following fields.

* `turns` gives a positive JSON integer $N$.
* `target_over_pi` gives a positive rational $T$. The requested signed area is at least $\pi T$. When the turn count is omitted the checker chooses $\lceil T/\rho^2\rceil$. When both fields are given it keeps the supplied count and checks the lower bound.

The [example](examples/lacunary.json) starts with 12 turns at scale 1. For the next block, 8,192 turns at scale $1/64$ guarantee area at least $2\pi$. The last uses $3\cdot 10^{60}$ turns at scale $10^{-30}$ to guarantee area at least $3\pi$. The implementation does no sampling and never evaluates an exponential, even at the first turn.

## Side comparison

Use radians. Before scaling, the path and the attached ray are

$$
 \gamma(t)=(1+d(t))e^{it},\qquad d(t)=\exp(-M\exp(kt)),
 \qquad 0\le t\le 2\pi N,\qquad [1+d(0),\infty).
$$

The comparison works for any positive differentiable $d$ satisfying the following bounds with positive constants. The third bound is required whenever both times are in the interval.

$$
 d(0)\le\varepsilon,\qquad -d'(t)/d(t)\ge L,\qquad
 d(t+\pi)\le Dd(t)^2 .
$$

Suppose a square exists. Label vertices $P,Q,R,S$ by strictly decreasing distance $r$ from the origin. Distinct points of this union have distinct radii. The sums of squared radii of opposite pairs agree, so $P$ is opposite $S$. At most one point can be on the ray. Otherwise $P$ and $Q$ are on it and the perpendicular side from $P$ would end at a larger radius. Assign time zero to $P$ on the ray and write $d_X=r_X-1$. Then $d(t_P)\le d_P$ and the other three vertices are spiral points in increasing time order.

Rotate $P$ to the positive real axis. The vectors from $P$ to $Q$ and $R$ have strictly negative horizontal components. If $t_R\le t_P+\pi$, both vertical components are nonnegative, contradicting perpendicularity. Hence

$$
 d_R\le Dd_P^2,\qquad
 d_P-d_Q=\frac{(r_R-r_S)(r_R+r_S)}{r_P+r_Q}\le d_R.
$$

This gives $d_P\le 2\varepsilon$ and $d_R/d_P\le z=2\varepsilon D$. When $z<1$ we have $d_Q\ge (1-z)d_P$. Integration of $-d'\ge Ld$ between $t_P$ and $t_Q$ gives

$$
 Ld_Q(t_Q-t_P)\le d(t_P)-d_Q\le d_R .
$$

Moving radially from $P$ to radius $r_Q$ and then along the circle to $Q$ bounds one side from above. The other side is at least the radial difference. Thus

$$
 \frac{|PQ|}{d_P}\le z+\frac{(1+\varepsilon)D}{L(1-z)},\qquad
 \frac{|PR|}{d_P}\ge 1-z.
$$

The `margin` is the second constant minus the first. A strictly positive margin contradicts equal sides. The Python function `compare(epsilon, rate, drop)` implements this conditional test with arguments $\varepsilon,L,D$ in that order.

## Rational bounds for the given family

For $x\ge0$, set $E(x)=1+x+x^2/2\le e^x$. The checker uses

$$
 \varepsilon=1/E(M),\qquad L=Mk,\qquad J=E(3k)\le e^{k\pi}.
$$

When $J\ge2$ the identity

$$
 \frac{d(t+\pi)}{d(t)^2}
 = \exp\!\big(-M e^{kt}(e^{k\pi}-2)\big)
 \le \frac{1}{E(M(J-2))}=:D
$$

gives `half_turn_ratio_upper`. At $M=10$, $k=1$ the bounds are $\varepsilon=1/61$, $L=10$, $J=17/2$, $D=2/4357$. The side constants are respectively below $1/10000$ and above $9999/10000$. Increasing $M$ or $k$ preserves these inequalities. The general calculation may also succeed outside that range.

## Size and signed area

The diameter bound $2\rho(1+\varepsilon)$ refers only to the finite spiral. The endpoints lie on the same radial line, so the closing segment contributes zero to the signed area integral in coordinates centered at the origin. With the displayed traversal direction,

$$
 \frac{A}{\pi}=\rho^2 N+
 \frac{\rho^2}{2\pi}\int_0^{2\pi N}(2d(t)+d(t)^2)\,dt.
$$

Using both $d(t)\le\varepsilon$ and $d(t)\le\varepsilon e^{-Lt}$ gives `area_over_pi_bounds`

$$
 \rho^2N \le \frac{A}{\pi} \le
 \rho^2\min\left\{N(1+\varepsilon)^2,\quad
 N+\frac{2\varepsilon+\varepsilon^2/2}{6L}\right\}.
$$

The second upper bound uses the integral to infinity and $2\pi>6$. Its additive error is independent of the number of turns.

## Output and limits

Rational bounds are strings. Exit 0 means `certified` for the side comparison and every requested area target. Exit 1 means `inconclusive`. The field `failed` identifies insufficient half-turn growth, a failed side comparison or a missed area target. The field `square_free_with_exterior_ray` records the side test independently. A failed sufficient test leaves the corresponding claim open. Exit 2 indicates invalid input or a file error.

The blocks are checked individually. The certificate covers neither squares using vertices from different blocks nor any limiting curve. The [tests](test_lacunary.py) include equality in the side comparison, insufficient decay, scale changes, extra turns, a missed target, and a successful calculation with $10^{600}$ turns.
