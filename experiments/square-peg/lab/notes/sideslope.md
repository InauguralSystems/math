# The derivative gives the other side on the original Jordan curve

Status: Proof draft

## 1. Statement

For every Jordan curve of diameter $D$, with $A$ the area of its **closed**
domain, there is a Lipschitz function $B:[0,D]\to[0,A]$ with
$B(0)=A$ and $B(D)=0$ as in [L300](sideintegral.md), with this
additional property. At **every** differentiability point $0<s<D$
with $B'(s)\ne0$ there is an inscribed rectangle of sides
$$
                         s,\qquad |B'(s)|.                       \tag{1}
$$
More precisely the choice $Y_0(s)=|B'(s)|$ at differentiability
points, extended by zero, is measurable and
$$
                      \int_0^D Y_0(s)\,ds\ \ge\ A .
$$
Every positive value of this function is a genuine companion.
The inequality follows at once from the endpoints and absolute
continuity. In particular $B'(s)=s$ or $B'(s)=-s$ suffices for a square.

There is also a statement about the exceptional points. On any
compact subinterval of $(0,D)$ where $B>0$ and there is **no square side**, a
finite partition suffices so that on each open piece one of
$$
                       B'<-s,\qquad -s<B'<s,\qquad B'>s         \tag{2}
$$
holds at every differentiability point there. The inequalities
are locally separated from equality. Switches at the partition
points can occur by corners. There is no bound here on the number
of pieces as the left endpoint tends to zero.

We prove a selection rule for the actual signed slopes, adapting
[L238](splitangle.md) to the **death** of a structural map in real
time. In particular, (1) does not follow by simply taking a
uniform limit in the smooth derivative formula. A limit of slopes
oscillating between separated sets could fill the gap.

## 2. Choosing the smooth models

Rescale first to $A=\pi$. We use [L298](chordtime.md) and
[L300 §2](sideintegral.md) with the same references D, GKS and
KS. We need smooth Jordan curves $\Gamma_j$ of area $\pi$ converging
as traversals, with real-time displacement objects $E_j$ Cauchy in
interleaving distance. Their normalized momenta have a common
bound by the fixed ball containing the curves and their domains.
For null traces we may use L298 directly. Here is a construction
that includes positive-area traces and uses no limiting area chart.

Place the origin inside the curve. Write $\gamma_a$ for the
exterior conformal levels of L300 §4 on circles of radius $1+a$,
$0<a\le a_0$, with positive angle parameter $v$. Write $A_a$ for
their enclosed areas. The levels move strictly outward, so
$A_a'>0$ and $A_a\downarrow\pi$ as $a\downarrow0$. In a fixed
annulus containing all these levels for small $a_0$, use the maps
$$
           C_a(r,\theta)=(\sqrt{r^2-(A_a-\pi)/\pi},\theta).
$$
The origin has positive distance from the annulus, and $a_0$ can
be chosen so the square root is positive. The corrected curves
$\eta_a=C_a\gamma_a$ still converge uniformly as traversals.
The maps preserve $d(r^2/2)\wedge d\theta$. Integrating
$(r^2/2)d\theta$ around the corrected curve gives area $\pi$,
using winding one.

