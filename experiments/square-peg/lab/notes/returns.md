# A11 · Allowing radial returns with controlled angular change

Status: Proof draft

This extends [A10](radial.md) beyond single-valued radial graphs. The two extra hypotheses below are a bound on the angle during returns and a variation bound on the distance. The first is used to control winding on a square-free arc. The second converts that control into Liouville regularity.

## 1. The claim and its scope

Let $z:[0,1]\to\mathbb C$ be a Jordan arc with $z(0)=0$. Normalize the maximum squared radius to one. Write
$$
 r(t)=|z(t)|^2,\quad \rho(t)=|z(t)|,\quad
 z(t)=\rho(t)e^{2\pi i\phi(t)}\quad(t>0)
$$
with a continuous lift in turns. Put
$$
 C(u)=\sup\{|\phi(s)-\phi(t)|:0<s\le t\le1,\ r(s)\ge u,\ r(t)\le r(s)\}.
$$
The cutoff uses the **earlier** radius. For $u>0$ this is finite by compactness away from zero. Constant-radius portions are included.

**Claim.** Suppose $C(u)=O(u^{-a})$ for some $0\le a<1/2$. If the arc has no square then
$$
 |\phi(t)|=O(r(t)^{-b})\quad\text{for every } b>2a. \tag{1}
$$
If in addition $r^{1-a}$ has bounded variation, a square-free arc of this class is Liouville regular. Consequently Jordan curves formed by finite cyclic concatenations of such arcs, with either orientation and separate centers, and Liouville regular arcs inscribe a square.

In particular a bounded return angle ($a=0$) requires only bounded variation of the **squared** radius for the last step. If $C(u)=O(u^{-a})$ for every $a>0$, then (1) holds for every $b>0$ and bounded variation of any one $r^\beta$ with $0<\beta<1$ suffices. Choose $a$ small enough that $1-a\ge\beta$.

For strictly increasing radius the return bound holds with zero cost, even if the angle grows faster than every power. It does not require a uniform bound on the number of times a level is revisited. For example, write $t$ for the outward parameter, take $s=1/t$ for $0<t\le1$, and set
$$
 \rho(t)=\frac{1+\tfrac14 s^{-1}\sin(2\pi s)}{s},\qquad
 \phi(t)=s/4 .
$$
Rescale the radius by a constant if needed. The derivative in $s$ changes sign infinitely often and is $O(s^{-2})$, so the radius has bounded variation. For $s_1>s_2\ge1$ with $\rho(1/s_1)\ge\rho(1/s_2)$ one has $s_1/s_2\le5/3$ by the relative bounds on $\rho$. Multiplying the radius comparison by $s_1s_2$ gives $s_1-s_2\le(s_2/s_1+s_1/s_2)/4<1$. Thus the return oscillation is bounded and equal radii cannot give equal points. This example illustrates the hypotheses only.

## 2. First hits and actual crossings

Let $T(a)$ be the first time of squared radius $a$ for $0<a\le1$. Define
$$
 \Omega([a,b])=\operatorname{osc}_{[T(a),T(b)]}\phi .
$$
This interval function is subadditive on consecutive partitions, even when the increasing first-hit function has jumps. The path in this time window can leave the squared-radius band on the lower side. If $l$ is the last hit of $a$ before $T(b)$, the restricted path $[l,T(b)]$ stays in $[a,b]$. Its angular oscillation is at least $\Omega([a,b])-4C(a)$. In fact at any earlier time in the window with squared radius at least $a$, apply the return bound to that time and $l$. At squared radius below $a$, compare with $T(a)$, and compare $T(a)$ with $l$. Thus all earlier values differ from $\phi(l)$ by at most $2C(a)$.

Hereafter rescale squared radii by dividing by a fixed $u<1/4$ and positions by $\sqrt u$. Write $r,T,\Omega$ in those units, put $R=1/u$, and fix $C=C_{\rm original}(u/2)$. All return comparisons with earlier rescaled squared radius at least $1/2$ cost at most $C$.

For separated $I<J$ in $[1,R]$, let $J^*=J+J-I\subset[1,R]$ and assume $|J|^2<\min I\min J^*$. Then on a square-free arc
$$
 \Omega(J^*)\ge \min(\Omega(I),\Omega(J))-4C-4. \tag{2}
$$
Take the actual crossings just described for $I,J,J^*$. Use independent time variables of squared radii $x\in I$, $a,b\in J$, $y\in J^*$, the middle crossing being used twice. Form the model angles $p_X,p_Z,p_W$ of [A10 §1](radial.md) with these four independent radii. The lifts are still in $(-1,1)$ since $x<y$ and $|a-b|<\sqrt{xy}$. If (2) fails, the first three variables each have lift range more than four turns larger than the fourth. The same three integer choices as in A10 give strict face signs for the angular equations. Add $x+y-a-b$, nonpositive and nonnegative on the two respective end faces of the last crossing. Poincaré–Miranda permits these weak signs by an arbitrarily small strict perturbation followed by compactness. At a common zero the model has the required radii, so a square results. This proves (2) without any continuous selection of a point by its radius.

