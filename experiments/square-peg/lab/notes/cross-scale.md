# A1 · Forcing squares from winding in three annuli

Status: Proof draft

Two parts of a plane curve can wind enough to force a square whose fourth vertex lies on a prescribed crossing farther out. The paths may reverse direction, return to a radius many times and have infinite length. The test gives a size bound and, for injective paths, a count. It does not show that all Jordan curves pass the test.

## The test

Choose an origin $O$, a scale $r>0$ and $0<d\le r/10$. For a path avoiding $O$ on a compact interval, choose a continuous real argument in **turns**, so that

$$
U(t)-O=|U(t)-O|\exp(2\pi i f_U(t)),\qquad
H_U=\max f_U-\min f_U.
$$

The number $H_U$ is independent of the lift. It measures the range of angles visited, even if the net change is zero.

Use three continuous paths, possibly subarcs of the same curve.

| Path | Allowed distance from $O$ | Additional requirement |
|---|---|---|
| $P$ | $[r,r+d]$ | None |
| $Q$ | $[2d,r/2]$ | None |
| $T$ | $[1.3r,1.6r]$ | Its endpoints lie on the two different boundary circles |

**Proposition.** If
$$
H_P\ge H_T+\tfrac76,\qquad H_Q\ge H_T+\tfrac23,
$$
there is a square with two opposite vertices on $P$, one vertex on $Q$ and one on $T$. Its side is at least
$$
\frac{\sqrt7-1}{2\sqrt2}\,r>0.58r.
$$
If each path is injective, there are at least
$$
\left\lfloor H_P-H_T-\tfrac16\right\rfloor^2
\left\lfloor 2(H_Q-H_T-\tfrac16)\right\rfloor
$$
geometrically distinct such squares.

For example, if $T$ is a radial segment, two turns on $P$ and one on $Q$ suffice. Five turns on each of $P,Q$ and one on $T$ give at least $3^2\cdot7=63$ squares for injective paths.

## Completion with prescribed radii

Translate $O$ to zero. Vary a point on $P$ twice independently, a point on $Q$ and a point on $T$. Write their radii as $a,b,x,y$, respectively. The scalar equation for opposite squared radii is
$$
L=y^2+x^2-a^2-b^2=0.
$$
On the face where $y=1.3r$ the expression is at most $(1.3^2+0.5^2-2)r^2<0$. Where $y=1.6r$ it is at least $(1.6^2-2\cdot1.1^2)r^2>0$.

Independently of $L$, define
$$
s=\frac{a^2-b^2}{2xy},\qquad \alpha=\arcsin(s).
$$
Indeed $|s|\le 2.1rd/(5.2rd)<1/2$, hence $|\alpha|<\pi/6$. For either $j=0$ or $1$ put
$$
Y=y,\quad X=x\exp\big(i(j\pi+(-1)^j\alpha)\big),\quad
Z=\frac{X+Y+i(Y-X)}2,\quad W=\frac{X+Y-i(Y-X)}2.
$$
The vectors $Z-W$ and $Y-X$ are perpendicular and equally long, and the two segments have the same midpoint. Thus these four points form a square. As $\operatorname{Im}X=x s$,
$$
|Z|^2=\tfrac12(x^2+y^2)+xys,\qquad
|W|^2=\tfrac12(x^2+y^2)-xys .
$$
When $L=0$, these radii are $a,b$, respectively. At such a zero $y^2\ge 2r^2-r^2/4$, so the side $|Y-X|/\sqrt2\ge(y-x)/\sqrt2$ satisfies the claimed bound.

Choose continuous argument lifts $p_X,p_Z,p_W$ in turns with
$$
|p_X-j/2|<1/12,\qquad |p_Z-1/8|<1/12,\qquad |p_W+1/8|<1/12 .
$$
The first follows from the formula for $X$. For the others use
$$
Z=\tfrac{1+i}2 y(1-iX/y),\qquad W=\tfrac{1-i}2 y(1+iX/y).
$$
The parenthesized factors lie in the disk centered at $1$ of radius $5/13<1/2$. A tangent from zero to that disk makes angle $\arcsin(5/13)<\pi/6$ with the real axis. Principal arguments of the factors are therefore continuous and give the asserted bounds.

## Matching the actual points

For $U=P,Q,T$ write $l_U=\min f_U$ and $h_U=\max f_U$. For each of $P,Q$ restrict the parameter to the interval between a minimum and a maximum, reversing it if necessary. Traverse $T$ from the inner boundary to the outer. On the resulting product of four intervals use parameters $t_a,t_b,t_x,t_y$ in that order.

