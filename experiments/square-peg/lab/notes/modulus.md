# A18 · Annular winding and boundary harmonic measure

Status: Proof draft

The [endpoint test](endpoint.md) needs an upper bound on angular spread near a boundary point. We obtain one from the harmonic measures of the two ends of a winding arc. A consequence is that a Jordan curve inscribes every rectangle shape if the modulus of continuity of its boundary parametrization by harmonic measure satisfies (5) below. One may also use the average of interior and exterior harmonic measure. The last section gives a necessary geometric condition for a counterexample.

## 1. Angular separation and harmonic measure

Consider a Jordan domain $\Omega$ of diameter $D$, with conformal map $F:\mathbb D\to\Omega$ extending homeomorphically to the closed disk. Let $\mu$ be harmonic measure from $F(0)$, the pushforward by $F$ of normalized circle length. Fix $p\in\partial\Omega$, a continuous angular lift $\theta_p$ in turns off $p$, and a radius $r>0$.

**Two-set estimate.** Suppose $E_1,E_2\subset\partial\Omega$ are Borel sets of positive harmonic measures $\mu_i$ lying in $r/2\le|q-p|\le4r$. If their lifted angular ranges are separated by at least $M$ turns, then
$$
 M\le 64\left(\sqrt{3+\log(2/\mu_1)}
             +\sqrt{3+\log(2/\mu_2)}\right). \tag{1}
$$
In particular $\mu_1\mu_2\le4\exp(6-M^2/8192)$. The endpoints of the observed winding can lie on different visits with arbitrary excursions in between. There is no radial or angular monotonicity assumption.

## 2. The angular cost of a simple path

The lift on the boundary extends to $\bar\Omega\setminus\{p\}$, since the corresponding punctured closed disk contracts to its center. Take a simple path with endpoints in the band $[r/2,4r]$ and interior in $\Omega$, locally smooth there. Its net angular change in turns is bounded by twice the following weighted length
$$
 \int_{\{r/4\le |Y-p|\le8r\}}\frac{|dY|}{|Y-p|}. \tag{2}
$$
Here and below paths may be piecewise smooth. It suffices that they are rectifiable on compact interior subintervals.

To see this, mark the components of the times outside $[r/2,4r]$ that also reach outside $[r/4,8r]$. Each costs at least $2\log2$ in (2) from the two passages through a collar. If (2) is finite there are only finitely many. Each marked excursion has its endpoints on one circle and otherwise misses the circle. Closing by a shorter circular arc gives a Jordan curve, so its absolute net angle is at most $3/2$ turns. Off the marked intervals the path stays in the enlarged band, where angular change costs at most (2) divided by $2\pi$. One may take limits at the two endpoints. Since $1/(2\pi)+3/(4\log 2)<2$, the claim follows.

## 3. Averaging over paths

