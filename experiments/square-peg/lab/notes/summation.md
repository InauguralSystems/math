# A13 · Summing the costs of radial passages

Status: Proof draft

[A11](returns.md) uses the return bound twice. [A12](crossings.md) replaces one factor by a count of passages. Here we sum those counts against radial variation. This gives an integral estimate even when the pointwise bound from A11 would have a nonintegrable exponent.

## 1. Statement

Let $z:[0,1]\to\mathbb C$ be a Jordan arc starting at zero. Normalize $r=|z|^2$ to have maximum one. Let $\phi$ be a continuous lift of the angle in turns off the initial point. Write
$$
 C(q)=\sup\{|\phi(t)-\phi(s)|:0<s\le t\le1,\ r(s)\ge q,\ r(t)\le r(s)\}.
$$
Let $T(q)$ be the first hit of $q$ and $A(q)=\phi(T(q))$. Suppose for some $0\le a<1$ that
$$
 C(q)=O(q^{-a}),\qquad r^{1-a}\text{ has bounded variation}. \tag{1}
$$

**Claim.** If the arc contains no square, then $A$ is absolutely integrable on $(0,1]$, $r(t)\phi(t)\to0$ at zero and the arc is Liouville regular. A Jordan curve which is a finite cyclic concatenation of such arcs and Liouville regular arcs inscribes a square. The pieces may have separate centers, orientations and exponents.

The new range in (1) is $1/2\le a<1$. As $a$ increases, the return bound weakens and the variation hypothesis strengthens. Section 5 gives a criterion without choosing a power.

## 2. Finding a narrow interval

Fix small $u>0$, divide squared radii by $u$ and put $C=C(u/2)$ for the local argument. Write
$$
 \Omega([a,b])=\operatorname{osc}_{[T(ua),T(ub)]}\phi,
 \qquad D=1/100,\quad U=\Omega([1,1+D/2]),\quad V=\Omega([1+D,3]).
$$
Here $T$ uses the original units. Let $Q(u)$ count passages with disjoint time interiors across the original squared-radius band $[0.65u,0.85u]$ as in A12. We will prove the following bound on a square-free arc, with an absolute implicit constant and $B=V+C+10$.
$$
 U=O\big(B(1+\log B)^2+(C+1)(Q(u)+1)\big). \tag{2}
$$
The second term has **no logarithmic factor**.

Set
$$
 m=40+3\lceil\log_2 B\rceil,\quad \delta=2^{-m},\quad
 L_0=V+(m+4)(4C+4)+1,\quad E=8(m+4)L_0.
$$
Starting with $[1,1+D]$, cut the retained interval into eight equal closed children while its length exceeds $\delta$. Each child has width $w>\delta/8$. Call a child high if its oscillation exceeds $L_0$.

Two nonadjacent children $I<J$ cannot both be high. Fix $I$, let $q=\min J-\max I\ge w$ and iterate $J\mapsto J+J-I$. The interval after $k$ steps has endpoints
$$
 \max I+2^k q,\qquad \min I+2^k(q+2w).
$$
Stop when the left endpoint reaches or exceeds $1+D$. This takes at most $m+4$ steps since $q>2^{-m}/8$. At the stopping step $2^k q\le2D$, so throughout the iteration all intervals lie in $[1,1+7D]$. Each input width is less than one and both squared-radius minima are at least one. Thus [A11 §2, inequality (2)](returns.md) applies at each step. The guaranteed oscillation decreases by at most $4C+4$ per step. The last interval is inside $[1+D,3]$ with oscillation greater than $V$, a contradiction.

Retain the union of the high children, or a single child if there are none. Length decreases by at least a factor of four each time. After at most $m+4$ subdivisions the resulting interval $J=[p,p(1+d)]$ has positive length at most $\delta$. The sum of oscillations on all discarded children is at most $E$. By subadditivity on consecutive intervals,
$$
 U\le\Omega(J)+E,\qquad K'=\Omega([p(1+d),2p(1+d)])\le E+V .
$$
The second inequality uses only discarded pieces to the right of $J$ and the outer band.

