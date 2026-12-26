# Equality of two directed levels forces contact of the profiles

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a null-trace Jordan curve of enclosed area $A$.
Use the nonnegative smooth profiles $g_i(u)$ vanishing at zero
from [L313](sidestrict.md), and their levels $c_i=\lambda[g_i]$.
Suppose
$$
         0<c_2\le c_1<A,\qquad
         c_1-c_2=\max_{|u|\le D}(g_1(u)-g_2(u)).                 \tag{1}
$$
This includes the case of two ordered functions giving the
same interior level, after numbering the smaller function first.
Take $K_i$ as in L313 §1. Then there exists $u$ such that
$$
  |u|\le D,\qquad u\in K_1\cap K_2,\qquad
           g_1(u)-g_2(u)=c_1-c_2.                              \tag{2}
$$
At a nonzero such contact the two endpoint sheaves admit a
common input chord. For each $i$ there is an output chord with
the same displacement and
$p_{\rm in}-p_{{\rm out},i}=\nabla g_i(u)$, with the momentum
convention in [L311](sidevariation.md).

In particular the lower profile $\ell(a)=\lambda[(|u|^2-a^2)_+/2]$
of [L315](longprofile.md) is **strictly decreasing on all of
$[0,D]$**, including the range of square sides. The short-side
interpretation of its negative derivative in L315 still uses
the exclusion of larger squares.

## 2. The map at the two endpoints

Use the ordinary category, inverse equivalence $\mathcal R$,
round object $F=\mathcal R E$ and local sheaf $Z$ of L313 §§3–5.
All level tests are on the limiting object $E$. Write
$$
        d_i(u)=c_i-g_i(u),\qquad H_i=\mathcal R T_{d_i(u)} E.
$$
Thus $d_2\le d_1$ on the closed disk of radius $D$ containing
the spatial support. Padding gives a map $H_2\to H_1$.
For ordered functions on the disk this is defined by restricting
to the disk, padding there and pushing back by the closed
inclusion before applying $\mathcal R$. Indeed the time
translations and epigraph convolutions commute with that
inclusion. This convention also works for any intermediate
smooth $d_2\le d\le d_1$ on the disk.

An attained witness at $c_2$ becomes a witness at $c_1$.
In fact padding further by $g_1$ gives total padding
$d_1-d_2+g_1=g_2+c_1-c_2$, recovering the structural map at
$c_1$. The two witness classes have nonzero images in the
endpoint cofibers of L313 §4 by its §3. Consequently the map
$$
                 R\Gamma Z(H_2)\longrightarrow R\Gamma Z(H_1)   \tag{3}
$$
is nonzero. This uses naturality at the **same auxiliary
translation zero** after absorbing the two levels into $H_i$.
The map factors through the corresponding objects of any
ordered chain of intermediate shifts. We require no endpoint
calculation for the intermediate objects.

## 3. Two intermediate shifts

At any point $(x,t)$ in both closed supports of $Z(H_i)$, the
positive matches of L313 §§4–5 give a unique common physical
displacement $u$. For $x\ne0$ the round input momentum is
unique, so the physical input momentum is common as well. For
$x=0$ the displacement is zero for every allowed momentum.
The possible $u$ belong to $K_1\cap K_2$ by L313 (5).
Their set $C$ is compact. Indeed take both closed match
conditions with normalized covectors above the intersection of
supports, then project using the continuous phase map. The round
support is compact in position, time and normalized momentum.

Suppose none of these $u$ has $d_1(u)=d_2(u)$. The case of
empty $C$ already contradicts (3). Otherwise $\Delta=d_1-d_2$
has positive minimum there. Introduce smooth shifts, writing
$u_1$ for the first Cartesian coordinate,
$$
 \begin{aligned}
 d' &= d_2+\Delta(1/3+\sin(Nu_1)/12),\\
 d''&= d_2+\Delta(2/3+\cos(Nu_1)/12).
 \end{aligned}
$$
Then $d_2\le d'\le d''\le d_1$ on the disk. At every point
of $C$ at least one of $|\nabla d'|,|\nabla d''|$ exceeds
$D$ for all sufficiently large fixed $N$. The terms involving
$\nabla d_2,\nabla\Delta$ are uniformly bounded and one of
the two trigonometric derivatives has modulus at least
$N/\sqrt2$.

Put $H'=\mathcal R T_{d'}E$ and similarly $H''$. A match
for either requires two normalized physical momenta differing
by the negative gradient of its shift, by the inverse support
estimate of L313 §5. This holds also at $u=0$ using the
diagonal disk. All physical momenta lie in the rotated convex
hull of $\Gamma$ by [L298](chordtime.md), so their difference
has norm at most $D$. At a fixed round base point of both
endpoint supports, the same $u$ applies to any intermediate
match. Hence the intersection of all four closed supports
is empty.

On the open complement of
$\operatorname{supp} Z(H')\cap\operatorname{supp} Z(H'')$
the middle map $Z(H')\to Z(H'')$ is zero by disjoint supports.
This open set contains the intersection of the two endpoint
supports. Restriction to it detects maps between the endpoints,
since their internal derived Hom is supported on that intersection.
Thus the full composite $Z(H_2)\to Z(H_1)$ is zero, contradicting
(3). This proves (2) and the common chord assertion.

## 4. Strict decrease for the lower profile

L315 (4) gives interior values for $0<a<D$. If $\ell$ were
constant on a nontrivial interval, choose two disjoint closed
bands strictly inside that interval and $(0,D)$, the first
before the second. As in L315 §2 average the profiles $L_b$
in each band against a smooth probability density positive in
the interior and zero outside. Call the results $g$ and $h$
in order. They have the same interior level by monotonicity.

Here $g\ge h$, with strict inequality everywhere past the
left endpoint of the first band. On the entire equality disk,
$h$ vanishes on a neighborhood. We can take its $K$ to be
the closed exterior of the disk up to the start of the second
band. This contradicts (2) with $g_1=h,g_2=g$.
Monotonicity and the endpoint values give the conclusion.

For the two quadratic profiles $k_i|u|^2/2$ with distinct
positive coefficients, a common interior level can still have
contact at zero. The argument does not exclude this possibility.
