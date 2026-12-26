# The return around a thin annulus

Status: Proof draft

This supplement to [L299](chordcomponent.md) proves the following.
Suppose a Cauchy sequence of compact positive representatives on
the angular circle has nonzero covectors only at positive time
covector. Suppose there are summands of uniformly positive lifetime
on a subsequence whose reduced supports eventually lie in every
neighborhood of a null continuum $C$ in the angular cotangent
cylinder. If $C$ has at most two complementary domains on the
compactified cylinder, it separates the poles and the signed area
of its lower side is zero.

Use the **ordinary** Tamarkin category over a real translation coordinate
$t$ with coefficients in $\mathbf F_2$. Write D for Asano–Ike,
[arXiv:2201.02598v4](https://arxiv.org/pdf/2201.02598v4),
and AI for [arXiv:2412.21057v5](https://arxiv.org/pdf/2412.21057v5).
Use D §3.2's left projector representatives. Write $T_c$ for translation
forward by $c$ and $\tau_c$ for $\tau_{0,c}$, $c\ge0$.

## 1. Inputs and exact conventions

Suppose $P$ is a smooth-approximation summand on $S^1$, compact in
translation, with all nonzero covectors in $\tau>0$ and reduced support
in a compact subset of the indicated open spatial phase-space region.
These stronger full-sheaf hypotheses are available if $P$ is an actual
retract of the compact smooth restriction in [L298](chordtime.md). Indeed the
Lipschitz epigraph difference defining the round model has this strict
sign, smooth compact GKS actions preserve it, the circle restriction is
noncharacteristic, and microsupport and support of a retract are
contained in those of the original. The left projector commutes with
restriction in the spatial variable by base change for $!$. D (3.12)
identifies the category with a full subcategory, so a retract *in the
ordinary category* is already a retract of these representatives.

We use these facts.

* By D (3.20)–(3.27) and (A.7), compact Hamiltonian actions transport
  reduced microsupport and are equivalences preserving translations,
  their canonical arrows and distances. Use the unprojected kernel
  when tracking full covectors. On compact time-parameter intervals
  the action preserves compact support of a compact input and the strict
  sign above. The graph at $\tau=0$ is the identity and cannot create
  a nonzero output from a zero input. The action difference in (3.22)
  is bounded, so the full kernel vanishes outside the resulting time
  slab by local constancy there and the initial condition. Off a large
  spatial compact the graph is stationary and the kernel equals the
  initial identity there by absence of parameter covectors. Thus the
  composition is proper on the supports in question. See also
  [L237 §3](angleinterval.md). In particular a transported object
  vanishes off the spatial projection of a closed bound on its reduced
  support. On the complementary open set the sheaf is locally constant
  and vanishes far left.
* For a closed nonempty set $A$ bounding the reduced support,
  D Theorem A.2, (A.8), gives
  $$
  d(P,T_{-c}K^H_1 P)\le
    \int_0^1\operatorname{osc}\bigl(H_v(\phi^H_v A)\cup\{f(v)\}\bigr)\,dv,
             \qquad c=\int_0^1 f(v)\,dv .                         \tag{1}
  $$
  Here $H_v(\phi^H_v A)$ means the set of real values there.
  The theorem expressly permits this **restricted** oscillation,
  with the displayed minus sign. We only use constant $f$. There is
  no need to bound the oscillation of the exterior cutoff. D's distance
  uses honest two-arrow comparisons (Definition 3.6 and (3.15)–(3.16)).
  If the preceding convergence is in a weak distance, D (3.4) allows
  doubling costs, immaterial for convergence.

## 2. Neighborhoods and straightening

The cylinder is $T^*S^1$ with angle of period $2\pi$, momentum $p$,
form $dp\wedge d\theta$. Apply the following directly in the scaled
record coordinates $(\theta,p)=(\theta,-s h)$. Scaling changes
unsigned areas by $s$ and preserves nonvanishing.

Let $C$ be a compact null continuum in the cylinder. Choose connected
compact smooth neighborhoods containing it in their interiors and
contained in decreasing metric tubes of radius tending to zero.
Take the component containing $C$ of a regular superlevel of a smooth
cutoff equal to one near $C$. On the compactified cylinder (a sphere)
each complementary region of such a connected smooth neighborhood is
a disk. In each complementary domain of $C$ keep one marked point,
choosing a pole if present. If both poles lie in the same domain,
they eventually lie in the same complementary disk by a compact path.
Discard finitely many neighborhoods and fill all complementary disks
other than those containing the chosen marks. Marks in distinct domains
are in distinct disks. These filled neighborhoods remain inside a
fixed bounded band, since outside that band one can reach a pole.
Every point off $C$ eventually belongs to a retained complementary
disk by a compact path to its mark. Thus dominated convergence gives
area tending to zero.

With one complementary domain the result is a disk. With two, it is
an annulus. If both poles lie on one side, the annulus is contractible
in the cylinder. Its inner and outer bounding disks have areas
$A_-<A_+$ converging to the **same positive** area of the nonpolar
domain. If the poles are separated, both boundaries are essential.
Orient by increasing angular degree and write
$A_\pm=\int_{\partial_\pm}p\,d\theta$. By Stokes these are the
signed lower-side areas with the background half-band removed, as in
[L295 (6)](chordboxes.md). They converge to the same signed value
by dominated convergence. We will obtain a contradiction if that value is nonzero.
An essential annulus enclosing the zero-action level has no such
obstruction in general. In both cases $A_+-A_-$ is the annulus area.

One can straighten each region by a compact Hamiltonian diffeomorphism
of the cylinder, with no estimate on that preliminary cost.

* In the essential case choose a smooth isotopy of the two ordered
  boundary circles to $p=A_\pm/(2\pi)$. This is the usual smooth
  annulus isotopy (cut along the first boundary after straightening it
  and straighten the other in its side). At each time the two action
  integrals $I_-<I_+$ are strictly ordered by Stokes. Apply the affine
  correction $p\mapsto a p+b$ to the two moving circles with
  $a=(A_+-A_-)/(I_+-I_-)$ and $2\pi b=A_- -a I_-$. It is the
  identity at both ends. Both corrected curves now have constant
  action. Their normal velocities contracted with the area form are
  exact on the circles. Extend the prescribed Hamiltonian primitives,
  with D's sign, in disjoint moving collars and cut off.
* For one disk or two nested disks, take the target disk(s) in a
  cotangent chart $T^*I$, $I\subsetneq S^1$ an open interval identified
  by an increasing coordinate with $\mathbb R$. Use concentric round
  disks of the same respective areas in the resulting $T^*\mathbb R$.
  The cotangent lift of the coordinate preserves area. The disks are
  compact in the chart, regardless of their areas. Equivalently one
  may squeeze them in the angular direction and stretch in momentum.

  Here are details that ensure a Hamiltonian realization. First take a
  compact smooth ambient isotopy carrying the boundary circles to the
  targets. This uses smooth disk and annulus parametrizations and
  isotopy extension. One can first shrink the enclosing disk with its
  inner circle into a small chart, move it along a path, then arrange
  the nested disks in the target chart. Write $\Psi$ for its end map
  and $\omega$ for the area form. The difference
  $\Psi^*\omega-\omega$ has a compact primitive $\beta$ by zero total
  integral. Its integral over each original bounding disk vanishes,
  so $\beta$ is exact along each boundary. Subtract the differential
  of a compactly extended primitive on the two disjoint collars.
  Now the Moser flow for $\omega+u(\Psi^*\omega-\omega)$, using
  $\iota_{X_u}\omega_u=-\beta$, is tangent to both boundaries.
  Precomposing $\Psi$ by its time-one map gives a compact
  area-preserving end map still carrying the required disks.

  This end map is isotopic to the identity through compact
  area-preserving maps. Indeed take the compact smooth isotopy to it,
  and apply the same Moser correction to each slice, this time without
  boundary conditions and choosing the compact primitive linearly so
  both end corrections are the identity. Explicitly for a compact
  density $f(\theta,p)dp\wedge d\theta$ of integral zero take
  $F=\int_{-\infty}^p f(\theta,q)dq$ and a periodic $B$ with
  $B'(\theta)=F(\theta,+\infty)$, normalized at one angle. Then
  $F d\theta-d(\chi(p)B(\theta))$ works for $\chi$ transitioning
  from zero to one. Finally the contraction of the symplectic
  velocity with $\omega$ is closed and has zero period at the remote
  end, hence an ordinary primitive. Cut this Hamiltonian off near the
  swept compact disks with cutoff one on the trajectories. This
  avoids any compactly supported flux assumption.

## 3. Disk and essential annulus

Write $P'$ for the transformed object. In the disk or contractible
case $P'$ is supported over a compact subinterval of $I$ by §1. Put
$B=P'|_I$ in the line coordinate. Then $j_!B=P'$ for the chart
inclusion $j$, and extension by zero preserves comparisons since
it commutes with the translation projector and translation arrows.
After a comparison on the line, extend it by zero and undo the
preliminary Hamiltonian. No comparison of global kernels across the
chart boundary is necessary.

For a disk of radius $R$ use $H=3Rp$ on the line on the swept disk,
cut off in a slightly larger compact. In unit time the spatial support
moves from $[-R,R]$ into $[2R,4R]$. With $f=0$, (1) bounds the cost
by $6R^2$. All maps between the two representatives with any time
translation vanish by disjoint spatial supports. Thus
$\tau_c(P)=0$ for every $c>6R^2$.

For a straight essential annulus take $H=2\pi p$ on a neighborhood
of the closed band, cut off away from it. Its uncut motion there
is the base translation $\theta\mapsto\theta+2\pi v$ with zero
contact-time change. The full kernel movie applied to $P'$ has
parameter covector $\sigma=-2\pi\xi$ by D (3.21), where $\xi$ is
the angular covector. Pull back by
$(\theta,t,v)\mapsto(\theta+2\pi v,t,v)$. Every parameter covector
now vanishes, including at $\tau=0$ by the strict hypothesis.
Thus the pulled-back movie is constant in $v$ by KS Prop. 5.4.5,
as applied in D (A.21)–(A.22). The return is $P'$ with **no**
cohomological or real translation shift. Using in (1) any
$c\in[A_-,A_+]$ gives
$$
                        d(P,T_{-c}P)\le A_+-A_- .                \tag{2}
$$

## 4. Contractible annulus and the one-dimensional harmonic return

In the straightened line chart take
$H(x,p)=\pi(x^2+p^2)$ near the annulus with a compact cutoff.
One unit of time gives a clockwise turn by $2\pi$.
Its values on the annulus are exactly $[A_-,A_+]$. Its action at
the end on $B$ is $B[2]$. This is the one-active-coordinate content
of AI Lemma 3.8 and Remark 3.9. In particular, the grading shift is
in the **ordinary** category and is not a real translation. Thus
by (1), extension by zero and undoing the preliminary chart,
$$
                      d(P,T_{-c}P[2])\le A_+-A_- ,
                        \qquad A_-\le c\le A_+ .                 \tag{3}
$$

Here is a direct proof of the shift including the cutoff issue,
so one need not assume that AI's two-dimensional kernel has already
been separated into an active and a passive kernel. On the line use
the integral transform $\mathcal A$ with translation convolution
kernel $\mathbf k_{\{t\ge x y\}}$ from $x$ to $y$ and spatial $!$
pushforward. Then
$$
 \mathcal A^2\simeq(-\mathrm{id})^*[-1],\qquad
 \mathcal A^{-1}\text{ has kernel }\mathbf k_{\{t\ge-xy\}}[1].
$$
Indeed the composite kernel integrates
$\mathbf k_{\{t\ge(x+z)y\}}$ in $y$, since convolution of two closed
right rays gives the ray at the sum. For $x+z\ne0$ the closed
half-line has vanishing compact cohomology. On $x+z=0$ the whole
line contributes $[-1]$ for $t\ge0$. Base change for $!$ and the
closed support triangle give this identity of sheaves. The remaining
right ray acts as the identity on left projector representatives.

These transforms preserve compact positive inputs with the strict
sign, also in smooth-parameter movies with compactness over compact
parameter intervals. For the first transform the nonzero covector
relation in normalized coordinates is
$(x,p)\mapsto(y,p')=(p,-x)$, with passive parameter covectors
unchanged. This follows from the conormal of $t=xy$ and the proper
image estimate, since over compact output data the spatial input
and its time are compact and the remaining time is their difference
from the output time. The tensor product is noncharacteristic since
the kernel has positive output time covector at all nonzero
directions. No nonzero direction at $\tau=0$ is created.
The normalized input momenta are bounded by compactness and
the strict sign (normalize full covectors to unit length first).
Thus the output has no nonzero covectors outside a bounded spatial
range. It is zero there by local constancy and vanishing at
sufficiently negative time for each fixed spatial output. On a
bounded spatial range the output vanishes also for sufficiently
positive time, since it then integrates the full compact input,
whose compact cohomology vanishes by the Morse lemma for $-t$.
The same argument works on parameter slices, which are
noncharacteristic by the strict sign. The inverse transform is
handled identically. All operations commute with the left projector.

For $0\le\theta\le\pi/2$ set $a=\sin\theta$,
$b=\tan(\theta/2)$ and let $V_b$ be the sheaf translation
$t\mapsto t+b x^2/2$. Consider the actual movie
$$
              B_\theta=V_b\mathcal A^{-1}V_a\mathcal A V_b B ,
$$
defined with $\theta$ passive in the transforms and on a slightly
extended parameter interval. At zero this is $B$. If the initial
spatial covector is $(x,p)$, set $P_0=p-bx$. The final point is
$$
   z=x+aP_0=x\cos\theta+p\sin\theta,\qquad
   p'=P_0-bz=p\cos\theta-x\sin\theta .
$$
The normalized parameter covector is
$$
       -\tfrac12\{b'(x^2+z^2)+a'P_0^2\}
                  =-\tfrac12(x^2+p^2).
$$
The first equality records the three vertical translations, and
the second follows from $b'=1/(1+\cos\theta)$ and $a'=\cos\theta$.

Apply the inverse compact GKS motion for angle $\theta$ to this
movie, using the Hamiltonian $-(x^2+p^2)/2$ on the swept annulus.
The parameter covectors of the two factors add and cancel by
D (3.21) and the displayed formula. This composition with common
parameter is noncharacteristic because the kernel has no nonzero pure
parameter covector, and at $\tau=0$ it is the identity graph while
the input has the strict sign. The compact support argument of §1
gives properness. The resulting movie is therefore pulled back from
its initial slice by KS Prop. 5.4.5. This identifies $B_\theta$
with the **cutoff** forward action on this input.

At $\theta=\pi/2$, $a=b=1$. The middle transform
$\mathcal A^{-1}V_1\mathcal A$ has kernel
$\mathbf k_{\{t\ge-(x-z)^2/2\}}[1]$, by integrating the inequality
$t\ge(x-z)y+y^2/2$ over a closed interval, possibly a point.
The two outer translations change the threshold to $xz$.
Thus the quarter turn acts by $\mathcal A[1]$ on every such input.
The annulus is invariant, so four iterations give
$\mathcal A^4[4]=[2]$ by the preceding square calculation.
This proves (3) without any global noncompact oscillator claim.

## 5. The escape needs only a single fixed approximation

Suppose $P_j$ are summands on arbitrarily late approximations with
lifetime uniformly bounded below by $L>0$. By the Cauchy property,
choose **one** compact-time approximation $B_0$ such that for all
late $j$ a round trip on the full restriction through $B_0$ costs
$\alpha_j<L/8$. Precompose by inclusion and postcompose by
translated projection. Naturality gives
$$
 P_j\xrightarrow{a_j}T_{p_j}B_0\xrightarrow{b_j}
              T_{\alpha_j}P_j,\qquad b_j a_j=\tau_{\alpha_j}(P_j).
                                                                    \tag{4}
$$
No bound on the time support of $P_j$ is needed here.

In (2) or (3) choose $c_j\to c_*\ne0$ and write $q=0$ or $2$
for the return shift. For a fixed positive integer $N$, by iteration
and the triangle inequality,
$$
        d(P_j,T_{-Nc_j}P_j[Nq])\le N(A_{+,j}-A_{-,j})\to0 .
$$
Choose $N$ so large that $N|c_*|$ exceeds the width of a closed
time slab supporting $B_0$ by more than $2L+1$. For all large $j$
take a comparison
$$
 P_j\xrightarrow{f_j}T_{v_j-Nc_j}P_j[Nq]\xrightarrow{g_j}
         T_{\eta_j}P_j,\qquad
 g_j f_j=\tau_{\eta_j}(P_j),\quad 0\le v_j\le\eta_j<L/8 .
$$
Insert (4) once before $f_j$ and once between $f_j$ and $g_j$,
translating and shifting subsequent maps accordingly. The composite
is $\tau_{2\alpha_j+\eta_j}(P_j)$ by naturality. Its middle portion
is a map
$$
             T_{p_j}B_0\longrightarrow
               T_{p_j+\alpha_j+v_j-Nc_j}B_0[Nq].
$$
This is zero by disjoint closed time supports in the ordinary
full subcategory (D §3.2), regardless of the grading shift.
This contradicts the lower bound $L$. The same obstruction for
disks was obtained directly in §3.

The only exceptional essential case is signed action zero. See [L299](chordcomponent.md) for reversal in that case. Neither the real
escape nor this proof applies after passing to translation modulo
the enclosed area.