The shifted scale $pu$ still admits the same return bound $C$, and the same passage count by taking $[0.65/p,0.85/p]$ in A12. Take $u$ small enough that $4pu<1$. For $P'=K'+2(C+4)$ we have
$$
 d(P'+1)\le 2^{-m}(E+V+2C+9)<1/1000 .
$$
Indeed $m+4\le10B$ for $B\ge10$, $E\le40(m+4)^2 B$, and $2^{-m}\le 2^{-40}B^{-3}$. Apply [A12, inequality (1)](crossings.md) to $J$. Since $E=O(B(1+\log B)^2)$, the result is (2).

## 3. A weighted sum of first-hit oscillations

Put $n=\lceil\sqrt{\log_2(1/u)}\rceil$. By the outward iteration of [A11 §4](returns.md), for all sufficiently small $u$,
$$
 \min(U,V)\le 3\cdot 2^{16n}(M+8n^2(C+1)),\qquad
 M=\operatorname{osc}_{[T(1/4),T(1)]}\phi .
$$
Here $M$ is fixed and finite. If the minimum is $U$, use this bound directly. If it is $V$, substitute in (2). Under (1), for every $\eta>0$ this yields
$$
 U(u)\le c_\eta u^{-a-\eta}+c\,u^{-a}Q(u), \tag{3}
$$
since $2^{16n}$ times any fixed polynomial in $n$ is $O(u^{-\eta})$ and $\log B=O(n^2)$ in the second case. The constants may depend on the arc.

Put $h=1+D/2$ and $u_j=u_0 h^{-j}$ for $j\ge0$, starting small. Each passage costs at least
$$
 \big(0.85^{1-a}-0.65^{1-a}\big)u_j^{1-a}
$$
in the variation of $r^{1-a}$. Choose an integer $b$ with $0.85 h^{-b}<0.65$. For a single residue class of $j$ modulo $b$ the bands are disjoint. Trim each passage to stay in its band. Their time interiors are then disjoint within that residue class, including across different scales. Every finite sum of their variation costs is bounded by the total variation. Consequently
$$
 \sum_{j\ge1}u_j^{1-a}Q(u_j)<\infty .
$$
Taking $0<\eta<1-a$ in (3) and summing the geometric first term gives
$$
 \sum_{j\ge1}u_j U(u_j)<\infty . \tag{4}
$$

## 4. From the sum to the primitive

On $[u_j,u_{j-1}]$ one has
$$
 |A(q)|\le |A(u_0)|+\sum_{i=1}^j U(u_i).
$$
The right side is summable with weights $u_j$ by (4), since $\sum_{j\ge i}u_j=u_i/(1-h^{-1})$. Thus $\int_0^1|A(q)|\,dq<\infty$ and $q A(q)\to0$. Comparison to the first hit of $r(t)$ costs at most $C(r(t))$ turns. Hence $r(t)\phi(t)\to0$.

We can now cancel all complete excursions directly. The function $r$ is of bounded variation because $x\mapsto x^{1/(1-a)}$ is Lipschitz on $[0,1]$. On positive times the continuous BV chain rule gives
$$
 |\phi(t)-A(r(t))|\,|dr|\le c\,r(t)^{-a}|dr|=\frac{c}{1-a}|d(r^{1-a})|.
$$
This error is absolutely integrable. For $0<s<t$ we also have
$$
 \int_s^t A(r(v))\,dr(v)=\int_{r(s)}^{r(t)}A(q)\,dq .
$$
Indeed the signed measure $dr$ on $[s,t]$ pushed forward by $r$ is oriented Lebesgue measure between the endpoint values. Test against continuous functions by taking an antiderivative and using the BV chain rule, then use uniqueness of finite signed measures. The identity therefore holds for the Borel function $A$, bounded on this compact positive band since $T$ is increasing. The right side has a limit as $s\downarrow0$, tending to zero with $t$. Therefore the primitive
$$
 xy/2-\pi\left(r\phi-\int_0^t\phi\,dr\right),\qquad z=x+iy,
$$
extends continuously by zero. The compact polar chart argument and last-hit straight truncations of [A11 §4](returns.md) now give Liouville regularity. The uses of [Asano–Ike on approximation and concatenation](https://arxiv.org/abs/2609.11598v3) and [their rectangle theorem](https://arxiv.org/abs/2412.21057) are unchanged. If the stated closed curve had no square, all pieces would be Liouville regular and the rectangle theorem at angle $\pi/2$ would contradict that assumption.

## 5. A criterion with a variable return bound

More generally suppose $r$ has bounded variation and, for the same geometric scales and $n_j=\lceil\sqrt{\log_2(1/u_j)}\rceil$,
$$
 \sum_{j\ge1}u_j 2^{20 n_j}\big(1+C(u_j/2)\big)<\infty,
 \qquad
 \int_{(0,1]} (1+C(r(t)/2))\,|dr|(t)<\infty . \tag{5}
$$
The conclusions still follow. In the case $V\le U$ the first sum implies $\log B=O(n_j^2)$ by the outward estimate. Thus in either case
$$
 U(u_j)=O\left(2^{20n_j}(1+C(u_j/2))+(1+C(u_j/2))Q(u_j)\right)
$$
by absorbing the polynomial in $n_j$ into $2^{4n_j}$. On a trimmed passage the weight $1+C(r(t)/2)$ is at least $1+C(u_j/2)$ since $C$ is nonincreasing. The variation of $r$ there is at least $0.20u_j$. Summation by residue classes gives (4) again. Also $qC(q)\to0$ by monotonicity between consecutive scales. The second integral in (5) controls the error in §4 directly. This proves the extension.

**Scope.** The [finite tool](../RADIAL.md#locating-a-burst) checks individual subdivisions and angular comparisons. It cannot infer either infinite condition. The proof has no estimate here for the weighted variation of an arbitrary Jordan arc.
