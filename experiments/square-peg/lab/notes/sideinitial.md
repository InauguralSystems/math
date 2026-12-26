# The initial decrease of the chord lifetime

Status: Proof draft

## 1. Statement

Let $\Gamma$ be a Jordan curve of trace area zero bounding $\Omega$.
Write $A=|\Omega|$ and $r_{\rm in}$ for the inradius. Use the
real-time objects of [L298](chordtime.md) for a fixed area chart and
its smooth approximations. As in [L300 §4](sideintegral.md), lengths
scale linearly and times scale as area. Write $B(s)$ for the limiting
translation lifetime at side $s$, with $B(0)=A$. Then
$$
          \boxed{\displaystyle
          \liminf_{s\downarrow0}\frac{A-B(s)}{s}
                         \ \ge\ 2r_{\rm in}.}                    \tag{1}
$$
In particular $B(s)+s^2/2<A$ for every sufficiently small $s>0$.
For a circle the coefficient in (1) is sharp by the two graphs in
[L298 §2](chordtime.md).

We prove the estimate for $A=\pi$. We will first compare the small
displacements on all late charts to those on one fixed smooth chart.
The error in the lifetime will be $s$ times a small coefficient.
At that fixed chart we can take the first-order model explicitly.
The last step kills a morphism over the **whole angular circle**.
Pointwise vanishing at each angle alone would leave a gluing question.

