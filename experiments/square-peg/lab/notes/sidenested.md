# Inclusion and the part of the area left after the directed action

Status: Proof draft

## 1. Statements

Let $K$ be a closed Jordan disk with null boundary, area $A$
and open interior $\Omega$. Use the levels of
[L322](sidetranslate.md) and let
$$
                \alpha_K[g]=A-\lambda_K[g]
$$
for a smooth real shift function $g$ on displacements with
$g(0)=0$. Under inclusion of two such disks,
$$
       K\subset L\quad\Longrightarrow\quad
                    \alpha_K[g]\le\alpha_L[g].                  \tag{1}
$$
In particular $\alpha_K(k)=A-\lambda_K(k)$ for the quadratic
profile at ratio $k$ is monotone in the disk. Strict inclusion
$K\subset\operatorname{int}L$ gives strict inequality for this
profile by applying (1) after a small dilation of $K$, since
$\alpha_K(k)>0$ and it scales as area.

For the linear profiles, more is true. For every connected
component $U$ of $\Omega\cap(\Omega+v)$,
$$
       A-\mu_K(v)\ge |U|,\qquad
       \mu_K(v)=A\ \Longleftrightarrow\
                      \Omega\cap(\Omega+v)=\varnothing .         \tag{2}
$$
The equivalence includes boundary contact. No sum over distinct
components is claimed.

Put $d=\operatorname{dist}(0,\mathbb R^2\setminus(\Omega-\Omega))$,
which is positive and at most the closed-disk displacement
infimum $\rho$ of L322. Then
$$
 \boxed{\displaystyle
  \alpha_K(k)\le A-M(k)
   =\min_v\left(A-\mu_K(v)+\frac{|v|^2}{2k}\right)
   \le\frac{d^2}{2k},\qquad
  \lim_{k\to\infty} k(A-M(k))=\frac{d^2}2 .}                    \tag{3}
$$
Here $M$ is the translation lower bound on $\lambda$ from L322.
If $\alpha_K(1)=d^2/2$ the boundary contains a square, with
**every** shortest open-domain displacing vector as a side.

Convex inner and outer bodies bound $\alpha_K(k)$ by computable
quantities via [L323](convexaction.md). For example
$$
       \frac{\pi r_{\rm in}^2}{2}
         \le \alpha_K(1)\le
         \min\{d^2/2,\alpha_{\operatorname{conv}K}(1)\} .       \tag{4}
$$

## 2. Two maps for nested smooth disks

Use the ordinary positive representatives with real time of
[L298](chordtime.md). We work with the actual areas in a single
category. The round object for radius $R$ is the strip between
$$
       a_R(u)=\int_0^{\min(|u|,2R)}
                       \sqrt{R^2-s^2/4}\,ds,\qquad
       b_R(u)=\pi R^2-a_R(u).
$$
This scaling follows also by changing base and time coordinates
by factors $R,R^2$ in L298. The normalized momenta scale by $R$.
Under this change the smooth chart movies are those for the
dilated charts, since their generators scale by $R^2$ and the
contact graph formula is preserved. Equivalently conjugate the
smooth homogeneous kernels by the coordinate change and use
uniqueness with identity initial kernel.

Take concentric disks of areas $a<B$, with objects $E_a,E_B$.
Both functions $a_R,b_R$ increase weakly in the radius, with
increments bounded by the increase in disk area. Indeed
$\partial_R a_R=2R\arcsin(\min(|u|/(2R),1))\le\pi R$.
Use the epigraph presentations of the strips as fibers in
L298 §2. Restrict both closed epigraphs in their two rows to
get commuting squares of ordinary sheaves and hence maps
$$
              E_a\longrightarrow E_B,\qquad
              E_B\longrightarrow T_{B-a}E_a .                   \tag{5}
$$
At zero these are the nonzero interval maps from $J_a$ to $J_B$
and from $J_B$ to $T_{B-a}J_a$, where $J_b=\mathbf k_{[0,b)}$.

For smooth disks $P\subset\operatorname{int}Q$ of these areas
there is a common smooth compact Hamiltonian chart taking the
concentric pair to $P,Q$. First use smooth Schoenflies for
each circle, placing the outer one first and using an isotopy
in its interior for the inner one. For the area correction
take a compact primitive of the difference of area forms as in
[L302 §3](exteriorchord.md). Its period on each of the two
model circles is zero by the area equalities. Subtract the
differential of a smooth extension of the two angular primitives
in disjoint collars. The Moser field is tangent to both circles,
so the correction preserves both. The resulting compact
area-preserving plane diffeomorphism is Hamiltonian as in L302.