## 3. The isolated burst comparison

For $0<d\le1/100$ put
$$
 H=\Omega([1,1+d]),\quad K=\Omega([1+d,2+2d]),
$$
with
$$
 \lambda=C+4,\quad L=\lceil C+2\rceil,\quad P=K+2\lambda,
 \quad N=\lceil 2(P+C+3)\rceil+2 .
$$
We prove the following explicit necessary condition on a square-free arc.
$$
 H\le 4C+P+2(C+1)+2(P+2NL+2). \tag{3}
$$
The right side is $O((1+C)(1+C+K))$ with an absolute constant.

Suppose (3) fails. Write $m,M$ for the extreme lifts on $[T(1+d),T(2+2d)]$. The actual crossing of $[1,1+d]$ has oscillation exceeding $P+2(C+1)+2(P+2NL+2)$. Moving back on it from $T(1+d)$, stop at the first time $s_0$ at level $m-\lambda$ or $M+\lambda$. Reflect the plane if necessary to have $\phi(s_0)=M+\lambda$. On the time interval $Y=[s_0,T(2+2d)]$ all lifts lie in $[m-\lambda,M+\lambda]$.

There is an interval $[A,B]$ on the actual middle crossing, strictly before $s_0$, with all lifts more than $C$ from the lift range on $Y$, and endpoint extrema $l,h$ with $h-l>P+2NL+2$. Indeed the interval $[m-\lambda-C-1,M+\lambda+C+1]$ has width $P+2(C+1)$. At least one extreme of the crossing lies farther than $P+2NL+2$ beyond it. Use the passage from that extreme to the first subsequent hit of this enlarged interval, trimming to the two extrema. In particular,
$$
 r_*:=\max_{[A,B]}r < \min_{Y} r ,
$$
by the return bound, since $r\ge1$ throughout $[A,B]$. Also $r_*\le1+d$.

### Ordered variables for both sets of points

Take $2N$ ordered times $A\le t_1\le\cdots\le t_{2N}\le B$ and an independent ordered list $0\le w_1\le\cdots\le w_N\le T(r_*)$. Take one common parameter $s\in Y$. Write
$$
 y=r(s),\qquad u_i=r(t_{2i-1}),\qquad v_i=r(t_{2i}),\qquad x_i=r(w_i).
$$
Give each pair the labels $(a_i,b_i)=(u_i,v_i)$ for odd $i$ and $(v_i,u_i)$ for even $i$. Use $X_i=z(w_i)$ and the common point $z(s)$ in the completion formulas of [A9 §2](recurrence.md). The arguments relative to $z(s)$ are continuous with absolute value less than $3/8$ of a turn since $x_i\le r_*<y$. Denote the appropriate phase for each label by $p_j$, interchanging its assignment in the even pairs as in A9.

With $\sigma=\operatorname{sign}(\phi(B)-\phi(A))$, choose integers $n_j$ of step $\sigma L$ in
$$
 [l-\min_Y\phi+3/8,\ h-\max_Y\phi-3/8].
$$
There is room because the length exceeds $2NL$. Set
$$
 G_j=\sigma(\phi(t_j)-\phi(s)-p_j-n_j),\qquad
 S_i=u_i+v_i-y .
$$
As in A9, $-G$ points strictly inward on the ordered simplex of the $t_j$. On a coincidence face the difference $G_{j+1}-G_j$ is at most $-L+3/4$. At a zero the successive lift differences have magnitude at least $L-3/4>C$, so the return bound forces
$$
 1\le u_1<v_1<u_2<v_2<\cdots<u_N<v_N\le r_* .
$$
Hence $S_i$ are strictly increasing and all below $r_*$.

On the $w$ simplex use the continuous map
$$
 w\longmapsto \Pi\big(w+(S_i-r(w_i))_{i=1}^N\big),
