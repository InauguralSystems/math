# A37 · A boundary distance test in harmonic measure

Status: Proof draft

[A35](geodesics.md) characterizes regularity by signed integrals along conformal radii. Here they are replaced by a scalar function of the boundary alone. The comparison pairs points at the same angular distance on either side in the parametrization by harmonic measure. They may be at very different Euclidean distances from the middle point.

## 1. Statement

Let $F$ be a conformal bijection of the unit disk onto a bounded Jordan domain $\Omega$, extended to the closed disk by Carathéodory's theorem. Put $\gamma(\theta)=F(e^{i\theta})$ and
$$
 D_\theta(t)=|\gamma(\theta-t)-\gamma(\theta)|^2-
             |\gamma(\theta+t)-\gamma(\theta)|^2 .
$$
Assume the boundary has planar area zero. Then the following are equivalent.

1. The Jordan curve is Liouville regular.
2. For one $p\in\mathbb C$, the harmonic extension to the disk of $|\gamma-p|^2$ has a harmonic conjugate extending continuously to the closed disk.
3. The signed integrals satisfy
$$
 \lim_{\delta\downarrow0}
 \sup_{\theta,\ 0<h<H\le\delta}
 \left|\int_h^H D_\theta(t)\,\frac{dt}{t}\right|=0 . \tag{1}
$$

In 2 one may equivalently require **every** $p$. Indeed changing $p$ adds a constant and a real linear combination of the components of $F$, whose conjugates are continuous on the closed disk. Condition 2 says that the circular Hilbert transform of the squared distance has a continuous representative. Any choice of conformal map works. The equivalence between 2 and 3, and sufficiency for regularity, also hold without the null trace assumption.

Consequently a square-free curve would have points $\theta_j\to\theta_*$ modulo a turn and angular scales $0<h_j<H_j\to0$ for which the absolute integral in (1) exceeds some fixed positive constant. One can take a common sign after passing to a subsequence. Since $\sup_{\theta,|t|\le H_j}|D_\theta(t)|\to0$, one must have $H_j/h_j\to\infty$. There is no conclusion that the centers can be fixed.

## 2. From signed area to a conjugate harmonic function

Take $p=F(0)$, write $G=F-p=\sum_{n\ge1} a_n z^n$, and let
$$
 E=\sum_{n\ge1} n|a_n|^2=|\Omega|/\pi<\infty .
$$
This is the area integral of $|F'|^2$ divided by $\pi$, by integration on concentric disks and monotone convergence. For $0\le r<1$ put
$$
 T(r,\theta)=\tfrac12\int_0^r
 \operatorname{Im}\big(\overline{G(ve^{i\theta})}
              \,\partial_v G(ve^{i\theta})\big)\,dv .
$$
This is precisely the integral of the centered form in A35. Let $V$ be the harmonic conjugate in condition 2, with value zero at the origin and sign chosen so that the harmonic extension plus $iV$ is holomorphic. Put $b_{mn}(\theta)=\operatorname{Im}(\bar a_m a_n e^{i(n-m)\theta})$. Then
$$
\begin{aligned}
 T(r,\theta)&=\frac12\sum_{m<n}
           \frac{n-m}{m+n}\,r^{m+n} b_{mn}(\theta),\\
 V(r,\theta)&=2\sum_{m<n} r^{n-m} b_{mn}(\theta).
\end{aligned} \tag{2}
$$
The first identity follows by integrating the series on a compact subdisk and pairing the two orders. For the second, the positive Fourier coefficient at $k$ of $|G|^2$ on the unit circle is $\sum_{m\ge1}\bar a_m a_{m+k}$ by Parseval. The inner sum is absolutely convergent by Cauchy–Schwarz, uniformly bounded in $k$ in absolute sum, so the series with $r^k$ converges absolutely. The imaginary part of twice the positive-frequency power series gives $V$.

**Claim.** The difference $V-4T$ extends continuously to the closed disk. On the boundary it equals the absolutely convergent series
$$
 4\sum_{m<n}\frac{m}{m+n} b_{mn}(\theta). \tag{3}
$$

Indeed subtract in (2). The terms with weight $4r^{m+n}m/(m+n)$ extend uniformly by absolute summability. With $u_n=|a_n|$ one has
$$
 2\sum_{m<n}\frac{m}{m+n}u_m u_n
 \le \sum_{m<n} \big((m/n)^2u_m^2+u_n^2\big)\le2E
$$
since $\sum_{n>m}n^{-2}\le1/m$. The rest is bounded in absolute value by twice
$$
 \sum_{m<n} K_{mn}(r) u_m u_n,\qquad
 K_{mn}(r)=r^{n-m}(1-r^{2m}).
$$
This sum tends to zero. Its row sums are at most $2m$ and column sums at most $2n$, since $1-r^{2m}\le2m(1-r)$ and the geometric weights sum to at most $1/(1-r)$. On $n>N$, Cauchy–Schwarz with weights $K_{mn}$ therefore gives a bound
$$
 2\sqrt{E\sum_{n>N} n u_n^2}
$$
independent of $r$. The remaining finite sum tends to zero term by term. This proves the claim. A35 now gives the equivalence of 1 and 2. This step does not require absolute convergence of either series in (2) at the boundary.

