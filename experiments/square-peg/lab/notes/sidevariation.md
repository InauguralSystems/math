# Perturbing the square test away from a zero side

Status: Proof draft

## 1. A local test in the displacement plane

Let $\Gamma$ be a null-trace Jordan curve. Write
$\psi(u)=|u|^2/2$. In [L307 (3)](sideextension.md) replace
$\psi$ by $g=\psi+f$, where $f$ is smooth with compact support
away from $u=0$. Thus the searched map on a smooth model is
$$
              E_j\longrightarrow T_{c-g(u)} E_j
$$
with the same central restriction. Denote the threshold by
$\lambda_j[g]$ and its limit by $\lambda[g]$, in the original
area units. In this notation $\lambda[\psi]$ is $\lambda(1)$
of [L309](sideratio.md).

Fix a compact set $K\subset\mathbb R^2\setminus\{0\}$.
If **no square on $\Gamma$ has an oriented side vector in $K$**,
then there is an $\epsilon>0$ such that for every sufficiently
late model,
$$
 \boxed{\displaystyle
  \lambda_j[\psi+f]=\lambda_j[\psi]\qquad
   (\operatorname{supp} f\subset K,\quad
                        \|f\|_\infty+\|\nabla f\|_\infty<\epsilon).} \tag{1}
$$
The constants for a fixed sequence are uniform over these
perturbations. In particular the same identity holds for the
limit. The smooth models can come from any one of the sequences
in [L308](sidecharts.md) after area normalization.

Thus a response of the limiting value to arbitrarily small
perturbations on **one fixed compact set off zero** would suffice
for a square. Even responses on arbitrarily late smooth models
suffice if the perturbations tend to zero in the stated norm.
The statement is exact local constancy, with no rate in the
distance of $K$ from zero.

## 2. The moving level

Work in area units normalized to $\pi$, scaling functions by
the square of the length scale. The interleaving proof in L307 §2
works for any fixed $g$ as above. The level is also 1-Lipschitz
in the uniform norm of a change of $g$. Indeed pad the level by
that norm and the target by the resulting nonnegative function,
as in L309 §3. Hence the limits exist and are independent of the
smooth sequence. By L307 (1), throughout the interpolation
$g_v=\psi+vf$, $0\le v\le1$, the smooth levels stay strictly
between zero and the full area once $j$ is large and
$\|f\|_\infty$ is sufficiently small.

Put $p=-i(V+R)/2$ on an ordered chord $V\to R$. At each interior
threshold $c_j(v)=\lambda_j[g_v]$ there are two chords on the
smooth curve with
$$
 \begin{gathered}
 u_i=u_o=u\ne0,\qquad p_i-p_o=\nabla g_v(u),\\
              c_j(v)=\Lambda_i-\Lambda_o+g_v(u).               \tag{2}
 \end{gathered}
$$
Indeed apply the proof of L307 §4 to the time pullback by $g_v$.
The two inputs are compact on each model with the strict time
sign, the shear adds $\nabla g_v$ to normalized momentum, and
the diagonal times still cannot give an interior value since
$g_v(0)=0$. These are full plane matches. In particular the two
ordered chords need not have a common perpendicular bisector
for a general perturbation.

Under the hypothesis of §1, the matched displacements in (2)
all lie **outside** $K$ for uniformly small perturbations and
late models. If this failed with $j\to\infty$ and perturbations
tending to zero, compactness gives a limiting displacement in
$K$ with $p_i-p_o=u$, since $\nabla\psi(u)=u$. The four vertices
then form the excluded square on $\Gamma$ as in L307 (5).
No time information is needed for this exclusion.

## 3. A fixed null set on each smooth model

For a fixed late $j$ use four smooth endpoint clocks with
both chords nonzero. On this manifold take
$$
      H=\Lambda_i-\Lambda_o+\psi(u_i),\qquad
      F=u_i-u_o .
$$
The actions here are smooth single-valued functions by the
forward clock convention. Whenever $F=0$ and $p_i-p_o=u_i$,
$$
             dH=-p_o\cdot dF,
$$
since $d\Lambda=-p\cdot du$. Thus the **values of $H$** on
these matches form a null set by [L300 §3](sideintegral.md).
Explicitly use $S=G=H$, $b$ the identity and coefficient zero
in its differential relation. Outside a null set of values
the derivative of the identity would have to be zero.

For every $v$ the witnesses from (2) are outside $K$, where
both $f$ and its gradient vanish. Consequently their levels
belong to that one fixed null set. The continuous function
$c_j$ on $[0,1]$ is therefore constant. This proves (1).

The same proof works along a whole interval of perturbations
without a smallness requirement provided the levels stay
interior and all matched displacements avoid the support.
It gives no general lower bound on how far one may perturb a
test on a sequence of annuli tending to zero.
