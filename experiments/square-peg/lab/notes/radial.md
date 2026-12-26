# A10 · Growth of the angle on a square-free radial arm

Status: Proof draft

The claim concerns one arc that meets each centered circle exactly once. No turning bound, modulus of continuity, or monotonicity of the angular lift is assumed. The restriction on the **radius** is substantial.

## Claim

Use squared radius as the variable and turns for angle. Write
$$
 z(u)=\sqrt u\,e^{2\pi i f(u)},\qquad 0<u\le 1,\qquad z(0)=0,
$$
where $f$ is continuous on $(0,1]$. If the arc contains no nondegenerate square, then
$$
 |f(u)|=O(u^{-b})\qquad\text{for every } b>0. \tag{1}
$$
Translations and rescaling allow any center and terminal radius. In particular a radial arm which is not Liouville regular contains a square on every tail. A Jordan curve which is a finite cyclic concatenation of radial arms and Liouville regular arcs therefore contains a square.

The stronger estimate below is $|f(u)|\le C_f\exp(C\sqrt{\log(1/u)})$ for small $u$. The constants need not be small. The main ingredients are the [isolated burst test A9](recurrence.md), the completion calculation from [A1](cross-scale.md), and a repeated interval construction. For background see [Jandhyala, Theorem 1.13](https://hexagonmath.org/pdf/2612.02851v1) (version dated 16 December 2026). That statement assumes a power turning bound and treats arbitrary rectangle shapes. Here we only address squares. The argument below requires no classification of continuous angular profiles. No priority claim is intended.

## 1. Transport of oscillation

Use $\omega(I)=\max_I f-\min_I f$ on closed intervals. All the tests are unchanged if the argument of $f$ is multiplied by a fixed positive scale within the domain. If $I<J$ are separated intervals of positive squared radii, let
$$
 J^*=J+J-I=[2\min J-\max I,2\max J-\min I].
$$
Assume $J^*$ is in the domain and, throughout $x\in I$, $a,b\in J$, $y=a+b-x$, that $|a-b|<\sqrt{xy}$. Then absence of a square implies
$$
 \omega(J^*)\ge\min(\omega(I),\omega(J))-4. \tag{2}
$$

Indeed, put $Y=\sqrt y$ on the positive real axis and
$$
 X=\sqrt x\,\exp(i\arcsin((a-b)/(2\sqrt{xy}))),\qquad
 Z,W=(X+Y\pm i(Y-X))/2 .
$$
The squared radii of $Z,W$ are $a,b$, since $|Z|^2=(x+y)/2+\operatorname{Im}(\overline Y X)$, $|W|^2=(x+y)/2-\operatorname{Im}(\overline Y X)$ and $2\operatorname{Im}(\overline Y X)=a-b$. Since $x<y$, the factors $1\mp iX/Y$ have positive real parts. There are continuous arguments in turns $p_X,p_Z,p_W$ all in $(-1,1)$, using the inverse sine and the arguments of those factors. If (2) fails, each of the three variable intervals has lift range exceeding the range on $J^*$ by more than four. Restrict each to run from a minimum to a maximum. For $w=x,a,b$ with respective $p=p_X,p_Z,p_W$ choose an integer strictly between
$$
 \min f(w)-\min_{J^*} f+1 \quad\text{and}\quad
 \max f(w)-\max_{J^*} f-1 ,
$$
where the extrema in $w$ are over its own interval. The functions $f(w)-f(y)-p$ minus the corresponding integers have strict opposite signs on their own end faces. Poincaré–Miranda gives a common zero. Rotation through $f(y)$ turns puts all four model points on the arm. The diagonal $XY$ is nonzero. This proves (2).

## 2. The need for a second interval

Fix $D=1/100$, write $F(v)=f(uv)$ for $0<u<1/4$, and use $\omega$ for oscillation of $F$. Let
$$
 U=\omega([1,1+D/2]),\qquad V=\omega([1+D,3]).
$$
These intervals have a fixed positive gap. By [A9](recurrence.md) applied at scale $u$ with $d=D$,
$$
 U\le \omega([1,1+D])<4\omega([1+D,2+2D])+18\le 4V+18. \tag{3}
$$
The point of the isolated burst argument is that large $U$ forces large $V$ even when all the change in the first interval occurs in a tiny part of it.

## 3. Carrying two separated oscillations to a fixed outer scale

Keep $F(v)=f(uv)$ and set $R=1/u$. Suppose $R$ is large and put $n=\lceil\sqrt{\log_2 R}\rceil$. We show that
$$
 \min\{\omega([1,1+D/2]),\ \omega([1+D,3])\}
 \le C\,2^{16n}\left(1+n^2+\operatorname{osc}_{[1/4,1]} f\right). \tag{4}
$$
The last oscillation uses the **original** argument of $f$. The estimate is uniform in the small scale $u$.

Partition each of the two intervals on the left into pieces of width at most $2^{-16n}$. This needs at most $3\cdot 2^{16n}$ pieces per interval. In each choose a piece of maximum oscillation, obtaining $I<J$. Write $q=\min J-\max I$ and $\epsilon=(|I|+|J|)/q$, where bars denote interval length. Initially
$$
 D/2\le q\le 2,\qquad \min I\ge q/2,\qquad \epsilon\le 400\cdot2^{-16n}.
$$
Each chosen oscillation is at least the left side of (4) divided by $3\cdot2^{16n}$.

Use blocks of $n$ applications of (2), stopping early the first time the left endpoint of the output reaches $R/4$. Within a block hold $I$ fixed, put $J_0=J$ and $J_{j+1}=J_j+J_j-I$. The exact endpoints and a width bound are
$$
 \min J_j=\max I+2^j q,\qquad
 \max J_j=\min I+2^j q(1+\epsilon),\qquad
 |J_j|\le 2^j q\epsilon . \tag{5}
$$
At a block start assume $\min I\ge q/2$ and $\epsilon\le 2^{-n}$. For $0\le j<n$, $x\in I$ and $y\in J_{j+1}$ we have
$$
 \frac{|J_j|}{\sqrt{xy}}\le 2^{j/2}\epsilon<1.
$$
While $\min J_j<R/4$ the next minimum is below $R/2$, and the next maximum is at most $1+\epsilon$ times that minimum. Hence the construction stays in the domain, and all hypotheses of (2) hold.

If a block ends without stopping, start the next with $I'=J_{n-1}$ and $J'=J_n$. By (5),
$$
 2^{n-1}q(1-\epsilon)\le q'\le2^{n-1}q,\qquad
 \min I'\ge q',\qquad
 \epsilon'\le 3\epsilon/(1-\epsilon)\le 4\epsilon
$$
for $n\ge2$. In particular $q'\ge2^{n-2}q$. For the first $2n$ blocks the initial bound times $4^{2n}$ is below $2^{-n}$ for large $n$, justifying the assumptions inductively. Stopping occurs within these blocks. Otherwise the gap would be at least $(D/2)2^{2n(n-2)}>2^{n^2}\ge R$ for large $n$.

Every step reduces the guaranteed oscillation by at most four turns, by (2). This also holds when the last two intervals become the new pair, as both inherit the lower bound. There are at most $2n^2$ steps, and the final interval lies in $[R/4,R]$. Comparing the starting lower bound with the final oscillation plus $8n^2$ proves (4).

## 4. Growth estimate

By (4), at least one of $U,V$ is at most $C_f\exp(C'\sqrt{\log(1/u)})$. Inequality (3) gives the same form of estimate for $U$ in either case, after enlarging constants. Thus the oscillation of the original lift on $[u,(1+D/2)u]$ has this upper bound for every sufficiently small $u$.

Use successive factors of $1+D/2$ until a fixed compact outer interval is reached. There are $O(1+\log(1/u))$ steps, each with at most the same upper bound as the first. Adding the bounded outer values and absorbing the logarithmic factor by increasing the exponent constant proves the stated growth estimate, and hence (1).

## 5. Passage to the closed-curve statement

For ordinary radius $r$ put $\varphi(r)=f(r^2)$. With $b=1/2$, (1) gives $\varphi(r)=O(1/r)$. Thus $r^2\varphi(r)\to0$ and $\int_0^1 r|\varphi(r)|\,dr<\infty$. The sufficient direction of Jandhyala's Proposition 1.12 gives Liouville regularity. In detail, cut the angle off at its value at $\epsilon$ on $[0,\epsilon]$ and approximate this continuous angle uniformly by smooth functions to error $\epsilon$. The resulting radial arcs are smooth embeddings in the radius parameter, converging uniformly. Their signed primitives $\int y\,dx$ converge uniformly by integration by parts, since up to an additive constant each equals
$$
 xy/2-\pi\left(r^2\varphi(r)-\int_0^r 2s\varphi(s)\,ds\right)
$$
with the corresponding smooth angle. The error of the cutoff in the expression in parentheses is $O(\epsilon)$ by the growth bound, and that of the smoothing is at most $2\epsilon$. Apply the same argument if merely a tail is square-free, since the growth estimate concerns the origin alone.

Finally, if a Jordan curve of the stated class were square-free then all its radial pieces would be Liouville regular. Use [Asano–Ike on concatenation](https://arxiv.org/abs/2609.11598), Proposition 2.7, and [their rectangle theorem](https://arxiv.org/abs/2412.21057), Theorem 1.3 at angle $\pi/2$, to obtain a contradiction.

**Open step.** No reduction of arbitrary Jordan arcs to these pieces is known here. Section 1 uses the single-valued angle at $y=a+b-x$ and section 2 uses the continuous radius parametrization up from zero in A9. [A11](returns.md) permits returns with additional quantitative hypotheses.
