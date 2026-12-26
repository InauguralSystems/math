# The quarter-power endpoint for both harmonic clocks in L41

Status: Proof draft

[L196](../../../../lemmas/analysis/L196-quartermodulus.md) · [Crowded spiral](README.md) · [L41](../../../../lemmas/analysis/L41-harmonic-measure.md) · [L58](../../../../lemmas/analysis/L58-geodesics.md)

## 1. Exact modulus on this curve

Use the Jordan map of [L195 §1](README.md) with $W=4-\operatorname{Log}(1-z)$,
$$
 f(z)=W^{-1/4}\exp(-i\sqrt W/2),\qquad f(1)=0.
$$
The clock at $f(0)$ is $\gamma(t)=f(e^{2\pi i t})$. Let $\omega(h)$ be the maximum of $|\gamma(t)-\gamma(s)|$ over shorter circular distances at most $h$ turns. In the original physical scale and with natural logarithms,
$$
 \boxed{\lim_{h\downarrow0} \big(\log(1/h)\big)^{1/4}\omega(h)=2.}
$$
This constant uses the stated normalization of $f$. Multiplying all physical lengths by a factor multiplies the limit by the same factor.

**Upper bound.** Put $L=\log(1/h)$ and take two source marks $z_1,z_2$ on the unit circle at distance at most $h$ turns. Their chord has length at most $2\pi h$. If either is at distance at most $hL$ from $1$, both lie within $h(L+2\pi)$ of $1$. For either mark other than the tip,
$$
 x=\Re W\ge X=4+L-\log(L+2\pi),\qquad |\Im W|\le\pi/2.
$$
Since $\Re\sqrt W\ge\sqrt{x}$ and $|\Im\sqrt W|\le\pi/(4\sqrt{x})$, each image has modulus at most
$$
 X^{-1/4}\exp\left(\frac{\pi}{8\sqrt X}\right)
   =(1+o(1))L^{-1/4}.
$$
The tip satisfies the same estimate. The difference costs at most twice this bound.

If both marks are farther from $1$ than $hL$, their straight chord stays at least $h(L-2\pi)$ from $1$. Everywhere in the closed disk away from the tip, $\Re W\ge4-\log 2$, and
$$
 f'(z)=\frac{f(z)}{1-z}\left(-\frac1{4W}-\frac{i}{4\sqrt W}\right).
$$
The expression multiplying $(1-z)^{-1}$ is bounded by an absolute constant $C$. Integrating along the chord bounds the image distance by $2\pi C/(L-2\pi)=o(L^{-1/4})$. These estimates are uniform.

**Lower bound.** On the positive source arm use
$$
 y(t)=\arccos(e^{4-t^2}/2),\qquad
 z(t)=1-e^{4-t^2}e^{-iy(t)},\qquad
 W(z(t))=t^2+i y(t).
$$
Here $t$ is an arm parameter, distinct from the clock in turns. For $T=\sqrt{4+L}$ take $z(T)$ and $z(T+2\pi)$. The first is at chord distance $h$ from $1$ and the second is even closer on that arm. Both belong to the first $\arcsin(h/2)/\pi<h$ turns for small $h$.

As $t\to\infty$, boundedness of $y(t)$ gives
$$
 f(z(t))=t^{-1/2} e^{-it/2}\big(1+O(t^{-1})\big).
$$
The shift $2\pi$ reverses the leading phase while $(T+2\pi)^{-1/2}/T^{-1/2}\to1$. The image distance is $(2+o(1))T^{-1/2}=(2+o(1))L^{-1/4}$, as required. Using the tip as the second mark would give only half the limiting constant.

## 2. The signed radial obstruction

The boundary has planar area zero. Away from the tip it is a countable union of smooth compact subarcs, and the remaining singleton has area zero. The map is conformal and the domain is bounded and Jordan by L195, so the hypotheses of the signed radial criterion in L58 hold.

On the radius toward $1$ use the real parameter $z=1-e^{4-t^2}$ for $t\ge2$. The physical point is exactly
$$
 X+iY=t^{-1/2}e^{-it/2}.
$$
The polar identity $Y\,dX=\frac12d(XY)-\frac12|f|^2\,d\arg f$ gives
$$
 \int_T^{2T}Y\,dX
   =\frac12[XY]_T^{2T}+\frac14\log 2
   =\frac14\log 2\qquad (T=2\pi n,\ n\ge1).
$$
Both endpoint values of $Y$ are zero. The corresponding source intervals lie strictly inside the disk with left endpoints tending to $1$. Their integrals never tend to zero, even along this single radius. By L58 the curve fails Liouville regularity. The direct boundary primitive argument in [§2 of the spiral note](README.md) also gives this failure independently of L58.

## 3. Precise scope of sharpness

The L41 integral has integrand
$$
 \frac{\omega(e^{-t})^2}{\sqrt{t}}\sim\frac4t.
$$
Thus L41 does not apply here. For the **interior harmonic clock** the sufficient power hypothesis $O((\log(1/h))^{-a})$ with $a>1/4$ cannot be extended to $a=1/4$ if it is to imply Liouville regularity.

**The averaged clock.** Let $\mu$ be the interior harmonic measure at $f(0)$, let $\mu_{\rm ext}$ be exterior harmonic measure from infinity and put $\nu=(\mu+\mu_{\rm ext})/2$ as in [L41 §5](../../lab/notes/modulus.md). If two marks are within $h$ in the $\nu$ clock, one of their joining arcs $I$ has $\nu(I)\le h$. On that same arc $\mu(I)\le2\nu(I)\le2h$. The shorter arc for $\mu$ can only cost less. Thus
$$
 \omega_\nu(h)\le\omega_\mu(2h)
 \le (2+o(1))(\log(1/h))^{-1/4}.
$$
The failure of regularity is a property of the curve. This upper bound alone rules out the endpoint implication for the averaged clock as well. The exact limiting constant 2 was proved for the interior clock only. No necessity result for L41's integral condition follows.

The example has inscribed squares. For an independent connection with [L33](../../../../lemmas/analysis/L33-radial-growth.md), on either boundary arm the expansions in L195 §2 give
$$
 \frac{d}{dt}\log |f(z(t))|=-\frac1{2t}+O(t^{-2}),\qquad
 u=|f(z(t))|^2\sim t^{-1},\qquad
 \frac{\arg f(z(t))}{2\pi}\sim-\frac1{4\pi u}.
$$
Each sufficiently short terminal arm meets each smaller centered circle exactly once. Its angular lift grows faster than the bound for a square-free radial arm in L33, after rescaling the outer radius to one. Within that proof draft even each such terminal arm must contain a square. The P1 interval check in L195 gives a separate boundary witness. Failure of Liouville regularity here supplies no counterexample to square or rectangle existence.
