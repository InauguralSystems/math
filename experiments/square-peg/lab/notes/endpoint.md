# A15 · Winding at the ends of a chord

Status: Proof draft

A subarc closed by a chord has a pointwise winding formula in terms of argument lifts based at its two ends. For a Jordan curve the resulting bounds pass to all of its inner conformal approximations. This yields a sufficient condition for Liouville regularity using only boundary data. Neither rectifiability nor zero area of the boundary is assumed.

## 1. Boundary criterion

Let $\Gamma$ be a Jordan curve of diameter $D$. At each $p\in\Gamma$, take one continuous real argument $\theta_p(q)$ in **turns** of $q-p$ for $q\in\Gamma\setminus\{p\}$. Such a lift exists because the punctured curve is an open arc. Set
$$
r_k=2^{-k}D,\qquad
B_k=\sup_{p\in\Gamma}\operatorname{osc}\{\theta_p(q):q\in\Gamma,\ r_k\le |q-p|\le 2r_k\},\qquad k\ge1.
$$
The oscillation is the supremum minus the infimum, taken as zero on an empty set. Additive constants in the lifts have no effect. All visits to an annulus use the **same** lift. The subarc joining two visits may leave the annulus.

**Theorem.** If
$$
\sum_{k\ge1} r_k^2 B_k<\infty, \tag{1}
$$
then $\Gamma$ is Liouville regular. Consequently it inscribes a rectangle of every prescribed similarity class, including a square, by [Asano–Ike, Theorem 1.1](https://arxiv.org/abs/2609.11598v3).

In particular any square-free Jordan curve would have $r_k^2B_k>1/k^2$ at infinitely many scales. Thus at those scales some boundary point $p$ sees two other points at distances in $[r_k,2r_k]$ between which the intervening subarc avoiding $p$ makes more than $1/(k^2r_k^2)$ net turns about $p$. One may multiply this lower bound by any fixed positive constant. The point $p$ may change with scale. This conclusion is necessary for a counterexample. A curve with such oscillations can still contain squares.

**Reading the proof.** Section 2 computes the winding at a point using a single visible point of the arc. Section 3 gives a stand-alone area estimate. Sections 4 and 5 transfer boundary angles to smooth approximations and prove the theorem using the pointwise estimate. Sections 6 and 7 give other sufficient conditions. [The polygonal checker](../ENDPOINT.md) tests the identity in §2 independently of the analytic steps.

## 2. A pointwise formula on a simple open arc

Let $c:[0,1]\to\mathbb C$ be continuous and injective, $a=c(0)$, $b=c(1)$. Let $n(z)$ be the winding of the arc followed by the straight return $b\to a$. Define it to be zero on this trace when integrating. This convention makes no assertion about area swept on a positive-area trace. Choose a continuous real argument $\alpha(s,t)$, now in **radians**, of $c(t)-c(s)$ on $0\le s<t\le1$. The parameter triangle is convex.

Take $z$ off the trace and off the full line $ab$. From $z$ follow the ray perpendicular to that line going away from it. If the ray misses the arc, $n(z)=0$ by continuation to infinity. Otherwise write $p=c(v)$ for the first hit. Then $0<v<1$ and
$$
|p-a|\ge |z-a|,\qquad |p-b|\ge|z-b|.
$$
Denote by $\delta_p$ the change of argument about $p$ along the straight segment $b\to a$, with $|\delta_p|<\pi$. There is a sign $\sigma\in\{-1,1\}$ such that
$$
2\pi n(z)=\alpha(v,1)-\alpha(0,v)+\delta_p+\sigma\pi. \tag{2}
$$
In particular
$$
|n(z)|\le1+\frac{|\alpha(v,1)-\alpha(0,v)|}{2\pi}. \tag{3}
$$

**Proof.** Translate and rotate so $p=0$ and $z=L>0$. Choose $0<\rho<\min(L,|a-p|,|b-p|)$ and take $s<v<t$ at the first exits from the open disk of radius $\rho$ moving away from $v$ in each parameter direction. The arc between $s,t$ lies inside this disk except at its endpoints. The two endpoint directions $\psi_s,\psi_t$ at $p$ lie in $(0,2\pi)$ since $(p,z]$ misses the arc. They are different by simplicity.

First,
$$
|\alpha(s,v)-\alpha(v,t)|<\pi .
$$
In fact the fan of chords from $c(s)$ to $c(w)$, $s<w\le t$, points into the open half-plane centered on $p-c(s)$. Its continuous argument differs from $\alpha(s,v)$ by less than $\pi/2$. At $c(t)$ the corresponding incoming fan gives $|\alpha(s,t)-\alpha(v,t)|<\pi/2$ as well. Consequently
$$
\alpha(s,v)-\alpha(v,t)=\psi_s-\psi_t+\sigma\pi
$$
with $\sigma=+1$ if $\psi_s<\psi_t$, and $-1$ otherwise.

For $w\ne v$ set
$$
\lambda(w)=\operatorname{Arg}\frac{c(w)-z}{c(w)-p}
$$
using the principal argument, which is continuous since the segment from $p$ to $z$ misses all other arc points. On $[0,s]$ and $[t,1]$ the changes of argument about $z$ are the changes about $p$ plus the changes of $\lambda$. The latter corrections for the full outer pieces including the chord sum to $\lambda(s)-\lambda(t)$, because the same ratio has a continuous principal argument on the chord. The changes of argument about $p$ on those pieces sum to
$$
\alpha(s,v)-\alpha(0,v)+\alpha(v,1)-\alpha(v,t)+\delta_p .
$$

On the inner arc $[s,t]$ write $\eta(w)=\operatorname{Arg}(1-c(w)/L)$. Its change equals the change of argument about $z$. At $j=s,t$ we have $\lambda(j)=\pi+\eta(j)-\psi_j$. To check the branch, both sides are continuous as the radial point $\rho e^{i\psi_j}$ ranges over $0<\psi_j<2\pi$, and they agree at $\psi_j=\pi$. Thus the outer corrections plus the inner change are $-\psi_s+\psi_t$. Substitution gives (2).

## 3. A bound involving only annular readings at the two ends

For the arc of §2 let $d=\operatorname{diam} c$, $s_k=2^{-k}d$. Let $b_{e,k}$ be the angular oscillation in turns over all visits to $[s_k,2s_k]$ about $e=a$ or $b$, using the lift along the open arc away from that endpoint. Then
$$
\int_{\mathbb C}|n(z)|\,dA(z)
\le C\left(d^2+\sum_{k\ge1}s_k^2(b_{a,k}+b_{b,k})\right) \tag{4}
$$
with $C=128\pi/3$. Infinite values are allowed.

To bound (3), first suppose $|a-b|\ge d/4$. Subtract $\alpha(0,1)$ from each of $\alpha(v,1)$ and $\alpha(0,v)$. The differences are changes of argument about $b$ and $a$ respectively. If $|a-b|<d/4$, choose $q=c(w)$ farthest from $a$. Then $|q-a|\ge d/2$, $|q-b|>d/4$ and $0<w<1$. In this case subtract $\alpha(w,1)$ from $\alpha(v,1)$ and $\alpha(0,w)$ from $\alpha(0,v)$. The additional term satisfies
$$
|\alpha(w,1)-\alpha(0,w)|\le 3\pi .
$$
Indeed $q$ is a support point of the disk centered at $a$ of radius $|q-a|$. The incoming and outgoing fans at $q$ each have arguments in intervals of width at most $\pi$. The two arguments at the small first exits around $q$ differ by less than $\pi$ as proved in §2. Moving each to the respective end costs at most $\pi$.

For $s_k\le\min(|z-a|,|z-b|)\le2s_k$, both radial distances of $p$ are at least $s_k$. Every angular change just described, divided by $2\pi$, is at most $\sum_{j\le\max(k,2)}b_{e,j}$ in absolute value. To see this, choose intermediate visits to the dyadic radii between the two compared points, and telescope using the single lift. They exist by continuity. Their chronological order is immaterial. This use of a single lift is important.

The index vanishes off the convex hull of the arc. Every point of that hull has distance at most $d$ from each endpoint. The area of the indicated shell about the nearer endpoint is at most $8\pi s_k^2$. Thus the shell bound on $|n|$ is $5/2+\sum_{j\le\max(k,2)}(b_{a,j}+b_{b,j})$. The sum of $s_k^2$ for $k\ge j$ is $4s_j^2/3$. For $j=2$ include $k=1$ too, giving $16s_2^2/3$. Multiplication by the shell area bound gives (4).

## 4. Passing a chord-angle bound into the conformal disk

For a Jordan domain bounded by $\Gamma$ take a Riemann map $F$ extending homeomorphically to the closed disk, by Carathéodory's theorem. On the open bidisk choose a holomorphic logarithm
$$
H(z,w)=\log\frac{F(z)-F(w)}{z-w}
$$
with the quotient extended by $F'(z)$ on the diagonal. The quotient never vanishes by univalence and regularity. The logarithm extends continuously to all distinct pairs in the closed bidisk. Locally the quotient stays in a disk avoiding zero near any such pair. A local logarithm there agrees up to a constant multiple of $2\pi i$ with the chosen one on a connected interior neighborhood, giving the extension.

Define
$$
W(s)=\sup\left\{\frac{|\operatorname{Im}H(z,w)|}{2\pi}:
 |z|=|w|=1,\quad |F(z)-F(w)|\ge s\right\}
$$
for $0<s\le D$. This is finite by compactness. The oscillations $B_k$ are also finite, since at a fixed boundary $w$ the factor $z-w$ has its argument in a half-circle as $z$ varies over the rest of the boundary.

**Transfer estimate.** For any distinct points $z,w$ of the closed disk,
$$
\frac{|\operatorname{Im}H(z,w)|}{2\pi}\le W(|F(z)-F(w)|)+\tfrac12. \tag{5}
$$

First move to a pair with at least one coordinate on the boundary, keeping the physical chord length $s=|F(z)-F(w)|$ fixed and without decreasing either chosen sign of $\operatorname{Im}H$. If both points are interior, translate the two parameters by the same complex $h$ in the compact lens $|z+h|,|w+h|\le1$. The level $|F(z+h)-F(w+h)|=s$ is compact. On this level $\operatorname{Re}H(z+h,w+h)=\log(s/|z-w|)$ is fixed. A maximum of the chosen sign of the imaginary part cannot be attained only in the interior. If the holomorphic function of $h$ is nonconstant, its open image near such a maximizer would allow the same real part and larger signed imaginary part. If constant, continuation to the lens boundary suffices.

The logarithm $H$ is symmetric since its difference from the transposed logarithm is a constant in $2\pi i\mathbb Z$ and vanishes on the diagonal. Thus suppose $|w|=1$. For $z\ne w$ set $\chi(z)=\operatorname{Arg}(1-z/w)$. This has range in $(-\pi/2,\pi/2)$. The sum $\operatorname{Im}H(z,w)+\chi(z)$ is an argument of $(F(z)-F(w))/(-w)$. Each of its two signed maxima on the compact level $|F(z)-F(w)|=s$ is attained at the boundary, since an interior point permits a small rotation of the image about $F(w)$ inside the open domain, preserving the radius. The adjustment by $\chi$ costs at most $\pi$ in radians. This proves (5) at the original chord length.

For $s\ge r_k$, the boundary readings give
$$
W(s)\le W(D/2)+\tfrac12+\sum_{j=1}^k B_j . \tag{6}
$$
Indeed for fixed $p=F(w)$ there is a boundary point at distance at least $D/2$ from $p$. Compare to that point, telescoping argument differences in the intervening dyadic bands exactly as in §3. The unit-circle chord factor changes argument by at most $\pi$.

## 5. Uniform bounds for the integrals over short arcs

Use the smooth curves $c_\tau(t)=F(\tau e^{2\pi it})$ for $0<\tau<1$ and the boundary curve for $\tau=1$. On any proper forward parameter interval $I$ of length less than one this is a simple open arc. Use its chord closure as in §2. The chord angle in radians has the lift
$$
\alpha(s,t)=\pi(s+t)+\pi/2+
\operatorname{Im}H(\tau e^{2\pi it},\tau e^{2\pi is}),
\qquad s<t<s+1.
$$
The first two terms give the argument of the circle chord since $\sin(\pi(t-s))>0$. The difference of those terms in (3) is at most $\pi$. For an observer at distance at least $r_k$ from both endpoints, the two physical chords used there have length at least $r_k$. Equations (3), (5), (6) imply
$$
|n_{\tau,I}(z)|\le 4+2W(D/2)+2\sum_{j\le k}B_j .
$$
Write $d_{\tau,I}=\operatorname{diam} c_\tau(I)$ and choose $m$ with $r_m\le d_{\tau,I}\le2r_m$. The diameter cannot exceed $D$ since the closed domain lies in the convex hull of $\Gamma$. Summing the shells of §3, now with the original scales $r_k$, gives
$$
\int_{\mathbb C}|n_{\tau,I}|\,dA\le
 8\pi\sum_{k\ge m}r_k^2\left(4+2W(D/2)+2\sum_{j\le k}B_j\right). \tag{7}
$$
Under (1) the series converges by geometric summation, so its tail tends to zero. Uniform continuity of $F$ on the closed disk makes this bound tend uniformly to zero as $|I|\to0$, independently of $\tau$.

For $\tau<1$, Green's theorem with winding number bounds the absolute integral of $y\,dx$ on the chord closure by (7). The straight return contributes at most $\sup_{\overline\Omega}|y|\,d_{\tau,I}$. Thus the running primitives of the smooth curves are equicontinuous on one period, hence uniformly bounded there after normalization at zero. Along a sequence $\tau\uparrow1$, Arzelà–Ascoli gives a uniformly converging subsequence of primitives on one period. For the normalized primitives $f_\tau$ we have $f_\tau(t+\ell)=f_\tau(t)+\ell f_\tau(1)$ for integer $\ell$, giving local uniform convergence on the real line. Rescale the parameter to period $2\pi$. The embeddings converge uniformly to the boundary, proving Liouville regularity as defined in [Asano–Ike, Definition 1.2](https://arxiv.org/abs/2609.11598v3). This argument does not need Green's theorem on the rough boundary itself.

## 6. Replacing all-visits oscillation by estimates on actual subarcs

Here is a stronger sufficient hypothesis if one wants to measure only contiguous subarcs staying in annuli. Fix $p,r$ and take the components of the times on the punctured curve where $r/2<|q-p|<4r$ which meet the closed band $r\le|q-p|\le2r$. Call these visits $V$. There are finitely many by uniform continuity, since each must travel a distance at least $r/2$ before leaving the larger band. Then
$$
\operatorname{osc}_{r\le|q-p|\le2r}\theta_p(q)
\le \sum_V (2+\operatorname{osc}_V\theta_p).
$$
Indeed between the last closed-band time of one visit and the first of the next, the arc is inside the smaller circle of radius $r$ or outside the larger circle of radius $2r$, except for its two endpoints on that same circle. Closing by a circular arc gives a Jordan curve. Its winding has absolute value at most one and the closing arc costs less than a turn. Telescoping proves the bound. This replacement can overestimate badly because it discards cancellations between visits.

## 7. A criterion using only definite radial drops

Choose any simple periodic parametrization $\gamma$ of the curve, with period one and injectivity understood modulo one. For $p=\gamma(s)$ use either of the two half arcs $q(h)=\gamma(s\pm h)$ for $0<h\le1/2$. Write $d(h)=|q(h)-p|$. All distances here are ordinary radii. Let $C(R)$ be the supremum of
$$
|\theta_p(q(h_2))-\theta_p(q(h_1))|
$$
over all such centers and half arcs and all $0<h_1<h_2\le1/2$ for which
$$
d(h_1)\ge R,\qquad d(h_2)\le (31/32)d(h_1).
$$
Take zero for an empty supremum. For every fixed $R>0$ this is finite by compactness and injectivity, since the first time is bounded away from zero and the second is later. The choice of $31/32$ is for convenience.

**Corollary.** If $\sum_{k\ge1}r_k^2 C(r_k)<\infty$, then $\Gamma$ is Liouville regular. In particular $C(R)=O(R^{-b})$ for any fixed $b<2$ suffices. This criterion imposes no bound on the variation of the radius. It does require uniform control over all centers and both directions.

**Proof.** First consider two points in a common half arc with $d(h_1),d(h_2)\in[r,2r]$, $h_1<h_2$. Put $C=C(r/4)$. We show that the angular difference in turns is at most $60(C+1)$.

Suppose instead it is larger, and change the sign of the lift if needed so the difference is positive. Take the first hit after $h_1$ of the level $\theta_p(q(h_2))-C-1$ and the last hit before that of $\theta_p(q(h_1))+C+1$, with levels written for this signed lift. On the intervening time interval all levels are between these two, so
$$
r/2<d(h)<3r.
$$
Indeed a radius at most $r/2$ would give a forbidden drop from $h_1$ and one at least $3r$ a forbidden drop to $h_2$.

Choose a new center $p'=q(h')$ with $0<h'<h_1$ and $|p'-p|=r/4$. All times on the intervening interval also belong to the same directed half arc from $p'$, and their new radii exceed $r/4$. The two angular lifts differ there up to a constant by less than a quarter turn, since $(q-p')/(q-p)$ lies in the disk of radius $1/2$ centered at 1. This holds for the signed lifts as well.