Apply the simultaneous chart action to (5). Along its movie
the two objects and both maps restrict at $u=0$ to the initial
ones under the constant-family identifications. Indeed the
diagonal generator vanishes as in [L300 §2](sideintegral.md),
and maps between families pulled back over a contractible
parameter interval are determined by restriction to one fiber.
The choice of smooth chart on either object can be changed
using L302 §3 at its radius. An isomorphism at the center
preserves the nonzero maps over $\mathbb F_2$. Thus (5) holds
for $E_P,E_Q$ with the stated central maps.

## 3. Composing the maps

Write $G_g E=T_{-g(u)}E$. Insert a witness for the smaller
disk at $c<a$ in the composite
$$
 E_Q\longrightarrow T_{B-a}E_P
      \longrightarrow T_{B-a+c}G_gE_P
      \longrightarrow T_{B-a+c}G_gE_Q .
$$
At zero the composite is nonzero on $[B-a+c,B)$ and is the
structural map. This gives
$\lambda_Q[g]\le B-a+\lambda_P[g]$, including the empty-test
case, which proves (1) with strict containment for smooth disks.

For general inclusion approximate the smaller disk from within
and the larger from without by smooth disks converging as positive
traversals. One may take inner and outer conformal circles by
Carathéodory boundary extension. Areas converge by nullity of
both traces and winding stability. The levels converge as well
by [L308](sidecharts.md) and L322 §2. In detail, if normalization
to the limiting area scales length by $q_j\to1$, use the profile
$q_j^2 g(u/q_j)$ there, then divide the levels by $q_j^2$.
These profiles converge uniformly on the common displacement
disk and (3) of L322 applies. This proves (1).

## 4. Overlap of two open disks

For smooth $K$ the object for $K+v$ is isomorphic to
$G_g E_K$ with $g(u)=\det(u,v)$. Indeed simultaneous physical
translation gives $\dot u=0,\dot p=-iv$, generated by
$-g(u)$ in the convention of L298. Its action is the pullback
by $t\mapsto t+g(u)$. One may first cut off the physical
translation outside the compact sweep, then identify the two
movies by inverse composition as in L302 §3. On the sheared
movie the normalized parameter entry is $g(u)$, which cancels
in the inverse motion. At the center use the unchanged interval.

For any smooth disk $P$ of area $a$ compactly contained in
the intersection of the two open disks, (5) gives
$$
             E_K\longrightarrow T_{A-a}E_P
                        \longrightarrow T_{A-a}E_{K+v}.
$$
Its central restriction is the structural map at $A-a$.
Thus $A-\mu_K(v)\ge a$. The same conclusion holds on the
limiting null curve by keeping $P$ fixed inside the two
approximating open disks, which is possible by winding
stability and compactness. Apply the scaling comparison of §3.

Each component $U$ of the intersection is simply connected.
Indeed a Jordan loop in it encloses a region in both open
disks, hence in the same component. The planar simple
connectivity criterion applies. By taking images of compact
concentric disks under a Riemann map onto $U$ we can take
$a$ up to $|U|$. This proves the bound and one implication
of (2). Conversely if the open disks are disjoint, approximate
$K$ from within as in §3. The closed approximating disks are
displaced by $v$, so their levels equal their areas by L322.
Take limits to obtain (2), including touching boundaries.

## 5. Consequences

The open difference set contains a ball about zero. Its
complement contains a vector of length $d$, where $\mu_K=A$
by (2). Thus (3) follows up to the limit assertion from L322.
For minimizing $v_k$ we have $|v_k|\le d$ and
$0\le A-\mu_K(v_k)\le d^2/(2k)$. Every subsequential limit
as $k\to\infty$ displaces the open disk by continuity and (2).
Consequently $|v_k|\to d$, and
$$
                |v_k|^2/2\le k(A-M(k))\le d^2/2.
$$
If equality holds throughout (3) at $k=1$, each shortest
displacing translation attains the maximum in L322, giving
the asserted squares. Finally apply (1) to an inscribed disk
and the convex hull, using the round value from L307, for (4).

The limit in (3) concerns the optimized translation test. No
equality with the quadratic test is assumed for nonconvex disks.