On the disk use
$$
 \rho(z)=\frac{|F'(z)|}{|F(z)-p|}\,
 \mathbf 1_{\{r/4\le|F(z)-p|\le8r\}},\qquad
 U(\xi)=\int_{\mathbb D}\frac{\rho(z)}{|z-\xi|}\,dA(z).
$$
By change of variables $\|\rho\|_2^2\le2\pi\log32$. For $\xi\in\partial\mathbb D$ and a point $Z$ chosen uniformly in $B(0,1/2)$, integration in polar coordinates about $\xi$ gives
$$
 \mathbb E\int_{[\xi,Z]}\rho\, ds
 \le \frac8\pi U(\xi).
$$
Indeed each radial length is at most two, so integrating the endpoint radius with its area weight costs at most $\int_0^2 t\,dt=2$. The disk of sampling has area $\pi/4$.

For distinct $\xi,\eta$ representing the two boundary sets, the broken line from $\xi$ to $Z$ to $\eta$ is simple almost surely. Its physical image therefore gives
$$
 M\le\frac{16}\pi\big(U(\xi)+U(\eta)\big).
$$
If $M=0$ the conclusion is immediate. Otherwise the endpoint sets are disjoint.

Write $\sigma$ for normalized circle length. For any parameter set $E$ of measure $m>0$ define
$$
 K_E(z)=\frac1m\int_E\frac{d\sigma(\xi)}{|z-\xi|}.
$$
Then
$$
 \|K_E\|_2^2\le 2\pi\big(3+\log(2/m)\big). \tag{3}
$$
Indeed, for $\delta=|\xi-\eta|>0$,
$$
 \int_{\mathbb D}\frac{dA(z)}{|z-\xi||z-\eta|}
 \le 4\pi+2\pi\log(4/\delta).
$$
Each disk of radius $\delta/2$ about one endpoint contributes at most $2\pi$, since the distance to the other is at least $\delta/2$. Elsewhere use half the sum of the reciprocal squared distances. For fixed $\xi$, $\sigma\{|\xi-\eta|\le h\}\le h/2$ for $0<h\le2$ by the elementary chord bound. Hence integrating the log term over $\eta\in E$ costs at most
$\int_0^\infty\min(m,2e^{-v})\,dv=m(1+\log(2/m))$.
Averaging over both endpoints yields (3).

The average of $U$ on $E$ is thus at most $\|\rho\|_2\|K_E\|_2$. Apply this to both preimage sets. The coefficient in (1) can be taken to be $32\sqrt{\log32}<64$. Squaring and using $(a+b)^2\le2(a^2+b^2)$ gives the stated product bound.

## 4. Consequences for the uniform tail test

Let $b(p,r)$ here denote the oscillation on the entire band $[r,2r]$ in the notation of [A15](endpoint.md). If $b(p,r)>2$, take the two sets in the larger band $[r/2,4r]$ whose angles respectively lie within one turn of the minimum and maximum on $[r,2r]$. Both have positive harmonic measure by continuity. Their product is at most $4\exp(6-(b(p,r)-2)^2/8192)$. Conversely the square root of the log of the reciprocal product, up to absolute constants and an additive constant, gives an upper bound for $b(p,r)$. These masses may be used directly in the fixed-center test (A) in [A17](tails.md).

In particular, let $\omega(h)$ be the maximum boundary displacement $|F(\xi)-F(\eta)|$ over pairs at shorter normalized circle distance at most $h$, where $0\le h\le1/2$. For $0<r\le D/2$ set
$$
 \eta(r)=\sup\{h\le1/2:\omega(h)\le r/8\}.
$$
The parameter intervals of radius $\eta(r)$ about the extremizers lie in the two sets above. Indeed they map into disks of radius $r/8$ around their respective images, so the continuous angular lift changes by less than a half-turn on each interval. Hence uniformly in $p$
$$
 b(p,r)\le 2+128\sqrt{3+\log(1/\eta(r))}. \tag{4}
$$
By [A15](endpoint.md), Liouville regularity and all rectangle shapes follow from
$$
 \int_1^\infty \omega(e^{-t})^2\,\frac{dt}{\sqrt t}<\infty. \tag{5}
$$
Indeed by monotonicity on each $[r_k/2,r_k]$ we have
$$
 \sum_{k\ge1} r_k^2\sqrt{\log(1/\eta(r_k))}
 \le \frac83 \int_0^{D/2} r\sqrt{\log(1/\eta(r))}\,dr .
$$
Use $\sqrt x=\int_0^x dt/(2\sqrt t)$ and interchange the nonnegative integrals. For $t\ge1$ we have $\eta(r)<e^{-t}$ only if $r<8\omega(e^{-t})$. Integrating first in $r$ therefore bounds this part by 16 times the integral in (5). The part with $t<1$ is finite.

For example $\omega(h)=O((\log(1/h))^{-a})$ with $a>1/4$ suffices. At $a=1/4$ an additional factor $(\log\log(1/h))^{-b}$ with $b>1/2$ suffices.

## 5. Simultaneous visibility from the two sides

There is a stronger version of (1). Take both harmonic measure $\mu_+$ from a fixed interior point and harmonic measure $\mu_-$ in the exterior from infinity. Set $\nu=(\mu_++\mu_-)/2$. For $r\le D/32$,
$$
 M\le C_\Gamma+64\left(\sqrt{3+\log(2/\nu(E_1))}
             +\sqrt{3+\log(2/\nu(E_2))}\right). \tag{6}
$$
The constant is independent of $p,r,E_i$ for the fixed curve and chosen interior pole. Thus
$$
 \nu(E_1)\nu(E_2)\le 4\exp\left(6-\frac{(M-C_\Gamma)_+^2}{8192}\right).
$$

For each set separately choose a side whose harmonic measure of that set is at least its $\nu$ measure. Parametrize the exterior by a conformal map $G$ of the disk to the exterior on the Riemann sphere with a simple pole at zero. The density proof works on this side as well, since the image of the support of $\rho$ avoids infinity. The angular lift along a broken line in the exterior parameter disk may differ from the boundary reading by at most two turns. Indeed $z(G(z)-p)$ is continuous and nonvanishing on the closed disk except at the preimage of $p$, and hence admits a continuous argument there. The argument change of $z$ itself costs at most one turn along a two-segment path avoiding zero, and at most one along the comparison arc on the unit circle. Random broken lines miss zero almost surely.

When the chosen sides coincide, the two-segment path argument proves (6) with additive cost at most two. Otherwise fix a point $Y\in\Gamma$ with $|Y-p|\ge D/2$ and join the two chosen endpoints through $Y$ by one random broken line in each domain. The physical path is simple almost surely because the two open domains are disjoint and each piece meets the boundary only at its ends. The proof of (2) applies to the concatenation. Although the pieces may not be rectifiable near $Y$, an entire neighborhood of the joining time maps outside $|q-p|\le8r$ and belongs to a single marked excursion. Its net angular change is estimated by the same circular closure argument. The boundary arcs from the first end to $Y$ and from $Y$ to the second end can each be taken in the punctured boundary. Their changes in a common lift telescope, even if they overlap. The lift discrepancy is at most two turns from the one exterior leg.

The cost of the two occurrences of $Y$ in the potential bound is uniformly bounded. In either closed disk the preimage of $Y$ stays at a fixed positive parameter distance from the support of $\rho$, because $|Y-p|\ge D/2$ and the physical support has $|q-p|\le8r\le D/4$. This follows by compactness, or uniform continuity into the sphere. Cauchy–Schwarz and the uniform bound on $\|\rho\|_2$ now control $U$ at these two parameters by a constant depending only on the fixed maps. Averaging the remaining two potentials over the chosen sides proves (6).

Both harmonic measures are nonatomic and positive on every open arc. Parametrize $\Gamma$ by normalized cumulative $\nu$ measure around the curve and write $\omega_\nu$ for the modulus of this parametrization as above. Equation (6) proves (4) for this new parametrization up to the constant $C_\Gamma$ and omission of finitely many initial scales. In particular (5) with $\omega_\nu$ still suffices. This permits each small boundary arc to be measured from its better visible side.

## 6. A geometric consequence at the observed scale

If $N=b(p,r)>2$, let $q_1,q_2$ realize the two angular extremes. Starting at each of $p,q_1,q_2$ take the subarc up to first displacement $r/8$ in either direction. Denote these three compact arcs by $P,Q_1,Q_2$. Each has diameter at least $r/8$. They are disjoint. Indeed the two $Q_i$ have lifted angles within a quarter turn of their respective initial values about $p$, and their radii exclude $P$.

For **every** $p'\in P$ and $q_i'\in Q_i$ the two distances $|q_i'-p'|$ lie in $[3r/4,9r/4]$, and the absolute angular difference about $p'$ between $q_1',q_2'$ is at least $N-1/2$. To see this, use a continuous angular lift on $P\times(\Gamma\setminus P)$, a product of intervals. For each $i$ the ratio $(q_i'-p')/(q_i-p)$ stays in the disk of radius $1/4$ about 1. The change of the lifted angle of each chord therefore costs less than a quarter turn. This argument requires no control on the intervening boundary arc.

For $r\le D/32$, applying (6) to $Q_1,Q_2$ shows that **one and the same** arc of diameter at least $r/8$ has small harmonic measure from both sides. In fact
$$
 \min_{i=1,2}\max\{\mu_+(Q_i),\mu_-(Q_i)\}
 \le 4\exp\left(3-\frac{(N-1/2-C_\Gamma)_+^2}{16384}\right).
$$
This is a necessary geometric effect of the angular spread. It does not by itself force a square.

In particular a square-free Jordan curve would have $r_k^2 B_k>1/k^2$ infinitely often by [A15 §1](endpoint.md). Here $B_k$ is the supremum of $b(p,r_k)$ over centers, $r_k=D/2^k$. Choose $p$ with $N>1/(k^2r_k^2)$ at any such large index. The last bound gives a subarc $Q$ of diameter at least $r_k/8$ satisfying
$$
 \max(\mu_+(Q),\mu_-(Q))\le
 4\exp\left(3-\frac{1}{65536\,k^4 r_k^4}\right)
$$
since eventually $N-1/2-C_\Gamma>N/2$. We have no argument here excluding such subarcs on a square-free curve.