Choose 20 increasing levels in the intervening range with successive gaps greater than $C+1$, alternating first a ray opposite $p'-p$ and then the ray of $p'-p$. This is possible because the range exceeds $58(C+1)$ and one can take each prescribed ray within one turn above the next threshold. Take successive first hits. Across each ordered pair of these times both centers see differences exceeding $C$. Therefore neither radius can decrease by a factor of $31/32$ or more.

For the ten pairs from the opposite ray to the ray of $p'-p$ the new radii are $d_{\rm first}+r/4$ and $d_{\rm second}-r/4$. Thus each pair increases the old radius by more than
$$
r/2-(3r+r/4)/32>3r/8.
$$
Across the nine intervening gaps the original radius can lose at most $3r/32<r/8$ per gap. Total growth exceeds $(30-9)r/8>5r/2$, impossible within $(r/2,3r)$. This proves the same-half bound.

For points on different halves compare each to the common opposite point $\gamma(s+1/2)$. Its distance from $p$ has a positive uniform lower bound by compactness. For sufficiently large $k$, this distance is at least $r_k$. Telescoping through intermediate dyadic levels within each half arc gives
$$
B_k\le 120\sum_{j=1}^k(1+C(r_j/4)).
$$
The lift is the same on the two halves since they meet at the common opposite point. As $r_j/4=r_{j+2}$, geometric summation proves (1).

## Scope

The main test retains a single angular lift over all visits to the same band. The theorem does not yet exclude large net angular differences accumulated through many returns on a square-free curve. A connection to the local area estimates is [Jandhyala, §4](https://hexagonmath.org/pdf/2612.02851v1), which bounds polygonal integrals using counts of near-endpoint pieces. The derivation here uses a different estimate on the winding itself.