$$
where $\Pi$ is nearest-point projection onto that closed convex simplex. At a fixed point with $G=0$, the projection inequality gives
$$
 \sum_i (S_i-r(w_i))(w_i'-w_i)\le0
$$
for every ordered $w'$ in the simplex. In a block of equal interior coordinates one can decrease the first or increase the last slightly. Thus the first residual is nonnegative and the last nonpositive. Strict increase of $S_i$ rules out a nonsingleton block. At an interior singleton the residual vanishes. A block at the upper endpoint is impossible since decreasing its first coordinate would require $S_i\ge r_*$. In a block at zero the last residual is nonpositive, hence all its targets are nonpositive. Consequently
$$
 x_i=\max(0,S_i)
$$
at every joint solution. This establishes the needed ordered **times** even though a prescribed radius may occur repeatedly.

There is a compact connected set of these solutions spanning $Y$. Indeed use $t\mapsto t-\epsilon G$ on the first simplex, with $\epsilon>0$ sufficiently small by the uniform inward condition, and the projected map above on the second. If the compact joint fixed set did not have a spanning component, use the separation and scalar function from A9 §2 on the joint product, appending its small inward step on $Y$. Brouwer would give a fixed point where the scalar function vanishes on the joint fixed set, a contradiction.

### Angular indices and the step comparison

On the spanning set the quantities
$$
 D_i=2\operatorname{Im}(\overline{z(s)}X_i)-a_i+b_i
$$
cannot vanish. For $x_i=0$ this follows from the strict order of the radii. For $x_i>0$ vanishing would complete a square by the two angular equations and $x_i+y=u_i+v_i$. At $s=T(2+2d)$ all $x_i=0$, so the signs are positive for odd $i$ and negative for even $i$.

Restrict to a compact connected subset $E$ spanning $[s_0,T(1.5)]$ within this time interval by the connected-set restriction in A9 §2. Here $1\le y\le1.5$, $x_i\ge1/2$ and the $w_i$ are strictly increasing. As in A9 §3 set $e_i=v_i-u_i$. For constants $m_i$ that are integers for odd $i$ and strict half-integers for even $i$, the same sine bounds give
$$
 m_i-e_i\le F_i:=\phi(w_i)-\phi(s)\le m_i+1/2+e_i .
$$
Indeed $e_i\le d$, so the disjoint allowed angular intervals fix the index on $E$. At every state and for $i<j$ we have
$$
 x_j-x_i=e_i+2(u_j-v_i)+e_j>e_i+e_j. \tag{4}
$$

Fix $i<j$. Start at a state $p_0$ with $s=s_0$ and take a terminal reference state $p_*$ with $s=T(1.5)$. From $p$ step to any $p'$ with $w_j(p')=w_i(p)$ while $w_i(p)\ge w_j(p_*)$. Such a step exists by connectedness of the projection $w_j(E)$, since $w_i(p)<w_j(p)\le w_j(p_0)$ along the chosen iteration. At every step $x_j$ decreases by $x_j(p)-x_i(p)$, bounded below by a positive constant on $E$. There is a last state $p_k$ with $w_i(p_k)<w_j(p_*)$.

