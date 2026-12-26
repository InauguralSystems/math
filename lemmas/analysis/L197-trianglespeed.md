# L197 · Triangle speed and radial motion

Status: Proof draft

Depends on: L143

## Statement

Let $f$ be conformal from the unit disk to a Jordan domain. Fix an offset $a$, vary $b$ in radians, and keep $0,a,b$ distinct modulo $2\pi$. Put
$$
 \Delta=f(e^{ia}z)-f(z),\qquad
 \Phi_b(z)=\frac{f(e^{ib}z)-f(z)}{\Delta}.
$$
On any differentiable branch $0<|z(b)|<1$ of $\Phi_b(z(b))=c$ for $c=i$ or $1+i$,
$$
 \boxed{\frac{2|z'(b)|}{1-|z(b)|^2}\ \ge\
 \frac{4\pi^2}{\Gamma(1/4)^4}
 \frac{|z(b)f'(e^{ib}z(b))|}{|\Delta|}.}
$$
The left side uses the disk metric of curvature $-1$. The numerator on the right is the third vertex's speed with the starting point held fixed. The constant is about $0.22847329$. No optimality is asserted for these branches.

## Argument

As in [L143](L143-thirdtime.md), the shape is holomorphic after filling its removable value at zero. It omits zero and one by injectivity, including at the center by the distinct offsets. Set $g=\Phi_b$ for target $i$ and $g=1-\Phi_b$ for $1+i$. Then $|g|=1$ at the chosen point. Landau's estimate gives
$$
 (1-|z|^2)|\partial_z g|
 \le 2|g|\,\bigl(|\log |g||+K\bigr),\qquad K=\Gamma(1/4)^4/(4\pi^2).
$$
For fixed $z$, $|\partial_b\Phi_b|=|zf'(e^{ib}z)|/|\Delta|$. Differentiating the constant shape along the branch gives $|\partial_z g|\,|z'|=|\partial_b\Phi_b|$, proving the estimate. This calculation does not assume every triangle root continues differentiably.

## A square moving tangentially

Even a branch of squares can have zero radial speed. Take $f(w)=w/(1-w/2)$, $a=\pi$, $v=e^{ib}$ and target $1+i$. Direct substitution gives
$$
 \Phi_b(z)=\frac{(1-v)(1+z/2)}{2(1-vz/2)},\qquad
 z(b)=\frac{2(v+1+2i)}{1+(1+2i)v}.
$$
Choose $b_*\in(\pi,2\pi)$ with $v_*=(-1-2\sqrt2\,i)/3$. Then
$$
 z(b_*)=2(\sqrt2-1)i,\qquad z'(b_*)=3(\sqrt2-1).
$$
The branch stays in the punctured disk locally. At this point $\operatorname{Re}(\bar z z')=0$, hence $d|z|/db=0$, while the right side of the speed inequality is positive. In fact
$$
 \frac{d|z|^2}{db}=
 \frac{16(1+3\cos b)}{(3+\cos b-2\sin b)^2}
$$
changes sign there. No positive constant can bound the absolute radial speed below by the same ratio of vertex speed to side.

Every source circle of radius $r$ maps to a circle of radius $r/(1-r^2/4)$. Three vertices of a right isosceles triangle determine its circumcircle, so the fourth corner is on this same level. Its square has side $\sqrt2\,r/(1-r^2/4)$, stationary at $b_*$ and equal there to $\sqrt2$. A lower bound on speed in the disk alone cannot force outward progress or a positive limiting side.

## Source and checks

David Minda, [Inequalities for the hyperbolic metric and applications to geometric function theory](https://www.researchgate.net/profile/C-Minda/publication/226437747_Inequalities_for_the_hyperbolic_metric_and_applications_to_geometric_function_theory/links/5418295c0cf25ebee98809f8/Inequalities-for-the-hyperbolic-metric-and-applications-to-geometric-function-theory.pdf), §4, Theorem 4 and its Landau corollary. The derivative form above fixes the factor of two explicitly.

[Regression tests](../../experiments/square-peg/conformal/test_controls.py) · [Independent algebra](../../experiments/square-peg/conformal/check_square_size.py) · [Conformal clock study](../../experiments/square-peg/conformal/README.md)
