# A positive measure of prescribed rectangle sides near zero

Status: Proof draft

## 1. Statement

For every Jordan curve there exists $s_0>0$ such that **every nonempty
open subinterval of $(0,s_0)$ contains a set of positive Lebesgue measure
of side lengths of genuine inscribed rectangles**. The prescribed side
may be either of the two lengths. On a positive measure subset of the
given interval the other length can be bounded below by a common
positive number.

This is the endpoint $k=0$ of [L272](sideoffset.md). Sending $k$ to
zero in that statement would allow the interval of validity to shrink.
Here the reference rotation is the half turn, which exchanges the
inputs. We use the generator at a positive level and prove that its
threshold drops strictly below one period for the perturbations needed.

A positive-area trace admits all sufficiently small rectangles by
translation continuity as in L272. Assume a null trace enclosing area
$\pi$ after normalization. Use the conventions of [L234](selector.md)
and [L235](attain.md), writing AI for Asano and Ike
[arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).

## 2. A reference at a half turn

Write $F$ for the product quantization and $R=\mathcal R_\pi$ for the
clockwise half turn. One has
$$
               RF\simeq F[1],\qquad T_\pi=[2] .
$$
See AI pp. 6 and 13–15. The product chart acts by the same change in
both factors, so commutes with the half turn. In the circle chart two
lifts of the reference product match only at integer multiples of $\pi$.
Consequently for
$$
                Q(t)=H^1\operatorname{Hom}(F,T_{-t} RF)
$$
all level maps within $(0,\pi]$ are isomorphisms by L234 §2, and the
same holds within $(\pi,2\pi]$. The former groups are
$H^0\operatorname{End}(F)=\mathbb F_2$ by evaluation at $\pi$.
The latter vanish by evaluation at $2\pi$ and the endomorphism
calculation of AI §3.

Fix $\ell=\pi/4$ and take the nonzero class $u\in Q(\ell)$. Its
threshold is exactly $\pi$. Use L234 (9)–(11) with target $\ell$
and levels $t\ge\ell+12p$, for $0<p<\pi/100$. This defines the
selector $c_\pi(E,K)$ in the same small ball about $(F,I)$ with
reference value $\pi$. To spell out the changes, comparison (10)
there is already for arbitrary target level. The witness at $\pi$
can be transported in both directions with room since
$\pi-3p>\ell+12p$. No assertion about its image at zero is needed.
All Lipschitz, order and spectral comparisons of L234 §§4–5 apply
at these levels.

The same change of final lowering applies in L235 (1). Finite rank
across gaps and attainment are unchanged by the target level. At a
smooth approximation the half turn is again a smooth graph action,
and the smooth product and transverse perturbation arguments of
L235 §1 apply. For ordered kernels the arrow $m$ of L235 (7)
preserves the padded comparison to $RF$ before the lowering to $\ell$.
Thus the common support assertion of L235 §4 applies as well.

## 3. A strict loss from the top level

Use the cutoff $\chi$ of L272, equal to one on a large ball containing
the products and invariant under rotations of the relative vector.
Let $K$ be the kernel of $-\delta\chi J$ with $\delta>0$ sufficiently
small, $J=|X-Z|^2/4$. Then
$$
                         c_\pi(F,K)<\pi .                        \tag{1}
$$
Indeed order gives the weak bound. At equality choose a witness at
$\pi$ by attainment. Since $K$ is ordered below the identity, L235
gives an arrow $m:KRF\to RF$ preserving the padded comparison.
Postcompose the witness with this arrow at its translated level.
The composite still lowers to $u$, so it is nonzero in $Q(\pi)$.
Under the identification of §2 this gives arrows
$$
                           F\longrightarrow KF\longrightarrow F
$$
with composite the identity. The reverse composite is a nonzero
idempotent and also the identity since $K$ is an equivalence and
$H^0\operatorname{End}(KF)=\mathbb F_2$. Thus $KF\simeq F$.

This is impossible spatially. Let $U$ be the product chart action
from the circle model $F_0$ to $F$ with plane product map $\Phi$.
Write $L=S^1\times S^1$ and $S$ for the spatial motion of $K$.
The proposed isomorphism gives $F_0\simeq U^{-1} K U F_0$. As in
[L236 §3](realdiam.md), approximate the chart and inverse by smooth
ones. By AI Proposition 2.3 the spatial projection of the normalized
positive microsupport on the right lies in $\Phi^{-1}S\Phi(L)$.
Indeed all approximating projections lie in the corresponding smooth
images, which converge on the compact torus. On the left the
projection is $L$. Hence $S^{-1}(\Gamma^2)\subset\Gamma^2$.
This uses only the upper bound in the smooth chart limit.

