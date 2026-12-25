# A49 · Two interleaved spirals with opposite exits

Status: Proof draft

The construction uses the rapidly decreasing radial height $f(s)=\exp(-100e^s)$ from [the single spiral, A46](lacunary.md). A point $Z$ has radial height $|Z|-1$. The two clocks are shifted by **two radians**, and the outer endpoints are on opposite rays. This choice puts both straight exits outside the turns. The exit rays need no bend. Section 6 uses these exits to place a point of Liouville nonregularity in the interior of a square-free Jordan arc.

## 1. The module

Fix an integer $N\ge1$, let $T=2\pi N$, and use the two arcs
$$
 U(t)=(1+f(t))e^{it},\qquad \pi\le t\le T,
$$
$$
 V(t)=(1+f(t+2))e^{it},\qquad 0\le t\le T .
$$
Join their terminal points by the radial segment
$$
 J=[1+f(T+2),1+f(T)] .
$$
Follow $U$ forward, $J$ inward, then $V$ backward. The resulting compact arc has endpoints $-1-f(\pi)$ and $1+f(2)$. Add both exterior real rays ending at those points. Call the union $S$.

The compact arc is simple. Indeed equality of two angular positions forces the difference of their times to be a multiple of $2\pi$, which cannot compensate for a clock shift of 2. All earlier visits to the positive real ray have clock less than $T$. The real parts of the compact arc are between its two endpoint abscissas, with equality only at the respective endpoints. For the left inequality the only heights exceeding $f(\pi)$ occur on $V$ with $0\le t<\pi-2<\pi/2$, hence with positive real part.

**Claim.** $S$ contains no square of positive side.

## 2. Preliminary bounds

Write $h_0=f(2)<10^{-100}$. Indeed $e^2>7$ and $e^7>10$. For $b>a$ we use
$$
 f(b)=f(a)^{\exp(b-a)} . \tag{1}
$$
When classifying a vertex, count a point common to a ray and a spiral as a ray point, and a point of $J$ as a connector point.

At most one vertex can lie on the exterior rays. Two on the same ray, if adjacent, would require two more vertices with the same two abscissas, and if opposite would require two with the common midpoint abscissa. Both possibilities violate the abscissa bounds. For points on opposite rays, adjacency would require absolute ordinate at least 2 for the remaining vertices. If opposite, it would require absolute ordinate at least $1+h_0/2$. But all vertices away from the real axis have absolute ordinate less than this. Indeed on $V$ for $t<1/2$ the ordinate has magnitude less than $.51$, and all other spiral points have radial height at most $f(2+1/2)<h_0/2$.

Suppose now there is a square and put $h=\max_Z (|Z|-1)$ over its vertices. The two sums of squared radii on opposite pairs agree. If $h>h_0$ the maximizing vertex lies on an exterior ray and the other diagonal consists of nonray vertices. Hence $(1+h)^2+1\le2(1+h_0)^2$ in that case, and always $0<h\le3h_0$. For its center $m$ and circumradius $\rho$, we have
$$
 |m|^2+\rho^2\ge1,\qquad 4|m|\rho\le3\sqrt2 h .
$$
Indeed the differences of squared radii on the two diagonals are the components of $4\rho m$ in their orthonormal frame. Thus $|m|\le2h$ or $\rho\le2h$.

## 3. Large squares

If $|m|\le2h$, the directions about the origin are within $.01$ radians of the corresponding square directions. More precisely each error is bounded by $\arcsin(2h)$, since a vertex has modulus at least one and the displacement is at most $2h$. Twice this bound is below $.01$. In particular the angular separation of any two vertices, modulo $2\pi$, is within $.01$ of a nonzero multiple of $\pi/2$.

If there is a right ray vertex, its two neighbors have angles within $.01$ of $\pm\pi/2$. Both have clock at least $2+\pi/2-.01$, so their heights are at most $f(2)^{1.4}$. If there is a left ray vertex, these same neighbors have heights at most $f(\pi)^{1.4}$ because $2+\pi/2-.01-\pi>.4$ and $\exp(.4)>1.4$. In either case the two neighboring excesses $|Z|^2-1$ sum to less than the excess at the ray vertex. This contradicts the opposite-pair identity.

For spiral vertices, the clocks are $t$ and $t+2$. Any two of their clocks differ by more than $.4$, since the distance from 2 to a multiple of $\pi/2$ is greater than $.41$. If a vertex lies on $J$, a neighboring vertex has angle within $.01$ of $\pi/2$, so its clock is at most $T-3\pi/2+2+.01<T-.4$. There can be at most one connector vertex. Hence the earliest spiral clock has height $h$, and every other vertex has height at most $h^{1.4}$ by (1). This again contradicts the opposite-pair identity, since the two neighboring excesses sum to at most $6h^{1.4}<2h$.