Use $\mathbf k=\mathbb F_2$ and the ordinary positive representatives,
translations $T_c$, structural maps $\tau_{0,c}$ and lifetime $b$
of L298. References D and GKS are
[Asano–Ike, arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4)
and [Guillermou–Kashiwara–Schapira, arXiv:1005.1517v4](https://arxiv.org/pdf/1005.1517v4).
Write $K_{\sigma H}$ for the action of the time-$\sigma$ flow of
an autonomous Hamiltonian $H$. All Hamiltonians used to define
such actions below have smooth compact cutoffs.

## 2. Moving the translation to the round model

In the notation of [L298 §§2–4](chordtime.md), let $E_0$ be the
round object on the displacement plane, $E_j=S_j E_0$ the chart
images, and $\Psi_j$ the corresponding symplectomorphisms. Thus
$u=R-V$ and $p=-i(R+V)/2$. The simultaneous change of $V,R$ uses
$\phi_j$ on each physical point, with conjugation on the first
factor in symplectic coordinates. Adjoin an angle $\theta$ with
$e=e^{i\theta}$ and cotangent coordinate $\eta$. Write the same
letters for objects pulled back by forgetting $\theta$ and for
actions with this spectator. In particular the initial angular
momentum is zero. Define
$$
 W_j(s)=E_j|_{u=se},\qquad B_j(s)=b(W_j(s)).
$$
Here and below restriction keeps $\theta$ and the real time $t$.

For clarity, the following parameter calculations use the graph
estimate D (3.20)–(3.27) and the proper-kernel argument in L298 §3.
At $\tau=1$ the extra covector of a flow parameter is the negative
of its generator at the output. If an input already depends on
the parameter its covector is added. Indeed first keep the two
parameters separate and then restrict to their diagonal. The
composition estimate uses the invertible homogeneous graph, so
a nonzero covector cannot come from a zero input. The estimates
below have only $\tau>0$ for nonzero covectors, including before
this diagonal restriction. The restriction is noncharacteristic
by D Proposition 2.3(ii). The same reasoning applies to a moving
spatial restriction, adding the pairing of momentum with its
velocity. A zero parameter component makes a family constant on
the parameter interval by the criterion used in D (A.21)–(A.22).
We can always work on slightly enlarged parameter intervals.

Take a fixed compactly supported $H$ equal to $-p\cdot e$ on a
neighborhood of the supports in normalized cotangent coordinates
swept out by this translation for $0\le s\le s_0$, say $s_0=1$.
This includes a cutoff in $\eta$. Such bounds are uniform because
the $\Psi_j L_0$ of L298 §3 lie in one compact set, the translation
changes $u$ by $-se$, and the change of $\eta$ is bounded by
$s|p|$. The restriction of $K_{vsH} E_j$ at $u=(1-v)se$ is
constant for $0\le v\le1$. The extra component is
$-sH-sp\cdot e=0$. This identifies $W_j(s)$ with the restriction
of $K_{sH} E_j$ to $u=0$.

After this translation we may apply $S_j^{-1}$ without changing
the restriction at zero. Indeed follow an inverse simultaneous
chart isotopy. At an output over $u=0$ the two physical points
coincide, so the generator, the difference of the two physical
Hamiltonian values, vanishes. This is the same argument as at the
zero endpoint in [L300 §2](sideintegral.md). It applies with the
translated input as well.

Here is the choice of the linear cutoff in this argument. The
plane isotopies for $\phi_j$ can be taken in a common large ball.
Shrink any compactly supported generating isotopy by conjugation
with a dilation until its support fits in that ball. Then join
the shrunken endpoint to $\phi_j$ by varying the dilation back to
one. The endpoint maps have supports in a common ball before
shrinking. This second path is Hamiltonian since a compactly
supported symplectic vector field in the plane has a compactly
supported Hamiltonian. Reparametrize smoothly at the join. D
Proposition 5.9 gives independence of the generating path.
Choose the fixed $\widehat A$ in L298 §3 to agree with the linear
map on a ball containing the physical sweeps, also allowing the
bounded translations of $u$ just used. Equivalently one can
enlarge that cutoff in the original linear isotopy without
changing the object. Interpolate the two cutoffs, keeping their
common linear sweep unchanged. The varying Hamiltonian has zero
variation there, so the endpoint parameter generator vanishes
there by the integral formula in §3 below. This argument applies
also to the inverse linear action. Thus throughout the inverse
chart calculation the support in question really uses the physical
coordinates.

Put $Q_j=H\circ\Psi_j$ with $\Psi_j$ fixing $(\theta,\eta)$.
We have proved
$$
                   W_j(s)\simeq (K_{sQ_j} E_0)|_{u=0}.           \tag{2}
$$
To check the conjugation in (2), apply
$K_{-\sigma Q_j} S_j^{-1} K_{\sigma H} S_j$ to $E_0$ for
$0\le\sigma\le s$. The two $\sigma$ components cancel because
$Q_j=H\circ\Psi_j$ and $Q_j$ is preserved by its own flow. At
zero the operation is the identity. This also fixes the real
time normalization, including the spectator operations.

The $Q_j$ are compactly supported and Cauchy in the uniform norm
by uniform convergence of $\Psi_j$ on compact sets and a common
compact bound on the inverse images of $\operatorname{supp}H$.
By D Theorem 5.11 and (3.19), the kernel distance for $sQ_j$ and
$sQ_N$ is at most $2s\|Q_j-Q_N\|_\infty$. Applying to a fixed
object and restricting preserves interleavings. A comparison
round trip bounds the lifetime difference by its cost, as in
L300 §2. Hence
$$
           |B_j(s)-B_N(s)|\le 2s\|Q_j-Q_N\|_\infty .            \tag{3}
$$
This is why the remaining estimates may depend on derivatives
of just one fixed smooth chart.

## 3. The momentum shear on a fixed chart

Fix $N$ and write $\mathbb D$ for the open unit disk in the $p$
plane. Define
$$
 h(\theta,p)=Q_N(\theta,0,0,p),\qquad
 h(\theta,p)=i\phi_N(ip)\cdot e\quad (p\in\overline{\mathbb D}).
                                                                    \tag{4}
$$
The entries set to zero are $u,\eta$. The second formula follows
from $V=R=ip$ at $u=0$. Choose the cutoff for $H$ in §2 also to
include this compact diagonal disk and its images. In particular
this choice does not require a lower inclusion for the diagonal
microsupport in L298 (2). Let $G$ be a compactly supported version
of $h$ equal to $h$ for $|u|,|\eta|\le1$ and $p$ in a neighborhood
of $\overline{\mathbb D}$. We can take $G=h$ for all $p$ in this
box since $h$ already has compact $p$ support.

Replacing $Q_N$ in (2) by $G$ costs $O_N(s^2)$ in lifetime.
Indeed set $G_v=(1-v)Q_N+vG$. The generator of the path
$v\mapsto\varphi^s_{G_v}$ at its output $z$ is
$$
         F_v(z)=\int_0^s
              (\partial_v G_v)(\varphi^{a-s}_{G_v}(z))\,da .    \tag{5}
$$
This follows by differentiating the flow equation and transporting
the variation field to the endpoint by the remaining flow. A
symplectic pushforward of a Hamiltonian field composes its
Hamiltonian with the inverse flow. The same derivation works for
a varying time-dependent Hamiltonian using its backward flow
from the endpoint to time $a$. Compact support chooses the
zero constant. Use this $v$ isotopy starting at the first output,
with slices identified by D (3.23) and Proposition 5.9.

For trajectories from the support of $E_0$ reaching $u=0$ at
time $s$, we have $|u|+|\eta|=O_N(s)$ throughout. The derivatives
are bounded, the final $u$ is zero and the initial $\eta$ is
zero. On these trajectories $G-Q_N=O_N(s)$ by the definition
of $h$. Thus after restriction the normalized $v$ component
$-F_v$ is $O_N(s^2)$. D Proposition 3.9 gives the asserted
round-trip bound, with arbitrarily small padding.

There is also a change of $E_0$ costing $O_N(s^3)$. Write
$g(r)=\int_0^{\min(r,2)}\sqrt{1-v^2/4}\,dv$ as in L298. For a
constant $C>1+\sup|\partial_p G|$, replace $g(r)$ by $r$ up to
$Cs$ and interpolate by a cutoff back to $g(r)$ by $2Cs$. For
small $s$ the new function $\widetilde g$ still takes values
in $[0,\pi/2]$, and the uniform difference is $O_N(s^3)$ by
Taylor's formula. The two strip sheaves are interleaved with
each leg bounded by that difference. Indeed for each epigraph
in L298 §2 the shifted epigraph of the other model is a closed
subset, giving restriction maps that commute with the map
between the two epigraphs. Use the induced maps of the two-term
complexes. The composites are the structural maps, also checked
on stalks of the degree-zero strip sheaves. Apply the action and
restriction as before. Denote the resulting angular object by
$\widetilde W$. Thus
$$
              |B_N(s)-b(\widetilde W)|=O_N(s^2).                \tag{6}
$$

## 4. Two explicit angular objects

Let $q$ forget $p$ and use proper supports for its direct image.
There is an exact triangle
$$
 \begin{aligned}
 \widetilde W&\longrightarrow U\longrightarrow V\xrightarrow{+1},\\
 U&=Rq_!\mathbf k_{\{p\in\mathbb D,\ t\ge s h(\theta,p)\}}[2],\\
 V&=Rq_!\mathbf k_{\{p\in\overline{\mathbb D},\
                                  t\ge\pi+s h(\theta,p)\}} .
 \end{aligned}                                                   \tag{7}
$$
These are positive representatives by the half-line projector
and composition of direct images with proper supports. We give
the verification since the open and closed disks play different
roles.

First keep $u$ free. For $0\le\sigma\le s$ use the same two
formulas replacing $s h$ by
$$
                       \sigma h(\theta,p)-p\cdot u .
$$
At $\sigma=0$ these give respectively the epigraphs of $|u|$
and $\pi-|u|$. In the first formula the full open disk gives
one copy of $\mathbf k$ after the shift by two. Any proper
closed half-plane cut of the open disk gives zero compactly
supported cohomology. In the nonempty cut case the removed open
part is convex and its inclusion induces an isomorphism on top
compactly supported cohomology. The second formula uses ordinary
cohomology of a compact convex cap, a copy of $\mathbf k$ whenever
nonempty. The identifications are sheaf identifications. Restrict
from the full disk to the indicated incidence set, closed relative
to that disk. The resulting map from the constant sheaf is an
isomorphism on the claimed closed epigraph, with target zero
outside. Use base change and the closed embedding of the epigraph.

For these families over $(\theta,u,t,\sigma)$ every nonzero
covector has $\tau>0$ and the normalized entries in
$(\theta,u,\sigma)$ are
$$
               (-\sigma\partial_\theta h,\ p,\ -h)
                 \quad\text{for some }p\in\overline{\mathbb D}.
                                                                    \tag{8}
$$
Indeed before forgetting $p$, the time inequality contributes
the positive conormal with those components. The disk boundary
contributes only a $p$ covector, in either disk convention.
Apply D Propositions 2.4(i) and 2.3(i). The conormals cannot
cancel unless both are zero by their time entries. The projection
is proper on the closed support, and the $p$ covector must vanish
in the direct image. This rules out any nonzero contribution
at $\tau=0$.

Apply the inverse action $K_{-\sigma G}$ to the families. Near
$u=0$ the $\sigma$ component in (8) cancels against $G$. More
precisely for outputs $|u|<1/2$ the inverse trajectories stay
in $|u|<1$ for small $s$, with $|\eta|<1$ since the initial
$\eta$ in (8) is $O_N(s)$ and the flow has bounded derivatives.
Here $G=h$, constant along its flow. The inverse families are
therefore constant in $\sigma$ over $|u|<1/2$.

For the return to $\sigma=s$ we need only a spatial neighborhood
of the initial epigraphs. By GKS Proposition 3.2(i), (3.4) and
D (3.22), the homogeneous kernel for time $s$ can use only
inputs with $|u|\le s\sup|\partial_pG|$ for output $u=0$.
Indeed the support is bounded by the graphs swept up to time
$s$, including the identity at zero time covector. Use the
unprojected homogeneous kernel on positive representatives as
in L298 §3. Thus applying the forward action at $s$ and
restricting to $u=0$ uses only the region where the inverse
families are constant and where $\widetilde g(|u|)=|u|$.
This proves the two identifications in (7) from the original
epigraph triangle. The argument needs no formula for the middle
arrow of (7).

## 5. A global vanishing over the angle

Fix a disk of center $x_0$ and radius $R$ contained in $\Omega$,
and $0<r<R$. Take $N$ sufficiently large that a closed disk
of radius $r'$ strictly between $r$ and $R$ at this center lies
in $\phi_N(\mathbb D)$. This holds for all late $N$ by uniform
convergence of the inverse charts. By (4), putting
$m(\theta)=ix_0\cdot e$, there are continuous choices
$p_\pm(\theta)\in\mathbb D$ with
$$
                   h(\theta,p_\pm)=m(\theta)\pm r' .
$$
Explicitly take $ip_\pm=\phi_N^{-1}(x_0\mp r' i e)$.
For fixed $N$ a ball of uniform positive radius about $p_+$
stays inside $\mathbb D$ with $h>m+r$, by compactness.

We show
$$
              \tau_{0,T}(\widetilde W)=0,\qquad T=\pi-2rs.      \tag{9}
$$
Take $M>\max_{\theta,p\in\overline{\mathbb D}}|h(\theta,p)|$.
For $s$ small, $U=\mathbf k$ for $t>sM$, and $V=0$ for
$t<\pi-sM$. Thus $\widetilde W\to U$ identifies the object
with the constant sheaf on the middle interval. For $t>\pi+sM$
both $U,V$ are constant of rank one. The arrow between them
is an isomorphism there, since $\widetilde W$ has compact support
by the smooth construction and properness of the homogeneous
kernel. Also $\widetilde W=0$ below $-sM$.

The intersection of the supports of $\widetilde W$ and
$T_T\widetilde W$ is consequently contained in
$$
                   I=\{(\theta,t):3\pi/4<t<5\pi/4\}
$$
for small $s$. To show (9) it suffices to work over $I$.
Indeed the internal derived Hom of the two objects has closed
support inside that intersection, so its derived global sections
are unchanged upon restriction to $I$. Here we use
ordinary sheaf morphisms, allowed by the full embedding of
positive representatives.

Factor the structural map at $T/2$. On $I$ its middle object
is the constant plateau $\mathbf k$, since $t-T/2$ is in the
middle interval above. Its first leg identifies with
$\widetilde W\to U=\mathbf k$ and its second leg with
$\mathbf k\to T_T U$, using $\widetilde W\to U$ and naturality
of the structural maps. The second leg is restriction from the
full open disk to the incidence set $t-T\ge s h$ in (7).
Indeed the structural maps for the half-line sheaves are
restriction maps and commute with $Rq_!$.

Separate $I$ into the relative closed set $Z$ and its open
complement $O$ by
$$
             Z=\{t\ge\pi+s(m(\theta)-r)\}\cap I .
$$

* On $Z$ the first leg vanishes. The map $U\to V$ has a left
  inverse there. Restrict the closed-disk incidence set to
  the graph of $p_-(\theta)$, which it contains on all of $Z$.
  This gives $V\to\mathbf k$. The composite from $U=\mathbf k$
  is the identity since it is so at the top of $I$ where the
  whole closed disk occurs. Here $Z$ is connected and coefficients
  are in $\mathbb F_2$. The triangle gives the vanishing.
* On $O$ the second leg vanishes. Here $t-T<s(m+r)$, so its
  incidence set misses the open ball chosen about $p_+(\theta)$.
  The restriction map factors through the proper-support direct
  image for the open disk with this open ball removed, shifted
  by two. The intermediate object is zero by base change. On
  each fiber the inclusion of the ball into the open disk
  induces an isomorphism on compactly supported cohomology.

For the inclusions $j:O\hookrightarrow I$, $i:Z\hookrightarrow I$
use the triangle
$$
         j_!\mathbf k_O\longrightarrow\mathbf k_I
                    \longrightarrow i_*\mathbf k_Z\xrightarrow{+1}.
$$
The first leg lifts through $j_!\mathbf k_O$ by the first
vanishing and adjunction. Its further composite is zero by the
second vanishing and adjunction. This proves (9) globally.

## 6. Passing to the limit

Combining (6) and (9), for every fixed sufficiently late $N$,
$$
                    B_N(s)\le\pi-2rs+O_N(s^2).
$$
Let $j\to\infty$ in (3) at fixed $s$ using [L298 §5](chordtime.md).
Then send $s$ down to zero, obtaining
$$
 \liminf_{s\downarrow0}\frac{\pi-B(s)}s
             \ge 2r-2\limsup_j\|Q_j-Q_N\|_\infty .
$$
Now let $N$ tend to infinity. Finally take the supremum over
the disks and $r<R$. This gives (1), including the asserted
scaling by area.

The estimate concerns the initial loss of lifetime. It does not
place the two sides on a common continuous family of rectangles
or bound the primitive oscillations at a collapsing contact.
