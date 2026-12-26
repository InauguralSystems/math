# Prescribing a difference between the sides of a rectangle

Status: Proof draft

## 1. Statement

Let $\Gamma$ be **any Jordan curve**, with no length or square exclusion
hypothesis. Fix $k>0$. Label the two side lengths of an inscribed rectangle
$x,y$, allowing either order. Then for some $s_0>0$,

**in every nonempty open subinterval of $(0,s_0)$ a set of positive
Lebesgue measure of values $s$ occur as**
$$
                          x-ky=s,\qquad x,y>0 .                  \tag{1}
$$
On a positive measure subset one can require $y$ bounded below by a
positive number depending on the interval. Interchanging the sides and
using $1/k$ gives the corresponding assertion for negative values.
For $k=1$ this prescribes the difference between longer and shorter
sides. It leaves out the square value $s=0$.

The proof gives a real Lipschitz function $A(s)$ strictly decreasing on
$(0,s_0)$ in the null-trace case. At every point of differentiability
with $-A'(s)>0$ the side lengths on the original curve can be taken to be
$$
                   y=-A'(s),\qquad x=s+ky.                      \tag{2}
$$
In particular the scalar selection gives a side length directly.
There is no uniform positive lower bound in this argument as $s\to0$.
If $k=1$ and the curve has no square, every such $y$ tends to zero by
compactness.

For a trace of positive area every sufficiently small pair $x,y>0$
works. Indeed intersect four translates of the trace by the negatives
of the four vertices of one small rectangle. Translation continuity
in $L^1$ leaves positive area in their intersection. Henceforth take
the trace null and normalize the enclosed area to $\pi$. Under dilation
by $d$, both $s$ and $y$ multiply by $d$ and action by $d^2$.

## 2. A rotation law