## 4. Small squares away from the last connector

Suppose $\rho\le2h$. The mutual distances are at most $4h$, so all directions differ by at most $7h$ radians modulo $2\pi$. Indeed for two radii at least one the distance dominates the distance between the corresponding unit vectors, and the angle between them is at most $\pi/2$ times that unit chord length.

Exclude for now the following case, treated in §5. A connector vertex is present, no exterior ray is used, and **all** spiral vertices satisfy $t>T-.01$.

For bookkeeping give a right ray point clock 2 and a left ray point clock $\pi$. Its actual height can exceed $f$ of this clock. Take the least clock $s$ among the nonconnector vertices. If a ray occurs, it has this least clock. Indeed near the positive ray the available spiral clocks start at 2 and near the negative ray those of $V$ are at least $\pi+2-7h$ and those of $U$ at least $\pi$.

The leading group consists of the **nonconnector** vertices with clocks within $.1$ of $s$, including any ray vertex. All its spiral points lie on a single local piece of one spiral, with clocks in $[s,s+7h]$. Every other spiral clock is at least $s+1.9$, by the shift 2 and the mutual angle bound. Any connector point present has height at most $f(T)$ with $T>s+1.9$. Indeed, in the presence of a connector and outside the case deferred to §5, either there is a right ray point or there is a spiral time at most $T-2\pi+7h$. A connector cannot coincide in direction to within $7h$ with a left ray point. This proves that every nonleading height is at most
$$
 f(s)^6\le h^6 . \tag{2}
$$

Three vertices cannot lie on the leading spiral piece. Use coordinates tangential and radially outward relative to the ray of its initial clock $s$ (the actual angle is $s$ or $s-2$). For angular increment $u\in[0,7h]$ the coordinates are $(r\sin u,r\cos u-1)$ with $r=1+f(s+u)$. Since $|f'|=f\log(1/f)<.001$ there, the first derivative of the first coordinate is above $.99$, and the absolute derivative of the second is below $.005$. Hence all chord slopes have absolute value below $.01$. Three vertices would give perpendicular chords.

If a ray vertex and two spiral vertices belong to the leading group, the fourth vertex is nonleading. The ray height is largest and either leading spiral height exceeds the fourth strictly. The opposite-pair equality then forces the two leading spiral vertices to be opposite. This is impossible. In the same tangential coordinates their abscissas are nonnegative and distinct, while the ray abscissa is zero. For a diagonal joining those two points the mean abscissa is at least half their abscissa separation. The other diagonal changes abscissa from that mean by only half their ordinate separation, which is strictly smaller.

There must be at least two leading vertices, since otherwise (2) contradicts the opposite-pair identity. Thus there are exactly two, necessarily adjacent since the leading heights strictly exceed all others. Their height difference is at most $3h^6$ by (2) and the identity. Indeed the difference of their squared radii equals up to sign the difference for the other pair. The smaller leading height is therefore at least $h/2$. Their distance, the side of the square, is at least $(h-h^6)/\sqrt2$ by comparison with a nonleading vertex. Their angular separation $u$ is therefore at least $h/5$, since their distance is at most $3h^6+(1+h)u$.

The vertex of the later clock has height $f(s+u)$ and the other has height at least $f(s)\ge h/2$. Hence their height difference is at least
$$
 f(s)\big(1-\exp(-100e^s(e^u-1))\big)
 \ge f(s)(1-e^{-u})\ge hu/4>3h^6 .
$$
This contradiction finishes the case.

## 5. Small squares meeting the last connector

We are left with the deferred case of §4. Put $k=f(T)$, $\ell=f(T+2)$, $L=-\log k=100e^T>50000$. For the numerical bound on $L$ one can use the Taylor sum through degree 10 for $\exp(6.28)$, which exceeds 500. At a terminal spiral point let $u=T-t$. Then $0\le u\le7h$ and $h\le f(T-.01)\le k^{.98}$. Consequently
$$
 h\le f(T-7h)\le k\exp(7Lk^{.98})\le2k .
$$
For instance $L k^{.98}\le6/(.98^3 L^2)$ by the exponential series, so both $7L k^{.98}$ and $14Lk$ are below $1/2$. Use the coordinates $(x,y)=(-\operatorname{Im}Z,\operatorname{Re}Z-1)$. The connector lies on $x=0$ at heights $[\ell,k]$. Both spiral portions are graphs over $x\ge0$ with coordinates
$$
 x=(1+F(u))\sin u,\qquad y=(1+F(u))\cos u-1,\qquad 0\le u\le14k ,