Define
$$
B_U=[l_U-l_T+1/12,\ h_U-h_T-1/12],\qquad U=P,Q.
$$
Choose integers $m_a,m_b,m_x$ and $j\in\{0,1\}$ with
$$
m_a+1/8\in B_P,\qquad m_b-1/8\in B_P,\qquad m_x+j/2\in B_Q .
$$
Any closed interval of length $D\ge 0$ contains at least $\lfloor D\rfloor$ points of each unit-spaced translated lattice, and at least $\lfloor2D\rfloor$ half-integers including the integers. Thus there are at least the claimed number of choices, counting both branches for $X$.

Use the four continuous functions
$$
\begin{aligned}
F_a&=f_P(t_a)-f_T(t_y)-p_Z-m_a,\\
F_b&=f_P(t_b)-f_T(t_y)-p_W-m_b,\\
F_x&=f_Q(t_x)-f_T(t_y)-p_X-m_x,\\
F_y&=L.
\end{aligned}
$$
Each is strictly negative on its own initial face and strictly positive on its opposite face. For instance on $t_a$'s initial face,
$$
F_a<l_P-l_T-(m_a+1/8)+1/12\le0.
$$
On the final face $F_a>h_P-h_T-(m_a+1/8)-1/12\ge0$. The other two angular inequalities follow by using the corresponding lattice shifts. The radial signs were checked above.

The Poincaré–Miranda theorem gives a common zero. Equivalently, rescale the box to a unit cube, subtract the vector of functions from the current point and clip each coordinate into $[0,1]$. Brouwer's fixed point theorem gives a fixed point. The strict signs prevent any fixed coordinate from being on a boundary face, so clipping is inactive there and all four functions vanish. Rotating the model square through $f_T(t_y)$ turns now puts all four corners at the chosen points of the paths.

For injective paths a geometric square determines its unique vertices on $Q,T$ by their radii. They determine the remaining labels by $Z-W=i(Y-X)$. Thus all four parameters are determined. The sign of $\operatorname{Re}(X/Y)$ fixes $j$, and the angular equations then recover the three integers. Different choices counted above cannot duplicate a square.

The same conclusion of existence persists under sufficiently small uniform perturbations on the chosen parameter intervals. Each branch uses strict signs on compact faces, the inverse sine stays in its domain with room to spare, and the lifted angles can be changed by a uniformly small amount using the principal argument of the ratio of new to old vectors. Exact preservation of the three annular bounds is unnecessary for this consequence. The size bound then holds with an arbitrarily small loss.

## What a square-free curve would require

For a square-free curve and **every** triple of subarcs in these annuli,
$$
H_T>\min\{H_P-7/6,\ H_Q-2/3\}.
$$
In particular, if the two inner arcs wind many times, every outer crossing must wind almost as many times. This supplies a local obstruction even when there is no global polar parametrization. It leaves open how to obtain the three subarcs with the required inequalities on an arbitrary candidate counterexample.

## A necessary loss of winding on inward scales

For a continuous radial arm
$$
z(\rho)=\rho\exp(2\pi i f(\rho)),\qquad 0<\rho\le1,
$$
set $g(t)=f(e^{-t})$ and $H(t)=\operatorname{osc}_{[t,t+1]}g$. Assume that some tail has no square and that $g(t)$ is not $O(e^{bt})$ for any $0<b<2$.

**Corollary.** For every $\eta>0$ there is a constant $C>0$ such that for every sufficiently large $L$, there are arbitrarily large $t$ for which
$$
\operatorname{osc}_{[t+L,t+2L-C]}g
\le (\tfrac12+\eta)H(t).
$$
For each prescribed $0<a<2$, such $t$ can be chosen with $e^{-at}H(t)$ arbitrarily large. Thus a square-free arm with this growth must have arbitrarily long intervals on which its angular range drops substantially compared with an earlier unit interval.

**Proof.** Write $\beta=\log\sqrt2$. Choose $a<b<2$ and a positive integer $N$ so that
$$
c=3^{1/N}e^{-b\beta}<\min(1,\tfrac12+\eta).
$$
Take $C=\log(20N)$. Fix a sufficiently large $L>C$, put $\delta=4Ne^{-2L}$ and $w_k=(1+k/N)\delta$ for $0\le k\le N$. For $S>0$ set
$$
M_k(S)=\max_{0\le u\le v\le S,\ v-u\le w_k}
e^{-bu}\operatorname{osc}_{[u,v]}g .
$$
Continuity gives these maxima. If $M_0(S)$ stayed bounded as $S\to\infty$, summing the bounds on intervals of length $\delta$ would give $g(t)=O(e^{bt})$. Thus $M_0(S)\to\infty$. Splitting any interval of length at most $2\delta$ into two parts of length at most $\delta$ gives $M_N(S)\le(1+e^{b\delta})M_0(S)\le3M_0(S)$. For each sufficiently large $S$ there is a $k<N$ with $M_{k+1}(S)\le3^{1/N} M_k(S)$.