Use the notation of [L234](selector.md) at the fixed clockwise angle
$\Theta=2\arctan(1/k)\in(0,\pi)$. Its reference level belongs to
$(0,\pi)$ by Asano–Ike [Lemma 4.9](https://arxiv.org/pdf/2412.21057v5).
Use $X=m+v,Z=m-v$, $J=|v|^2$, and output $W,Y=m\pm e^{-i\beta}v$.
For $0\le\beta\le\Theta$ put
$$
                x=2\sqrt J\cos(\beta/2),\qquad
                y=2\sqrt J\sin(\beta/2).
$$
These are $|X-Y|,|X-W|$. Let $b=\sqrt{1+k^2}$. For $s>0$ use the angle
$$
 \beta_s(J)=
 \begin{cases}
 0 & (4J\le s^2),\\
 \Theta-2\arcsin\big(s/(2b\sqrt J)\big)&(4J>s^2).
 \end{cases}
$$
It is continuous across the threshold since $\sin(\Theta/2)=1/b$.
On the second part $x-ky=2b\sqrt J\sin((\Theta-\beta_s)/2)=s$.
After the reference rotation use the Hamiltonian
$$
 h_s(J)=\int_0^J(\beta_s(u)-\Theta)\,du .
$$
Its flow adds angle $h_s'(J)$ clockwise. Make the same fixed large
spatial cutoff as in [L236 §2](realdiam.md), a smooth function $\chi$
of total squared norm equal to one with ample room on the working ball.
Below the threshold the combined map is the identity with zero
symmetric contact increment.

Write $y_s(J)$ for the shorter-angle chord $|X-W|$ at this law, which
can be the longer side when $k<1$. Two identities will be useful:
$$
 \partial_s h_s(J)=-y_s(J),\qquad
 h_s(J)-J h_s'(J)=-s y_s(J)/2 .                                 \tag{3}
$$
Both sides vanish on the lower part. On the upper part, differentiation
in the integral gives
$$
 \partial_s h_s(J)=
 -\int_{s^2/4}^{J}\frac{2\,du}{\sqrt{4b^2u-s^2}}
 =-\frac{\sqrt{4b^2J-s^2}-ks}{b^2}=-y_s(J).
$$
The last equality follows by solving $(s+ky)^2+y^2=4J$. There is no
boundary term because the integrands agree there. The second identity
is Euler's formula for $h_{ds}(d^2J)=d^2 h_s(J)$. In particular $h_s$
is $C^1$ jointly for $s>0$, smooth off the threshold. With $h_0=0$
the functions are uniformly Lipschitz in $s$ on the cutoff support.

Use the kernel of $\chi h_s$ after the reference rotation as in
L234 and write $A(s)$ for the first selector there. One can define
this entirely by uniform approximation of Hamiltonians. On compact
positive $s$ intervals use joint smooth $C^1$ approximation, for
example convolution in $s$ with a smooth probability density of
shrinking support. This is smooth also in $J$ because the moving
break $s=2\sqrt J$ is smooth away from $J=0$ and the function is
linear in $J$ near zero there. The cutoff is applied after smoothing.
Take $s_0$ so small that all kernels are in the L234 ball with room
to spare and all levels stay strictly between zero and $\pi$.
Signed comparison gives a nonincreasing Lipschitz $A$ with
$A(0)=a(\Theta,\Gamma)$. The fixed-angle statements of L234 and
[L235](attain.md) use only the positive reference level, the continued
class and the same product chart. No comparison with the complementary
angle is needed.

## 3. Ruling out a constant interval

Suppose $A(l)=A(u)$ with $0<l<u<s_0$. Pick three distinct positions
strictly between these ends. Average $h_s$ near each by smooth positive
densities of integral one on disjoint small intervals ordered from
left to right. Denote the smoothed radial Hamiltonians by
$H_1,H_2,H_3$ in this order, with cutoff still to be applied. Thus
$h_l\ge H_1\ge H_2\ge H_3\ge h_u$.

Let $a_3$ be the left endpoint of the third averaging interval and
choose $d$ strictly between the right endpoint of the second and
$a_3$. On $J\ge d^2/4$ both differences $H_1-H_2$ and $H_2-H_3$
are strictly positive by (3), including where the third law still
gives the identity. On the compact working range of $J$ up to the
end of the cutoff they have a common positive lower bound. Take
$0\le\psi(J)\le1$ smooth, vanishing for $J\le d^2/4$ and one on a
neighborhood of $J\ge a_3^2/4$.

Insert between $\chi H_1$ and $\chi H_3$ the ordered family
$$
 \chi\big[H_2(J)+\epsilon\psi(J)(Mt+L_t(m))\big],
                    \qquad 0\le t\le1,                         \tag{4}
$$
where $L_t$ is linear on the midpoint plane and generates translation
by $e^{2\pi i t}$ in unit time for its doubled symplectic form.
In the convention of L234 §5 one can take
$L_t(m)=2\det(e^{2\pi i t},m)$. Take $M>\sup|\partial_t L_t|$ on
the cutoff support, then $\epsilon>0$ sufficiently small for the two
strict margins and the kernel bounds. The parameter $t$ indexes
autonomous Hamiltonians. It is held fixed during the unit flow.
Every member has the same selector by order. The family together with
the first and third smooth laws is totally ordered.

By L235 §4 in the inverse product area chart there is a **common output**
of all these matches. We give the details needed for this use of the
chart. Write $\Phi=\phi\times\phi$ for the area chart from the unit
circle product to $\Gamma^2$. As in L236 §3, approximate the chart and
its inverse uniformly by smooth area charts and their inverses, using
their product actions. For any one smooth combined physical motion
$S$, the limiting spatial projections in this chart come from
$\Phi^{-1} S\Phi$ on the model torus. They are in a common compact set.
The positive microsupport bound under interleaving limits used in
L236 gives this inclusion separately for each motion. Hence a common
model output in the normalized supports supplied by L235 gives one
physical pair $o\in\Gamma^2$ with $S^{-1}o\in\Gamma^2$ for **every**
motion. For the third law its $J$ must be at least $a_3^2/4$. Indeed
strictly below, the physical motion is the identity with zero increment
on a neighborhood. The approximating forward and inverse chart lifts
there cancel exactly, leaving the circle lift unshifted. That lift
cannot meet itself at the common level in $(0,\pi)$.

Now invert (4) at this one output. The inverse stays on the plateau of
$\psi$ since $J$ is preserved, and inside the large ball since its
midpoint moves by at most $\epsilon$. Its input half-difference is fixed
independently of $t$. Its input midpoint is the output midpoint minus
$\epsilon e^{2\pi i t}$. Thus even the first input alone traces an entire
circle of radius $\epsilon$ on $\Gamma$. A Jordan curve containing a
circle equals that circle, since no proper compact connected subset of a
topological circle is a circle. Choose $\epsilon<1/2$, contradicting area
normalization. This proves strict decrease. The midpoint motion avoids
any assumption about primitives at the inputs on the rough curve.

## 4. Reading the side from the derivative

On any fixed smooth regular approximation of area $\pi$ sufficiently
close as a traversal, the selector at a fixed $s>0$ is attained at a
genuine rectangle satisfying (1), with
$$
       A_n(s)\equiv -B_n-s y/2\pmod\pi,\qquad
       B_n=f_n(W)+f_n(Y)-f_n(X)-f_n(Z).                          \tag{5}
$$
Here $df_n=(x_1\,dx_2-x_2\,dx_1)/2$ on the curve. Indeed use the
smooth Hamiltonians of §2 and L234 (13), passing to a subsequence of
the four clocks **at fixed approximation**. The motions and contact
increments converge by (3). Below or at the threshold one has identical
pairs, zero increment and $B_n=0$ modulo $\pi$, impossible at this
level. The same argument with rounding at fixed polygon, as in
[L209 §5](squarephase.md), proves (5) on sufficiently close normalized
polygons.

For the passage to $\Gamma$ we use the derivative argument of
[L238 §§3–6](splitangle.md). Here are its hypotheses and the changes
of variables. Fix a differentiability point $s_*$ with $p=-A'(s_*)>0$.
Use any sequence of smooth regular approximations normalized to area
$\pi$ converging as positive traversals. Take the smooth laws of §2
with widths tending to zero along this sequence. Their selectors
converge locally uniformly by L234 and the product convergence of
L236 §3. Use the family of translation-line internal Homs of
[L237 §§2–3](angleinterval.md), with variables $(s,t)$ for offset
and level. At any nonzero covector $(\sigma,\tau)$ one has
$\tau>0$, and at a spatial match
$$
             P=\sigma/\tau=-\partial_s h_{n,s}(J),\qquad
             t\equiv-B_n+h_{n,s}(J)-J h_{n,s}'(J)\pmod\pi .     \tag{6}
$$
The prime is the $J$ derivative and $h_{n,s}$ is the smoothed law.
Indeed along the motion $J$ is constant, the parameter Hamiltonian
is $\partial_s h_{n,s}$ since the radial flows commute, and the
cutoff is one throughout the trajectories. This is exactly the graph
estimate in L237 (3) and L238 (3), with no estimate on derivatives of
the approximating curves. The ratios $P$ belong to $[0,M_0]$ for a
fixed $M_0$ strictly larger than all relevant chord lengths by (3)
and averaging.

If a neighborhood of $(s_*,A(s_*),p)$ in $(s,t,P)$ were missed
on a subsequence, these families would have a closed gap around $p$
in their ratios over a fixed box around $(s_*,A(s_*))$. Apply L238
§§4–6 with $M_0$ in place of the upper angle bound. To recall the
argument, the two disjoint ratio ranges give independent parameter
shifts by the momentum cutoff of L238 §4. The ordered rectangle of
§5 identifies the image of a diagonal stalk in one lower stalk as
the intersection of the two side images. The cardinality bound for
the common image space uses only convergence of products and kernels
at $s_*$, a fixed positive level gap, and the field $\mathbb F_2$.
The visible change of image at the selector uses the same L234
reference. Thus the limit near $s_*$ is a selection among a finite
list of Lipschitz functions with negative secants on one or the other
side of the gap. Some formula recurs along a sequence tending to
$s_*$, so $p$ cannot be strictly inside that gap.

Consequently (6) gives approximating matches with
$(s,t,P)\to(s_*,A(s_*),p)$ along **every** such sequence. By the
joint $C^1$ convergence in §2 their limits satisfy $y_{s_*}(J)=p>0$,
hence $4J>s_*^2$, and (1)–(2) follow. On the approximations the
alternating primitives converge modulo $\pi$ to
$-A(s_*)-s_*p/2$. The selected offsets for this last limiting argument
may vary. It is the limiting rectangle that has the exact stated sides.

Finally $A$ is absolutely continuous and strictly decreasing, so
$-A'>0$ on a positive measure set in every open subinterval. Some
positive lower bound for $-A'$ works on a positive measure subset.
This proves §1.

## 5. A check on the unit circle

There every positive match has $J=1$. Thus $y=(\sqrt{4b^2-s^2}-ks)/b^2$
for $0<s<2$ and
$$
             A(s)=\Theta+h_s(1)
$$
near zero. Indeed on the circle $B\equiv-\beta_s(1)$, and (5) with
(3) gives the formula in the correct period. At $k=1$, the one-sided
initial derivative is $-\sqrt2$, the negative of the square side. On a
hypothetical square-free curve the one-sided derivative at zero would
be zero by (2), compactness and integration. Strict decrease on positive
intervals is consistent with that possibility.
