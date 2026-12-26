# A translation test for a prescribed rectangle ratio

Status: Proof draft

## 1. Linear profiles

Let $K$ be the closed disk bounded by a null-trace Jordan curve
$\Gamma$, with area $A$ and diameter $D$. Use the directed
extension level of [L307](sideextension.md) with time shift
$-g(u)$. For the linear functions below we allow both signs of
$g$, always with $g(0)=0$. We use the central restriction test
on smooth models and then the common limit, as justified below.

Write $\psi(u)=|u|^2/2$ and
$$
   \lambda(k)=\lambda[k\psi],\qquad
   \mu(v)=\lambda[\det(u,v)],\qquad
   \rho=\inf\{|v|:K\cap(K+v)=\varnothing\}.
$$
Thus $\rho$ is the inradius of the difference set $K-K$ about
zero. It is at most the minimum hull width $m$ by projection.
For every $k>0$,
$$
 \boxed{\displaystyle
 \lambda(k)\ \ge\
 M(k):=\max_{v\in\mathbb R^2}
      \left(\mu(v)-\frac{|v|^2}{2k}\right)
       \ \ge\ A-\frac{\rho^2}{2k}.}                              \tag{1}
$$
**If $\lambda(k)=M(k)$, every maximizing $v$ gives an inscribed
rectangle with one oriented side $u=-iv/k$ and next side $v$.**
In particular at $k=1$ equality gives a positive-size square.
Equivalently, square exclusion requires a strictly positive gap
between the two levels at $k=1$.

The function $\mu$ is $D$-Lipschitz, zero at zero and equal
to $A$ on displacing translations. Its variation has an upper
bound from intersections of two translates alone. For a smooth
path $v(t)$ on $0\le t\le1$ set
$$
 C_t=\Gamma\cap(\Gamma+v(t)),\qquad
 W(t)=\max_{x,y\in C_t}\det(y-x,v'(t)),
$$
with zero for an empty set. Then
$$
       |\mu(v(1))-\mu(v(0))|\le\int_0^1 W(t)\,dt.                \tag{2}
$$
For paths ending at a displacing translation one can therefore
use $A-\int W$ in place of $\mu(v(0))$ in the lower bound.

## 2. Padding and displacement

Work in fixed area units, normalizing to $\pi$ if needed.
For any smooth $g$ with $g(0)=0$ replace the quadratic in
L307 (3) by $g$. Interleaving the two slots in L307 §2 uses
only the identity at the central displacement and commutation
of the time pullback with translations. Thus this test still
gives a limit independent of the sequence by
[L308](sidecharts.md). On a smooth model, a witness for $f$
at level $c$ pads to one for $g$ at level $c+d$ whenever
$d\ge\max(g-f)$ on its displacement disk and $c+d<A$. At
zero the composed shift is $c+d$. If the new level reaches
$A$ use the convention for an empty test. By convergence of
the diameters this gives
$$
                  \lambda[g]\le\lambda[f]
                         +\max_{|u|\le D}(g(u)-f(u)) .           \tag{3}
$$
Only the padding needs to be nonnegative. In particular $\mu$
has the stated Lipschitz bound and $\mu(0)=0$.

For $g(u)=\det(u,v)$ a match of positive covectors as in
[L311 (2)](sidevariation.md) requires
$p_{\rm in}-p_{\rm out}=-iv$. With $u$ fixed this translates
both physical endpoints of the output by $v$ to the input.
At $u=0$ use the filled diagonal of [L298](chordtime.md),
so the same assertion holds for coincident endpoint pairs
in the closed disk. If $K$ and $K+v$ are disjoint this is
impossible on all sufficiently late models. Indeed the closed
disks converge in Hausdorff distance by uniform convergence
of the charts and their inverses.

On such a smooth model the time pushforward of the internal
translation Hom in L307 §4 has no nonzero covectors at all.
The strict time sign and proper projection estimate there
would require a match. It has compact support by the compact
supports of the two inputs, hence vanishes. All the tested
level groups are therefore zero, giving $\mu(v)=A$ on passing
to the limit.

Now
$$
     \det(u,v)-k\psi(u)=\frac{|v|^2}{2k}
                           -\frac k2|u+iv/k|^2 .                 \tag{4}
$$
Apply (3) and take the supremum in $v$. It is attained since
$\mu$ is continuous and bounded. The displacing translations
give the last inequality in (1).

## 3. The equality test

Suppose $\lambda(k)=M(k)$ and take any maximizer $v$. Since
$\lambda(k)>0$ by [L309](sideratio.md), $v\ne0$. By (3) and
(4), $u_*=-iv/k$ lies in the displacement disk. If there are
no two chords at $u_*$ differing by translation by $v$, the
same exclusion with translation $iku$ holds on a compact
neighborhood of $u_*$ away from zero by compactness.

For a small smooth nonnegative bump $f$ supported there and
strictly positive at $u_*$, one has
$$
                    \lambda[k\psi+f]=\lambda(k).
$$
For $k=1$ this is L311. For general $k$ the same proof uses
the fixed gradient $ku$ instead of $u$, the interior bounds
of L309 and the same null set of unperturbed critical values
on each late model. By (4) the maximum of
$\det(u,v)-k\psi(u)-f(u)$ on the displacement disk is now
strictly below $|v|^2/(2k)$, contradicting (3) and equality.
The two chords exist, with $v=iku_*$, as claimed. This
argument includes the case $\mu(v)=A$.

## 4. Motion of a translation

On a smooth model the map $t\mapsto\mu_j(v(t))$ is Lipschitz
by (3) on that model. At every interior value there is a match
from L307 §4, since the time shear vanishes at the central
displacement. The diagonal is excluded there by the times
$0,A$ on the smooth model. As in [L314 §2](dualshort.md),
the match equation with four endpoint clocks gives at almost
every such parameter
$$
                   \frac d{dt}\mu_j(v(t))=\det(u,v'(t)).
$$
In detail, at the match $F=u_i-u_o=0$ and
$G=\Lambda_i-\Lambda_o+\det(u_i,v(t))$ satisfies
$dG=-p_o\cdot dF+\det(u_i,v'(t))\,dt$. Apply the level lemma
of [L300 §3](sideintegral.md). The two input endpoints belong
to the translated intersection on this model, giving the
absolute derivative bound by $W_j$. The derivative vanishes
almost everywhere on the endpoint levels $0,A$.

The widths $W_j,W$ are upper semicontinuous by compactness
and continuity of the path and velocity. For each fixed $t$,
$\limsup_j W_j(t)\le W(t)$ by taking subsequences of endpoints.
Integrate the derivative bound and use reverse Fatou, with
the common bound from the diameters and speed. This proves
(2). All area quantities and determinant integrals scale by
the square of the length scale.

The test leaves open whether the supremum in (1) can fall
strictly below the quadratic level on a general Jordan curve.
