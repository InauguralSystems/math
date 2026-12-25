# A17 · Keeping the center fixed in the winding sum

Status: Proof draft

For a Jordan curve $\Gamma$ of diameter $D$, put $r_j=2^{-j}D$. At $p\in\Gamma$ use one continuous lift of the angle of $q-p$ in turns as $q$ varies over the punctured curve. Write $b_j(p)$ for its oscillation over **all** visits to $r_j\le |q-p|\le 2r_j$, using zero for an empty set.

**Claim.** The following condition implies Liouville regularity and hence inscribed rectangles of every prescribed similarity class, including a square.
$$
 \lim_{m\to\infty}\ \sup_{p\in\Gamma}\sum_{j\ge m} r_j^2 b_j(p)=0. \tag{A}
$$
[A15](endpoint.md) assumes summability after taking the supremum separately at each scale. Here one center is used for the full tail. The convergence must still be uniform in that center.

Let $F:\mathbb D\to\Omega$ be a Riemann map to the bounded domain enclosed by $\Gamma$, extended homeomorphically to the closed disk. As in A15 §4 let
$$
 H(z,w)=\log\frac{F(z)-F(w)}{z-w}
$$
be a holomorphic logarithm on the bidisk using $F'$ on the diagonal. It is symmetric and extends continuously to distinct pairs in the closed bidisk. The key to (A) is to bound its imaginary part using one boundary center depending only on $w$. The following energy estimate controls how much the disk parameter turns during the comparison.

## 1. Separated continua in a round annulus

Let $\beta$ be a continuous path from $0$ to the unit circle, otherwise inside the open disk. Let $\alpha$ be a compact simple path in $0<|\zeta|<1$ disjoint from $\beta$. Suppose a locally Lipschitz function $u$ on the disk is zero on the interior points of $\beta$ and equals $L>0$ on $\alpha$. If a continuous argument lift along $\alpha$ has oscillation at least $N$ turns for an integer $N\ge2$, then
$$
 \int_{\mathbb D}|\nabla u|^2\,dA\ \ge\ 8(N-1)L^2. \tag{1}
$$

Every ray from zero contains at least $N$ points of $\alpha$ whose lifted arguments are distinct. Between any two of them the radial segment meets $\beta$. Indeed the intervening subpath of $\alpha$ closed by that radial segment has nonzero winding about zero, but zero winding about the outer endpoint of $\beta$. Hence $\beta$ intersects the closed path, necessarily on the radial segment. Sorting by radius, the $N$ values $L$ are separated by zeros.

Let $T$ be the logarithm of the ratio of maximum to minimum radius on $\alpha$. It is positive by the separation just proved. In coordinates $(t,\theta)=(\log|\zeta|,\arg\zeta)$ the Dirichlet integral on this annulus is $\int(u_t^2+u_\theta^2)\,dt\,d\theta$, with $\theta$ in radians. On every ray the variation is at least $2(N-1)L$. On every circle it is at least $2L$, since both paths meet that circle. By Cauchy–Schwarz the two energy terms are at least
$$
 \frac{8\pi(N-1)^2 L^2}{T},
 \qquad
 \frac{2L^2T}{\pi}.
$$
Their sum gives (1).

## 2. Application to a conformal disk

Let $g:\mathbb D\to\Omega$ be conformal with a homeomorphic extension to the boundary, $g(0)=X$, and let $p$ be a nearest boundary point to $X$ with $d=|p-X|$. For $s>d$ set
$$
 L=\log(s/d),\qquad
 u(\zeta)=\min\{L,\log^+(|g(\zeta)-X|/d)\},
$$
with $u(0)=0$. Take $\beta=g^{-1}([X,p])$. It is a path as above, with $u=0$. By change of variables
$$
 \int_{\mathbb D}|\nabla u|^2\,dA
 =\int_{\Omega\cap\{d<|Y-X|<s\}}\frac{dA(Y)}{|Y-X|^2}\le2\pi L.
$$
Thus a compact simple arc on the level $|g-X|=s$ winding through $N$ turns must satisfy
$$
 (N-1)\log(s/d)\le \pi/4. \tag{2}
$$
In particular for $s\ge2d$ the angular oscillation of any such path is at most three turns, since $2\log 2>\pi/4$. The same upper bound holds up to boundary endpoints by continuity. The argument also works for simple arcs in the superlevel $|g-X|\ge s$.

## 3. Fixed-center estimate

Take $|w|<1$, $X=F(w)$, and the nearest $p,d$ just described. Put $\omega=F^{-1}(p)$ and
$$
 W_p(a)=\sup_{|\xi|=1,\ |F(\xi)-p|\ge a}\frac{|\operatorname{Im}H(\xi,\omega)|}{2\pi}.