$$
where $F(u)=f(T-u)$ on the upper portion and $F(u)=f(T+2-u)$ on the lower one.

Every chord slope of the upper graph is in $(10k,.01)$, and every lower slope is less than $k$ and greater than $-.01$. Indeed $F'=F\log(1/F)$, with $k\le F\le2k$ above and $F\le k^6$ below. Thus $F'\ge kL/2$ above, $F'\le6L k^6$ below and $F'<.001$ on both. Indeed $.99<x'= (1+F)\cos u+F'\sin u<1.01$ and $|y'|=|F'\cos u-(1+F)\sin u|<.005$. Above, $y'>.99kL/2-15k$ and below, $y'\le6Lk^6<.99k$. In particular the upper graph for $x>0$ lies strictly above $k$ and the lower graph lies at or below $k^6$.

If two connector points are used they form a vertical side, since all vertices have $x\ge0$. The opposite vertical side at $x>0$ needs two points at heights at most $k$, impossible on a single lower graph. With just one connector vertex the three other vertices split two and one between the graphs by the slope bounds.

If two lie on the upper graph they are above the other two, hence adjacent. Their directed difference from left to right is $(r,s)$ with $r,s>0$. The other edge is obtained by translation by $(s,-r)$, which cannot reach $x=0$.

If two lie on the lower graph they too are adjacent. The sum of their ordinates is at most $2k^6$ while the other two have sum at least $k$. Write their left-to-right difference as $(r,s)$ with $r>0$ and $s<kr$. Translation to the upper edge is by $(-s,r)$, since its mean height is higher. The left endpoint of this edge must be the connector point, so the right endpoint is on the upper graph at $x=r$. Its rise from the connector point is at least the rise of the upper graph from $x=0$, strictly greater than $10kr$. This contradicts $s<kr$. The claim follows.

## 6. An interior point of nonregularity

On the real interval $[-1,1]$ let $p_n=2^{-n}$ and $\lambda_n=p_n/100$ for $n\ge1$. Replace the translated and scaled interval
$$
 p_n+\lambda_n[-1-f(\pi),1+f(2)]
$$
by the corresponding compact module, with $N_n=\lceil n\lambda_n^{-2}\rceil$ turns in the formula for $T$. This gives a Jordan arc by parametrizing each replacement on the deleted interval, linearly in the given parameters on the three pieces. The modules are disjoint, their diameters tend to zero and they converge to the interior point $0$ of the arc.

If a square uses points of two distinct modules, let $i$ be the smallest index used. Its horizontal span is at least $p_i/2-4\lambda_i$ and its vertical span at most $4\lambda_i$, impossible since a square has equal spans. A square using only one module and the remaining straight portions is excluded by the claim, since the straight portions lie on that module's two exterior rays. Four collinear points do not give a square.

The $V$ spiral alone in each module has centered signed integral of magnitude
$$
 \frac{\lambda_n^2}{2}\int_0^{2\pi N_n} (1+f(t+2))^2\,dt
 \ge\pi n .
$$
Here the form is $\tfrac12(x\,dy-y\,dx)$ about the module center. For endpoints on the real axis the integral of $y\,dx$ is exactly the negative of this centered integral, by the differential of $(x-p_n)y/2$. On the compact interior part $2\pi\le t\le2\pi(N_n-1)$ both endpoints are still on the real axis and the magnitude is at least $\pi(n-2\lambda_n^2)$. There a Liouville primitive would agree up to a constant with the ordinary line integral by [Asano–Ike, Lemmas 2.2 and 6.2](https://arxiv.org/abs/2609.11598v3). The unbounded increments contradict continuity of a primitive on any subarc neighborhood of $0$.

One can make the arc differentiable with nonzero derivative at $0$ by choosing $\lambda_n=p_n^2/100$ instead and keeping the same rule for $N_n$. Indeed for a parameter $t$ in the deleted interval the displacement from $(t,0)$ is at most $4\lambda_n=o(p_n)$ and $t/p_n\to1$. Elsewhere the parametrization is unchanged.

This proves the existence of a square-free Jordan arc that is not Liouville regular at an **interior** point. It gives no square-free Jordan curve. In particular an argument using only unbounded signed area on arbitrarily small interior subarcs cannot settle the closed-curve problem.

[Exact checks of constants and finite placements](../INTERLEAVED.md)