For the normal motion, write $\omega=dx\wedge dy$. In the same
coordinates
$$
 \omega(\partial_a\eta_a,\partial_v\eta_a)
   =\omega(\partial_a\gamma_a,\partial_v\gamma_a)
                             -\frac{A_a'}{2\pi}\partial_v\theta_a ,
$$
where $\theta_a$ is a continuous lift on one traversal.
The first term is positive and integrates to $A_a'$. The lifts
have uniformly bounded oscillation, by uniform convergence to a
traversal avoiding zero. Thus the left side has integral zero
and its periodic primitive starting at zero has absolute value
at most $C A_a'$. There is no bound required on the total
variation of the angles.

Use this primitive as the Hamiltonian on the curve, with convention
$\iota_{X_H}\omega=dH$. Extend it constantly in a moving normal
collar and cut off there with values between zero and one for the
cutoff. On the open parameter range the radii can be taken smooth
and positive using local tubular radii and a smooth minorant.
On every closed parameter segment the result is a smooth isotopy
in a fixed ball with the required normal velocity. The tangential
difference only reparametrizes the curves. Start at $a_0$ with
a smooth chart as in L300 §2, and follow this isotopy backwards.

For the two physical factors use $H_a(R)-H_a(V)$ as in L300,
with a fixed compact cutoff equal to one on the whole swept set,
in the linear coordinates there. On a segment $[a,b]$ its
integrated oscillation is at most $4C(A_b-A_a)$. Quantize
successive segments starting from the fixed smooth model. D
Theorem 5.11 and translation linearity give interleaving distances
tending to zero on tails. Equivalently take a decreasing sequence
$a_j\to0$ and compose successive kernels, bounding distances by
summing the telescoping costs. The smooth conclusions of L298
hold at each stage, including the action calculation along the
composed graphs. This proves the required Cauchy property.

Write $W_j(s)$ for the restriction of $E_j$ to the angular circle
of radius $s$ and $B_j(s)$ for its lifetime. The same comparisons
work at every $s$, so $B_j$ converge uniformly to some $B$ with
all the conclusions of L300 (1)–(2), by its smooth argument and
compactness. We do not assume strict positivity of $B$ on $(0,D)$.
In the case of the null-trace models of L298 it follows there.

## 3. The parameter and the sign

For $s$ in an open bounded interval of positive lengths take the
family $W_j$ by polar pullback. Use
$$
            V_j=Rq_*\operatorname{Hom}^{\star}(W_j,W_j)
$$
over $(s,t)$, using the **same** $s$ in both slots and forgetting
angle by $q$. The translation difference is $t$. Put
$e=e^{i\theta}$, $u=R-V$, $m=(V+R)/2$, $h=m\cdot e$ and
$z=m\cdot ie$ as in L300. At each nonzero covector
$(s,t;\sigma,\tau)$ of $V_j$,
$$
 \begin{gathered}
 \tau>0,\quad P=\sigma/\tau=z_{\rm out}-z_{\rm in},\\
 u_{\rm in}=u_{\rm out}=s e,\quad h_{\rm in}=h_{\rm out},\quad
 t=\Lambda_{\rm out}-\Lambda_{\rm in} .                         \tag{3}
 \end{gathered}
$$
Here the two ordered chords are on $\Gamma_j$, with $\Lambda$
the **real** action of [L298 (4)](chordtime.md). Thus $|P|\le M$
for a common constant $M$ larger than the diameters. For $P\ne0$
we have a genuine rectangle of sides $s,|P|$.

Indeed the normalized covectors of $W_j$ have components
$(z,-s h,1)$, from $p=-im$. Repeat the calculation of L298 §6
with the $s$ component retained. In the internal Hom with input
time $r$ and output time $r+t$, the two time entries before
subtraction are $(0,\tau_1)$ and $(\tau_2,\tau_2)$ in coordinates
$(t,r)$. There is no common nonzero covector. Forgetting $r$ and
angle requires equal time entries in $r$ and equal angular momenta.
Projection is proper on the common support by compactness on
closed parameter intervals. The difference in $s$ gives (3).
Restriction commutes with this formula as in
[L237 §3](angleinterval.md). For the slice inclusion $i$, use
$i^! R\mathcal Hom(F,G)=R\mathcal Hom(i^*F,i^!G)$,
cancel the two codimension shifts since $G$ and the internal Hom
have no nonzero pure parameter covectors, and apply proper base
change. The argument allows both inputs to vary.

At a fixed $s$ write
$$
 Q_{j,s}^k(t)=H^k R\operatorname{Hom}(W_j(s),T_{-t}W_j(s)).
$$
By L298 §6 these are the level groups with supports in
$[t,\infty)$ of $V_j|_s$, with maps lowering $t$. Set
$D_j(s,t)=H^{-1}((V_j)_{s,t})$. By the
[right-germ calculation](germ.md) §§1, 3,
$$
        D_j(s,t)=\mathop{\rm colim}_{\epsilon\downarrow0}
                                      Q_{j,s}^0(t+\epsilon).   \tag{4}
$$
Indeed the line sheaf has compact support and no negative
covectors, so its whole-line sections agree with those on a far
right ray and vanish. The shift in (4) is from the local
cohomology triangle. The vertical stalk maps are the germ maps.
For $t<0$ the structural element, obtained from the identity at
level zero, defines a class also in (4). With $c_j=-B_j$ this
class is nonzero for $c_j(s)<t<0$ and zero for $t<c_j(s)$.
The strict inequalities avoid any convention at death.

## 4. Finite rank on the circle

At fixed $s>0$ the maps $Q_{j,s}^k(t_2)\to Q_{j,s}^k(t_1)$
for $t_2>t_1$ have uniformly bounded rank for large $j$. As in
[L235 §1](attain.md), compare in both slots to a fixed late
model $W_m(s)$. The comparisons from precomposition and
postcomposition cost the sum of the two interleaving legs in
each direction. The composite is the structural map by
naturality. Take this sum below a quarter of the gap and pad
to a quarter gap each way. All maps then factor through the
same middle half-gap of the fixed model. Thus it suffices to
prove finiteness for one smooth model at any fixed gap.

**Generic displacement.** For a dense set of nonzero displacements
$u$, $E_m|_u$ is a compactly supported constructible complex on
the time line with finite-dimensional stalks. Indeed take regular
values of the difference map on the two clocks, avoiding also
the image of the original antipodal pairs under the new difference
map, a smooth curve image. They give finitely many local sheets
over a neighborhood, by properness. Their times can be made
distinct, since their gradients $-p$ differ at equal times for
distinct pairs. At a sheet the positive conormal is simple. On
the round model this holds on the two smooth graphs away from
radius two, and simplicity is preserved under quantized contact
transformations (GKS §§1.9–1.10, KS §7.5).

Near one of the separated graphs straighten its time
to zero. The only possible nonzero covectors are positive normals.
Locally this is a pullback from the straightened time line by
the constant family criterion of D (A.21)–(A.22). The graph stalk
agrees with the one above by absence of the negative normal,
and the fiber of the map to the lower stalk is the normal Morse
group, one shifted copy of the field by simplicity. Starting below
compact time support gives finiteness on every band and graph at
the chosen displacement.

**Small arcs.** On a sufficiently short open angular interval $I$
one can choose such a $u$ with $\sup_I|s e-u|<\delta$. Pull
$E_m$ back along $(\theta,t,v)\mapsto((1-v)s e+vu,t)$. All
nonzero covectors have $\tau>0$ and $|\sigma_v|\le C\delta\tau$
by the momentum bound. Hence by D Proposition 3.9 and (3.4)
the restriction of $W_m(s)$ to $I$ is interleaved with the
constant family of $E_m|_u$ at arbitrarily small cost as
$\delta\to0$. The Hom groups for that family at any one level
are finite-dimensional, by contractibility and the finite line
stratification. Thus on sufficiently short arcs the two-slot
comparison gives finite rank across a prescribed positive gap.

**Gluing.** For $h>r>l$ cover the circle by two opens $U,V$
each a finite disjoint union of arcs sufficiently short for
both gaps. One can use alternately colored slightly enlarged
mesh intervals. Their overlaps are also such arcs. At each
level $t$ Mayer–Vietoris for the internal Hom gives the natural
exact sequence, with subscripts denoting angular restrictions,
$$
 Q^{k-1}_{U\cap V}(t)\longrightarrow Q^k(t)
                  \longrightarrow Q^k_U(t)\oplus Q^k_V(t).
$$
The image from $h$ in the middle group at $r$ projects to a
finite-dimensional space on the right. The kernel on this
image comes from the left group at $r$, whose image on lowering
to $l$ is finite-dimensional. This proves finite rank across
$h>l$. Together with (4) it also proves uniform finite rank for
maps between vertical stalks across a fixed gap, by factoring
through two intermediate levels.

## 5. A missing slope

Fix $s_*>0$ with $t_*=-B(s_*)<0$. Suppose that on a subsequence
a box about $(s_*,t_*)$ has no normalized microsupport slopes
$P\in[b_-,b_+]$ for some $-M<b_-<b_+<M$. Put
$I_1=[-M,b_-]$, $I_2=[b_+,M]$. We show that near $s_*$,
$B$ is a selection among finitely many functions, each having
all its secant slopes in one fixed $I_i$.

Use the two-parameter construction of [L238 §4](splitangle.md)
on $V_j$. For convenience one can first pull the $s$ interval
back by a smooth map from the line equal to the identity on
the working box and constant near both infinities. It preserves
the positive time sign. The Hamiltonians $-P\chi(P),-\chi(P)$
with spatial cutoffs use a smooth compactly supported $\chi$
zero near $I_1$ and one near $I_2$. The proof there only uses
the bounded slope range and the gap. It gives a sheaf on two
copies of a common smaller box, equal on the diagonal to $V_j$,
with nonzero covectors in just one factor at a time and there
in the cone of positive multiples of $(v,1)$ for $v\in I_i$.
In particular the [exact rectangle](rectglue.md) applies with
orders $x\preceq_i y$ if $t_x+v s_x\le t_y+v s_y$ on $I_i$.
Stalks map from higher to lower points. Use $\preceq$ when
both orders hold.

We need a **higher** fixed stalk because we are following a
class down to its death. Take small $\kappa>0$ with
$t_*+6\kappa<0$ and the needed vertical range inside the box.
Put
$$
 x_0=(s_*,t_*+4\kappa),\quad x_1=(s_*,t_*+2\kappa),\qquad
 T=[t_*-\kappa,t_*+\kappa].
$$
On a sufficiently small fixed closed neighborhood $N$ of $s_*$
we have $M|s-s_*|<\kappa/2$ and $|c_j(s)-t_*|<\kappa/2$ for
all late $j$. Thus for $x=(s,t)$ in $N\times T$,
$$
           x\preceq x_1\preceq x_0\preceq (s,t_*+5\kappa).
$$
Use algebraic duals over $\mathbb F_2$. Set
$$
 L_j(x)=\operatorname{im}(D_j(x)^*\to D_j(x_0)^*),\qquad
 U_j=\operatorname{im}(D_j(x_1)^*\to D_j(x_0)^*).
$$
Then $L_j(x)\subset U_j$ and the cardinalities of $U_j$ are
uniformly bounded by §4 and the finite field.

For $t'<c_j(s)<t''$ in $T$,
$$
                      L_j(s,t')\subsetneq L_j(s,t'').           \tag{5}
$$
Indeed bring the structural class at $(s,t_*+5\kappa)$ down
to $x_0$. From there its images at the two test levels are zero
and nonzero respectively, since by the order diagrams these
are the same compositions as on the vertical line. Take a
linear functional detecting the latter class. Its image at
$x_0$ cannot come from the lower level.

Let $L_j^1(x),L_j^2(x)$ be the images at $D_j(x_0)^*$ of the
duals in degree $-1$ from the two mixed corners $(x,x_0)$ and
$(x_0,x)$. Exactness at the middle of the rectangle triangle,
followed by exact algebraic duality, gives
$$
                   L_j(x)=L_j^1(x)\cap L_j^2(x).                \tag{6}
$$
In fact representatives of the same functional in the two
middle terms have difference zero at the top, so they lift as
a pair from the dual of the bottom. Finite dimension is needed
only for $U_j$.

For each $v\in U_j$ let $f_{j,v}^i(s)$ be the infimum of
$t\in T$ with $v\in L_j^i(s,t)$, taking the top endpoint if
empty. Membership is upward closed. By (6) the joint threshold
is the maximum of the two individual thresholds, also when it
is an endpoint. By (5) and finiteness $c_j(s)$ must equal one
of the joint thresholds. Otherwise all memberships would agree
just below and just above $c_j(s)$. Thus $B_j$ selects one of
the functions $-f_{j,v}^i$.

Each $f=f_{j,v}^i$ is $M$-Lipschitz. For $s<s'$ a witness at
$(s,t)$ transports upward to $(s',t-\min I_i\,(s'-s))$ when
that level belongs to $T$, and in reverse use
$(s,t+\max I_i\,(s'-s))$ starting at $(s',t)$. Below the bottom
one can raise the target to the bottom, and above the top the
upper bound on the infimum is automatic. Empty membership
gives the automatic upper bound when it is the source. This
gives the Lipschitz bounds, and for both values interior,
$$
 \min I_i\,(s'-s)\le f(s)-f(s')\le\max I_i\,(s'-s).
$$
Pass to a subsequence with common list sizes and uniform
limits by Arzelà–Ascoli. The limit $B$ selects among the
negatives of these limits. Discard formulas differing at
$s_*$ from $B(s_*)$ and shrink the neighborhood so the
remaining thresholds are interior. This proves the finite
selection assertion.

## 6. Selection and switches

Suppose $B'(s_*)=p\ne0$ at an interior point. Since $B\ge0$ we
have $B(s_*)>0$. In fact on all sufficiently late models one
can choose pairs as in (3) with
$$
            (s_j,t_j,P_j)\to(s_*,-B(s_*),p).                    \tag{7}
$$
Otherwise a box and a closed interval with $p$ in its interior
are missed along a subsequence, giving the gap in §5. Here
$|p|\le D<M$ by L300. One of the finitely many formulas of §5
recurs on a sequence approaching $s_*$ and agrees at $s_*$
by continuity. The derivative belongs to its closed secant
range, a contradiction. This proves (7). Compactness of the
vertices and nonzero limiting sides now give (1).

At any positive $s_*$ with $B(s_*)>0$ admitting no square of
side $s_*$, compactness gives both gaps about $s_*$ and $-s_*$
in (3). For either gap the difference of any two formulas of
opposite kinds is strictly monotone. Thus on a sufficiently
small neighborhood there are no crossings of opposite kinds
except possibly at the center. Continuity and finiteness force
a single kind on each open side, with slopes separated from
the missing value. Shrink to keep the separation also from
the varying $s$ or $-s$. Apply this to both gaps. On a compact
interval as in §1 a finite subcover gives the partition (2),
by subdividing also at the finitely many centers.

Finally undo normalization as in L300 §4. In (7) the lengths
and signed slopes scale together, and the time difference and
lifetime both scale as area. The argument leaves open a jump
past either square slope at a nondifferentiability point.