On the product, $S^{-1}$ rotates the difference by $\delta$ clockwise.
Fixing $Z\in\Gamma$ and varying $X\in\Gamma$, its first coordinate
traces a Jordan curve inside $\Gamma$ of diameter
$\cos(\delta/2)\operatorname{diam}\Gamma$. This is impossible since
no proper subset of a Jordan curve is a Jordan curve. This proves (1).

## 4. The side law

Use the following angle and radial perturbation after the half turn:
$$
 \beta_s(J)=
 \begin{cases}
  0 & 4J\le s^2,\\
  \pi-2\arcsin(s/(2\sqrt J)) & 4J>s^2 ,
 \end{cases}
 \quad h_s(J)=\int_0^J(\beta_s(u)-\pi)\,du,\quad s>0 .
$$
Write $Y_s(J)=\sqrt{\max(4J-s^2,0)}$. Off the identity region the
rectangle sides are $s$ and $Y_s(J)$. One has
$$
            \partial_s h_s=-Y_s,\qquad h_s-J h_s'=-sY_s/2 .     \tag{2}
$$
The formulas of L272 (3) extend by taking $k\downarrow0$ in the
integrand and in the integrated $s$ derivative, both uniformly on
compact positive $s$ intervals and bounded $J$ ranges. For the
derivative the explicit expression for $y$ there gives uniform
convergence up to the moving threshold. This proves (2) without
differentiating the singular endpoint under the integral sign.

Let $A(s)=c_\pi(F,K_{\chi h_s})$, defined by uniform smooth approximation.
The same convolution in $s$ as in L272 gives smooth laws converging
jointly in $C^1$ on compact positive $s$ intervals. Indeed near the
break one can use $s/(2\sqrt J)$ as integration variable for the
averaging of $\beta$, with fixed integration break at one. Near
$J=0$ the averaged Hamiltonian is linear.
Since $|h_s(J)|\le 2s\sqrt J$, a common small range of $s$ suffices
for §2, and $A$ is Lipschitz with $A(0)=\pi$.

For each fixed $s>0$ in that range,
$\chi h_s\le-\delta\chi J$ for some sufficiently small $\delta>0$.
Indeed $\pi-\beta_s$ has a positive lower bound on the bounded
$J$ range of the cutoff. Thus (1) gives $0<A(s)<\pi$.
Apply L272 §3. The strict margins for the ordered midpoint translations
come from $Y_s(J)>0$ on $4J>s^2$. At the lower end of the last
smoothed law the identity has zero increment and the common level is
strictly between zero and $\pi$, as required to exclude that region.
Hence $A$ is strictly decreasing on the positive interval.

Finally L272 §4 applies with (2). In the gap argument of L238 §5 take
all lower comparison levels above $\ell+12p$, possible by §2. The
ratios on the translation-line movie are averages of $Y_s(J)$.
Thus at any differentiability point $s>0$ with $-A'(s)>0$, the
curve admits an actual rectangle with sides $s,-A'(s)$. Strict
decrease and absolute continuity finish the proof of §1.

## 5. Most small sides can be paired with a nearly maximal one

For a null trace let $D=\operatorname{diam}\Gamma$. For every
$0<\epsilon<D$,
$$
 \lim_{r\downarrow0}\frac1r
 \left|\left\{s\in(0,r):\text{some rectangle has sides }
                        s,\ y>D-\epsilon\right\}\right|=1 .      \tag{3}
$$
Here the bars denote Lebesgue measure. This is a density statement
at zero. It allows arbitrarily small exceptional intervals for the
near-diameter requirement. The positive measure assertion in each
interval in §1 uses strict decrease separately. We also obtain
density one at zero for acute diagonal angles admitting rectangles
of diagonal length greater than $D-\epsilon$.

### The cost of a negative bump

Let $\Phi_n$ be the smooth product charts converging with inverses
to $\Phi$ as in L236 §3, and $E_n$ their smooth product objects
translated for convergence to $F$. Choose a smooth nonnegative
model function $V$ supported in a small neighborhood of a prescribed
point of the model torus. Use a base bump of height one on a disk,
strictly decreasing away from its center to zero and flat at its
boundary, extended independently of the radial momenta near the torus
and cut off farther away, as in [L255 §2](diskcompare.md). Write
$V_n=V\circ\Phi_n^{-1}$. For every sufficiently small $t>0$,
$$
                 c_\pi(E_n,K_{-tV_n})=\pi-t                     \tag{4}
