# L196 · The quarter-power endpoint for both harmonic clocks in L41

Status: Proof draft

Depends on: L41, L58, L195

## Statement

For the map $f$ of L195, use the conformal boundary parametrization $\gamma(t)=f(e^{2\pi i t})$ based at $f(0)$. Let $\omega(h)$ be the maximum of $|\gamma(s)-\gamma(t)|$ for shorter circular parameter distance at most $h$ turns. Then
$$
 \lim_{h\downarrow0}(\log(1/h))^{1/4}\omega(h)=2.
$$
The curve fails Liouville regularity. Consequently the exponent $a>1/4$ in L41's sufficient logarithmic power bound for this regularity cannot be relaxed to $a=1/4$ for either this parametrization or the parametrization by the average of interior harmonic measure at $f(0)$ and exterior harmonic measure at infinity.

## Argument

Write $L=\log(1/h)$. Within source distance $h(L+2\pi)$ of the tip the image radius is at most $(1+o(1))L^{-1/4}$. Pairs farther away than $hL$ at both ends have image displacement $O(1/L)$ by the derivative bound along their chord. On the same boundary arm two parameters $\sqrt{4+L}$ and $\sqrt{4+L}+2\pi$ give asymptotically opposite images within $h$ turns, attaining the constant.

For the averaged clock $\nu$, every arc of mass at most $h$ has interior mass at most $2h$, so $\omega_\nu(h)\le\omega(2h)$. This suffices for the same endpoint upper bound.

The boundary has area zero. One radius maps to $t^{-1/2}e^{-it/2}$, with signed integral of $y\,dx$ equal to $(\log 2)/4$ on every interval $[T,2T]$ with $T=2\pi n$. These segments violate the radial criterion of L58.

## Scope

The exact constant 2 is for the interior clock. The obstruction concerns Liouville regularity. The curve has squares, and necessity of the integral condition in L41 remains a separate question.

[Full argument and relation to L33](../../experiments/square-peg/conformal/crowded/quartermodulus.md) · [Regression tests](../../experiments/square-peg/conformal/crowded/test_crowded.py)