## 3. Removing the interior parameter

For a real continuous function $u$ on the circle the conjugate Poisson integral at $re^{i\theta}$ is
$$
 \frac1{2\pi}\int_0^\pi
  (u(\theta-t)-u(\theta+t))\,Q_r(t)\,dt,\qquad
 Q_r(t)=\frac{2r\sin t}{(1-r)^2+2r(1-\cos t)}.
$$
The formula follows by summing the sine series of the kernel. For $r\ge1/2$ and $h=1-r$, replacing $Q_r$ by $\mathbf1_{t\ge h}\cot(t/2)$ costs $o(1)$ uniformly in $\theta$ as $h\to0$. Indeed on $0<t<h$ the kernel is bounded by $2t/h^2$. On $h\le t\le\pi$ the difference in absolute value is
$$
 \cot(t/2)\,\frac{h^2}{h^2+2r(1-\cos t)}\le C h^2/t^3 .
$$
These bounds have uniformly bounded integrals and vanishing mass on every interval away from zero. Apply uniform continuity to the difference of the two values of $u$.

Hence continuous extension of the harmonic conjugate is equivalent to uniform convergence of the truncated integrals, or to their uniform Cauchy condition near zero. One may replace $\cot(t/2)$ by $2/t$ there, since the difference is $O(t)$. Apply this to $u=|\gamma-p|^2$. In its two-point difference replace the base point $p$ by $\gamma(\theta)$. The change is a linear combination of the two component differences of $\gamma$ with uniformly bounded coefficients depending on $\theta$. Each such component already satisfies the uniform Cauchy condition, since it has a continuous conjugate given by the other component up to sign and constant. This gives precisely (1).

## 4. A test using only Taylor polynomials

Let $G_N=\sum_{n=1}^N a_n z^n$ and let $T_N(\theta)$ be the signed radial integral $T(1,\theta)$ computed with $G_N$. Then **uniform convergence of $T_N$ on the circle is equivalent to condition 2**. There is no assumption that the truncated polynomials are univalent.

Write $V_N$ for the conjugate trigonometric polynomial of $|G_N|^2$ on the boundary, with mean zero. By the absolute convergence in (3), $V_N-4T_N$ converges uniformly. If $T_N$ converges uniformly, so does $V_N$. Its limit has Poisson extension $V$, since $G_N\to G$ in boundary $L^2$, hence $|G_N|^2\to |G|^2$ in $L^1$, and the conjugate Poisson kernel is bounded at every fixed interior radius. This gives condition 2.

Conversely suppose $V$ is continuous up to the boundary. Its Dirichlet energy is finite. Indeed $|G|^2$ on the disk has finite energy since $G$ is bounded and has finite energy. Its harmonic replacement with the same boundary values has no larger energy, and the harmonic conjugate has equal energy. To see the replacement inequality directly, first work with $|G(\rho z)|^2$, $\rho<1$, and subtract the harmonic replacement. The cross term in the Dirichlet integral vanishes by integration by parts. Let $\rho\uparrow1$, using convergence of the harmonic extensions with their derivatives on compact subdisks. Thus, writing $v_k$ for the boundary Fourier coefficients of $V$, we have $\sum |k|\,|v_k|^2<\infty$ by orthogonality.

The ordinary symmetric Fourier sums $S_NV$ now converge uniformly. Indeed the Fejér means with weights $1-|k|/(N+1)$ for $|k|\le N$ converge uniformly by continuity. The difference from $S_NV$ tends uniformly to zero by Cauchy–Schwarz. For $M<|k|\le N$ its absolute value is bounded by
$$
 \left(\sum_{|k|>M}|k|\,|v_k|^2\right)^{1/2}
 \left(\sum_{|k|\le N}\frac{|k|}{(N+1)^2}\right)^{1/2},
$$
and the finitely many remaining terms tend to zero.

Finally put $E_{>N}=\sum_{n>N}n u_n^2$. From the frequency formula of §2,
$$
 \|S_NV-V_N\|_\infty
 \le 2\sum_{\substack{m<n,\ n>N\\ n-m\le N}}u_m u_n
 \le 2(1+\sqrt2)\sqrt{E E_{>N}}. \tag{4}
$$
For $m\le N/2$, sum over $N<n\le N+m$ first, at cost at most $\sqrt{m/N}\sqrt{E_{>N}}$ per $m$ before multiplication by $u_m$. Summing by Cauchy–Schwarz gives at most $\sqrt{E E_{>N}}$. For $m>N/2$ there are at most $N$ occurrences of each index in each role. Cauchy–Schwarz over pairs bounds the sum by $\sqrt{2E E_{>N}}$. This proves (4), giving uniform convergence of $V_N$ and hence of $T_N$.

## Scope

For example a uniform modulus $\omega$ of $\gamma$ with $\int_0^1\omega(t)^2\,dt/t<\infty$ suffices by absolute bounds. The signed criterion retains cancellations in (1) both between the two sides and between scales. The quite different [angular estimate in A18](modulus.md) can give stronger sufficient conditions than this simple absolute estimate. The proof leaves open whether a failure of (1) itself forces a square.

[Exact coefficient calculations](../CONJUGATE.md)