$$
for late $n$. The smallness needed for $t$ depends on the model
function and the fixed kernel ball, independently of chart derivatives.

First take $E_n$ itself as the reference of §2 with the same $p,\ell$.
Its common translation cancels. The self-pair of $E_n$ and its changed
image has only levels $0,-t$ modulo $\pi$. Indeed in the smooth chart
the shear of the radial momenta stays in the plateau of the extension
for small $t$. Matches occur only at stationary points with those
increments. Conjugation cancels the contact changes of the chart at
stationary points. The half turn just contributes the degree shift.
The selector is between $\pi-t$ and $\pi$ by signed comparison and
has to be one of these values by spectrality. The upper endpoint is
impossible by the split epimorphism argument of §3 with this reference,
since the shear moves part of the torus off itself.

For clarity, this also proves (4) with the original reference.
The spectral alternatives in the fixed neighborhood of $\pi$ are
the same by the smooth spatial calculation. If there were a fixed-reference
witness above $\pi-t$ at a level close to $\pi$, compare first from
$(E_n,K_{-tV_n})$ to $(E_n,I)$ by the kernel leg of cost $e<p$ of
the chosen comparison. Its image must be nonzero at the lowered level,
since the remaining padded comparison to the original $u$ factors
through it by L234 (7)–(10). Pad the kernel leg to $4p$, pad the two
identity legs, and lower to $\ell$. The image is still nonzero, since
the intermediate unpadded level must be at most $\pi$ by §2, and
all the level maps within $(0,\pi]$ for this self-pair are isomorphisms.
This makes the same witness a witness above $\pi-t$ for the reference
$E_n$, a contradiction. The constants in §2 work for all these
references since their threshold and endomorphism calculations are
identical. This proves (4).

### The first-order term

The key asymptotic is
$$
                       \pi-A(s)=Ds+o(s).                        \tag{5}
$$
The upper bound $\pi-A(s)\le Ds$ follows by integrating §4, since
every positive reading is an actual side length. For the lower bound
fix $0<\eta<D$. Pick the center of the bump at the inverse chart
image of a pair at distance $D$. Take the support so small that on
its image under $\Phi_n$ one has $\chi=1$ and $2\sqrt J>D-\eta/2$
for all sufficiently large $n$. This uses only uniform convergence of
the charts on the fixed compact support. By (2),
$$
                -h_s(J)=\int_0^s\sqrt{(4J-u^2)_+}\,du .
$$
Thus for all sufficiently small $s>0$,
$$
                       \chi h_s\le -(D-\eta)s V_n .
$$
Apply order and (4) on $E_n$ at this fixed $s$, then let $n\to\infty$.
This gives $A(s)\le\pi-(D-\eta)s$ and proves (5).
Now $\int_0^r(D+A'(s))\,ds=o(r)$ with nonnegative integrand.
The measure of the set where $-A'\le D-\epsilon$ is $o(r)$ by
division by $\epsilon$. This proves (3). Measurability of the stated
set follows by compact exhaustion with positive lower bounds on
the short side and on $y-(D-\epsilon)$.

### The angle version

Use $-\delta\chi J$ itself and denote its selector by $C(\delta)$.
By (1), $0<C(\delta)<\pi$ for all sufficiently small positive $\delta$.
The signed comparison makes it nonincreasing. The one-parameter
argument of §4 now reads $-C'(\delta)=J$ at differentiability points
with a positive reading. Indeed the covector ratio is $J$ itself,
the physical map rotates by $\pi-\delta$, and for $J>0$ this is a
genuine rectangle of acute diagonal angle $\delta$. In particular
$-C'\le D^2/4$ almost everywhere. The same bump proof with support
where $J>D^2/4-\eta$ gives
$$
                    \pi-C(\delta)=(D^2/4)\delta+o(\delta).
$$
Integrating the deficit gives the asserted angle density. This
argument is global. It does not require a strict distance maximum
on a product of short subarcs as in [L258](peakreturn.md).

Neither density statement gives control at an angle or a side length
bounded away from zero. In particular the rectangles in (3) can be
very thin.