Suppose $m_i\ge m_j+1/2$. Each step loses at most $e_i(p)+e_j(p')$ in $\phi(s)$ since the inner times match. As in A9 §4 their sum is bounded by
$$
 x_j(p_0)-x_j(p_k)+d\le 1/2+3d<1 ,
$$
using (4) and telescoping the shift in the $e_j$ terms. If $x_i(p_k)\le x_j(p_*)$, then $x_i(p_k)\le 1/2+2d$ and $y(p_k)\ge1.5-2d>1+d$. This puts $s(p_k)$ after $T(1+d)$, where $\phi\le M$, contradicting the initial value $M+\lambda$. Otherwise the earlier time $w_i(p_k)$ has larger radius than $w_j(p_*)$. Their angles differ by at most $C$. Comparing these two states costs at most $C+2d$ more, since
$$
 \phi(s(p_*))-\phi(s(p_k))
 = F_i(p_k)-F_j(p_*)+\phi(w_j(p_*))-\phi(w_i(p_k)).
$$
The total loss is still below $\lambda$ and $\phi(s(p_*))\le M$, again impossible.

It follows by alternation of parity that $m_N-m_1\ge(N-1)/2$. Compare just the first and last indices starting at $p_0$. If $w_1(p_0)\ge w_N(p_*)$, match $w_1(p_0)$ to $w_N$ at some state as above. Otherwise $x_1(p_0)\ge 1-d>1/2+2d\ge x_N(p_*)$, so comparison with $p_*$ costs at most $C$ in the inner angles. In either case the common outer lift drops by at least
$$
 (N-1)/2-1/2-2d-C>P .
$$
But it stays within a range of length $P$ on $Y$. This proves (3).

## 4. Growth and the primitive

Apply the block construction of A10 §3 to $\Omega$ using (2). The interval arithmetic is unchanged, and the loss per step is now $4C+4$. Subadditivity supplies both initial thin intervals. Thus for $n=\lceil\sqrt{\log_2 R}\rceil$, $D=1/100$ and large $R$,
$$
 \min\{\Omega([1,1+D/2]),\Omega([1+D,3])\}
 \le 3\cdot2^{16n}\big(\Omega([R/4,R])+8n^2(C+1)\big).
$$
In those rescaled units the outer oscillation is that of a fixed compact time interval of the original arc. Suppose $C_{\rm original}(u)=O(u^{-a})$ for some $0\le a<1/2$. Since $2^{16n}(1+n^2)=O(u^{-\eta})$ for every $\eta>0$, the smaller oscillation is $O(u^{-a-\eta})$. If the second is smaller, use (3) with $d=D$ and $K\le\Omega([1+D,3])$. In both cases $\Omega([1,1+D/2])=O(u^{-2a-\eta})$ for every $\eta>0$.

In the original units, sum over consecutive first-hit intervals of ratio $1+D/2$ starting at $r(t)$. There are $O(1+|\log r(t)|)$ intervals until a fixed outer band is reached. For any desired exponent $b>2a$ use $\eta=(b-2a)/2$ above and absorb the logarithmic factor. The lift at $t$ differs from that at the first hit of $r(t)$ by at most $C_{\rm original}(r(t))$. This proves (1).

Suppose now that $r^{1-a}$ has bounded variation. Then $r$ does too since the inverse power is Lipschitz on $[0,1]$. On each compact time interval away from zero the arc has a Liouville primitive given, up to a constant, by
$$
 \frac{xy}{2}-\pi\left(r\phi-\int\phi\,dr\right),\qquad z=x+iy. \tag{5}
$$
To see this, cut the interval into finitely many polar charts of lift width less than one. In each chart the embedded curve $(r,\phi)$ has its first coordinate of bounded variation. Use [Asano–Ike, Proposition 3.7](https://arxiv.org/abs/2609.11598v3) to approximate it by $C^1$ embeddings with uniformly convergent primitives $\int\phi\,dr$. Their polar images remain embeddings for all sufficiently close approximations because the chart is open and the original image compactly contained in it. On $C^1$ images the ordinary integration-by-parts identity gives (5). Uniform convergence and Proposition 2.6 of the same paper give the asserted primitive on the whole compact interval.

### Cancellation on complete returns

Choose $2a<b<1$ in (1), so $r\phi\to0$. The integral in (5) needs care because $r$ can go backwards. In original units let
$$
 m(t)=\max_{s\le t}r(s),\qquad A(q)=\phi(T(q)).
$$
At every positive time,
$$
 |\phi(t)-A(m(t))|\le C_{\rm original}(m(t))\le C_0 m(t)^{-a}\le C_0 r(t)^{-a}.
$$
The first comparison uses the earlier time $T(m(t))$. The integral of this difference against $dr$ converges absolutely at zero, since
$$
 |dr|=\frac{r^a}{1-a}\,|d(r^{1-a})|
$$
by the chain rule for continuous functions of bounded variation on positive times.

The other part has a simple identity for $0<q<m(t)$,
$$
 \int_{T(q)}^t A(m(s))\,dr(s)=\int_q^{m(t)} A(v)\,dv+A(m(t))(r(t)-m(t)).
$$
Indeed between the first hits of $q$ and $m(t)$ the signed measure $dr$ pushed forward by $m$ is Lebesgue measure. Each half-open subinterval $[c,d)$ of the range above $q$ and up to $m(t)$ has preimage $[T(c),T(d))$ in that time interval, of signed mass $d-c$. The terminal singleton contributes zero. The first-hit map is increasing, hence $A$ is measurable and bounded on each compact positive band. After the first hit of $m(t)$ the running maximum stays constant until $t$. This proves the identity.

By (1) we have $|A(v)|=O(v^{-b})$. The integral on the right converges at zero and the endpoint term is $O(m(t)^{1-b})$. Applying the identity also at an arbitrary lower endpoint by subtracting two such formulas shows convergence for every way of approaching zero. Thus (5), normalized using the improper integral from zero, extends continuously with value zero.

For $0<\epsilon<\rho(1)$ truncate at the **last** time $t_\epsilon$ of ordinary radius $\epsilon$ and replace the initial arc by the straight segment from zero to $z(t_\epsilon)$. The remaining arc lies strictly outside that disk except at the join, and $t_\epsilon\to0$ by compactness and injectivity. Each truncated arc is Liouville regular by concatenation, and its primitive tends uniformly to (5) since the initial segment contributes at most $\epsilon^2$ and (5) is continuous at zero. The arcs converge uniformly. Asano–Ike Lemma 2.1 now gives Liouville regularity. The closed-curve conclusion follows as in A10 §5.

**Finite checks.** [The return tool](../RADIAL.md#allowing-the-radius-to-reverse) tests (3) on a piecewise affine pair of squared radius and angle. Sections 2 and 3 only need a continuous path with positive radius after leaving zero. The occurrence of a nondegenerate square follows from unequal diagonal endpoint radii regardless of any other self-intersections.

**Remaining gap.** Without control of returns, the ordered times solving the angular equations need not have their squared radii in the same order. Without control of radial variation the final Stieltjes integral needs a separate justification. Neither hypothesis is automatic for a general Jordan curve.