$$
For $z\ne w$ in the closed disk and $s=|F(z)-X|$,
$$
 \frac{|\operatorname{Im}H(z,w)|}{2\pi}\le W_p(s/2)+7. \tag{3}
$$

First, for $s<2d$, maximize the chosen sign of $\operatorname{Im}H(\cdot,w)$ on the compact set $|F(\cdot)-X|\le2d$ in the closed disk. The diagonal is regular. The maximum principle gives a maximizer on the unit circle or on the physical level $2d$, with the constant case immediate. For $s\ge2d$ keep the original point.

If the resulting parameter is interior, follow the physical circle centered at $X$ through its image to the end of the open component inside $\Omega$. Its radius is at least $2d$. There is a boundary endpoint since $\Gamma$ is connected, its minimum distance to $X$ is $d$, and the maximum distance on the closed domain occurs on $\Gamma$. For the running parameter $z'$ use $\zeta=(z'-w)/(1-\bar w z')$ and $g(\zeta)=F(z')$. By (2) the change of argument of $\zeta$ is at most three turns, so that of $z'-w=\zeta(1-\bar w z')$ costs at most $3+1/2$. The physical circle costs at most one turn. The total change of $\operatorname{Im}H/(2\pi)$ is at most $4.5$.

We now have a boundary point $Y'$. If $s\ge2d$ then $|Y'-p|\ge s-d\ge s/2$. If $s<2d$ and $|Y'-p|<s/2$, follow the boundary to the first exit from $B(p,s/2)$. Such an exit exists by the diameter inequality. Since $X$ lies outside the ball the physical argument costs at most a half-turn. The parameter argument about $w$ costs at most one turn on a proper subarc of the unit circle. This step costs at most $1.5$.

Finally hold the resulting boundary point fixed and move $X$ along $[X,p]$ to $p$. Both numerator and denominator of the chord quotient change argument by at most a half-turn each, as the physical segment misses the fixed point and its parameter lies on the unit circle. The final pair contributes at most $W_p(s/2)$. The total cost is $4.5+1.5+1=7$, proving (3).

If $|w|=1$, use $p=F(w)$ and the single-boundary argument of A15 §4. Indeed one can take a signed maximum of the physical angle on the circle at distance $s$ from $p$. It lies on the boundary because an interior image permits a small rotation. The parameter correction costs at most half a turn. This gives (3) in that case too.

## 4. Integration with two fixed centers

Let $W(D/2)$ be the finite global boundary bound in A15 §4. For $s\ge r_k$, comparison to a boundary point at distance at least $D/2$ from $p$, telescoping through dyadic levels as in A15, gives
$$
 W_p(s/2)\le W(D/2)+1/2+\sum_{j=1}^{k+1}b_j(p).
$$
For a subarc of $F(\tau e^{2\pi it})$ with $0<\tau<1$ as in A15 §5, choose one nearest boundary point $p_a,p_b$ for each endpoint. By symmetry of $H$, the endpoint of each chord can always be taken as its second parameter. Thus for all observers in the $k$th shell, A15 (3) and the circle chord formula there give the majorant
$$
 17+2W(D/2)+\sum_{j=1}^{k+1}\big(b_j(p_a)+b_j(p_b)\big)
$$
for the absolute winding after closing the subarc by a straight chord. Indeed the constant terms are bounded by $1+1/2+2(7+1/2)=16.5$. The two centers are independent of the shell and of the observer.

As in A15 (7), for a subarc of diameter in $[r_m,2r_m]$ multiply this majorant by $8\pi r_k^2$ and sum for $k\ge m$. For either center $p$,
$$
 \sum_{k\ge m}r_k^2\sum_{j=1}^{k+1}b_j(p)
 =\frac43\left(r_m^2\sum_{j\le m+1} b_j(p)
          +4\sum_{j\ge m+2}r_j^2 b_j(p)\right).
$$
This tends to zero uniformly in $p$ by (A). Indeed in the first term take out the finitely many indices $j<L$ for a fixed $L$. Their contribution tends to zero since each $\sup_p b_j(p)$ is finite. For the rest use $r_m^2\le4r_j^2$ when $j\le m+1$, then let $L$ increase. The constant part of the majorant has a vanishing geometric tail as well.

The smooth Green formula and the compactness argument in A15 §5 now yield Liouville regularity. Apply [Asano–Ike, Theorem 1.1](https://arxiv.org/abs/2609.11598v3).

**Consequence for a possible counterexample.** There must be some $\epsilon>0$ such that for arbitrarily large $m$ there is a single center $p$ and a finite $N\ge m$ for which $\sum_{j=m}^N r_j^2 b_j(p)>\epsilon$. The center may change with $m$. It does not follow that any one summand is bounded away from zero.

[The polygonal tool](../TAILS.md) encloses the entire sum at one prescribed center. Uniformity over the centers of an arbitrary Jordan curve remains an additional hypothesis.