Let $[t,t+\ell]$ attain $M_k(S)$ and let $P$ be the corresponding subarc. Then $e^{-bt}H_P=M_k(S)\to\infty$ as $S\to\infty$, which also forces $t\to\infty$. Write $R=e^{-t}$, $r=Re^{-\ell}$ and $d=R-r$. Choose $Q$ to be the subarc with log parameter in $[t+L,t+2L-C]$. Its radii lie in $[20Ne^{-2L}R,e^{-L}R]$, contained in $[2d,r/2]$ for large $L$, since $d\le 2\delta R$. Use as $T$ the subarc crossing the radii
$$
y_-=\sqrt2r(1-e^{-2L}),\qquad y_+=\sqrt2R .
$$
These radii are within $[1.3r,1.6r]$ for large $L$. The crossing still gives the required radial signs. At $y_+$ the radial expression is at least $x^2>0$. At $y_-$ it is at most
$$
e^{-2L}\big(R^2-(4-2e^{-2L})r^2\big)<0.
$$
The proof of the proposition applies unchanged with these endpoint signs.

In log coordinates the interval of $T$ starts at $t-\beta$ and has length
$$
\ell-\log(1-e^{-2L})\le w_k+2e^{-2L}\le w_{k+1}.
$$
For large $S$ it lies in $[0,S]$, so
$$
H_T\le e^{b(t-\beta)}M_{k+1}(S)\le cH_P.
$$
Since $H_P\to\infty$, eventually $H_P\ge H_T+7/6$. All three subarcs are then on the square-free tail, forcing $H_Q<H_T+2/3\le cH_P+2/3$. As $H_P\le H(t)$, this proves both claims.

The growth assumption is necessary for a radial arm to fail Liouville regularity. In fact, if $|f(\rho)|=O(\rho^{-b})$ for some $0<b<2$, then $\rho^2 f(\rho)\to0$ and $\int_0^1 \rho |f(\rho)|\,d\rho<\infty$. The radial primitive criterion in [Jandhyala, Proposition 1.12](https://hexagonmath.org/pdf/2612.02851v1) applies. This observation is separate from the proof of the corollary.

## Example with winding reversals

Let $f(\rho)=\rho^{-2}\sin(\exp(1/\rho))$. On each of $[r,1.1r]$ and $[0.2r,0.5r]$ the sine visits both extrema for all sufficiently small $r$, because its argument sweeps an interval of length tending to infinity. With $d=r/10$ and the original three annuli,
$$
H_P\ge\frac{2}{(1.1r)^2},\qquad
H_Q\ge\frac{8}{r^2},\qquad
H_T\le\frac{2}{(1.3r)^2}.
$$
Both inequalities in the proposition hold for all sufficiently small $r$. The count grows at least as a positive constant times $r^{-6}$.

The arm has no power turning bound. Take successive radii given by $\exp(1/\rho)=2\pi n$ and $2\pi(n+1)$. Their points lie on the same ray at distance $O(1/(n\log^2 n))$. Between them the lift reaches half a turn, so the diameter of the subarc is at least a positive constant times $1/\log n$. No fixed positive power of that endpoint distance can bound the diameter up to a constant.

It also fails the radial primitive criterion. The integral $\int_0^1\rho f(\rho)\,d\rho$ converges by the substitution $v=\exp(1/\rho)$ and Dirichlet's test for $\int_e^\infty \sin v/(v\log v)\,dv$, whereas $\rho^2 f(\rho)$ has no limit. Hence the integration-by-parts expression $\rho^2 f(\rho)-\int_1^\rho 2u f(u)\,du$ has no limit. The square conclusion for this example uses only the three annuli.

## Background

The opposite-radius identity and the use of angular lifts with a face-sign argument are related to the [repository's spiral experiment](https://github.com/InauguralSystems/math/blob/main/experiments/square-peg/spiral/spiral.md) and [Vamshi Jandhyala's preprint](https://hexagonmath.org/2612.02851v1), especially the near-equal-radii construction in Lemma 2.3. The completion here uses three separated annuli, two possible diagonal directions and an independent crossing parameter. All steps needed for this version are given above apart from the classical fixed point theorem. No claim of priority or independent verification is made.
