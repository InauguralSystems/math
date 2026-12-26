# Strict decrease on the full interval of side lengths

Status: Proof draft

## 1. Statements

For a Jordan curve $\Gamma$ of **trace area zero**, enclosing
area $A$ with diameter $D$, the lifetime $B$ of
[L298](chordtime.md) is **strictly decreasing** on $[0,D]$.
In particular for the selected companion
$y(s)=-B'(s)$ when differentiable, zero otherwise, we have
$$
                \int_a^b y(s)\,ds=B(a)-B(b)>0
                      \qquad(0\le a<b\le D).                    \tag{1}
$$
By [L301](sideslope.md) every positive value gives an actual
rectangle on $\Gamma$ with sides $s,y(s)$. Thus in every
open subinterval a positive measure of lengths are attained,
with companions uniformly bounded away from zero on some
positive-measure subset. No regular arcs or dimension estimates
are required.

The proof will also give a comparison for nonnegative smooth
functions $g(u)$ on displacement space vanishing at zero. Use
$G_g E=T_{-g(u)}E$ and the limiting level $\lambda[g]$ from
[L307](sideextension.md) with this time shift. We can arrange
bounded derivatives by a cutoff outside a fixed ball containing
all displacement supports in its interior. When $g_1\ge g_2$
the levels are ordered the same way. Suppose that for each
$i=1,2$ we have a closed set $K_i$ such that at every $u$
outside $K_i$ either

* $g_i$ is locally constant there, with value
  zero or $A$, or
* $u\ne0$ and there are no two ordered chords of $\Gamma$ of
  displacement $u$ with normalized momenta satisfying
  $p_{\rm in}-p_{\rm out}=\nabla g_i(u)$, where
  $p=-i(V+R)/2$ for the chord $V\to R$.

If $K_1,K_2$ are disjoint and both levels are in $(0,A)$, then
$$
                          \lambda[g_1]>\lambda[g_2].             \tag{2}
$$
Only a neighborhood of the closed displacement support matters
in these alternatives. We use the area chart for the null trace
in this strict comparison. The monotonicity for arbitrary Jordan
curves is separate, in [L312](sideoutside.md).

## 2. Consequence of the comparison

Normalize $A=\pi$ for the proof. Suppose $B$ is constant on a
nontrivial interval. Its value there is in $(0,A)$ after taking
an interior subinterval, by L298 for positivity and
[L303](sideinitial.md) and L312 for the strict upper bound.

Take two disjoint closed radial bands of positive width inside
that interval. Choose $g_i$ increasing smoothly from zero to
$A$ across the $i$th band, zero before it and $A$ after it.
Take the first band at smaller radii, so $g_1\ge g_2$. Both
levels equal the constant value of $B$. Indeed the disk upper
bound of L307 §2, at any radius before the transition where
the profile vanishes on the disk, gives the upper inequality.
At a radius beyond it, the circle test of
[L309 §2](sideratio.md) gives the lower inequality, since the
profile there equals $A$. In both tests take radii still
inside the interval. The proofs apply first on the smooth
models and then by convergence. This contradicts (2) and
proves strictness once we establish the comparison. Now (1)
follows by absolute continuity, as in L312.

## 3. Endpoint classes

Use the ordinary positive representatives of L298 with the
same references D and GKS. Write $E$ for the limiting object.
For $0\le c<A$ the witness test for $g$ can be written as
$$
 M:E\to T_cG_g E,\qquad
       \big(E\xrightarrow{M}T_cG_g E\longrightarrow T_cE\big)
                       =\tau_{0,c}(E),                          \tag{3}
$$
where the second arrow pads by $g(u)$. On smooth models this
is equivalent to the central test by L309 (5). On the limit
take (3) as the test. Its infimum, with $A$ for an empty test,
is $\lambda[g]$. Indeed putting an interleaving in the two
slots, as in L307 §2, takes (3) to (3) with the sum of the
costs added to $c$, by naturality of padding. For variable
translations naturality follows from the epigraph convolution
description in L307. This works in either direction. The
infima therefore converge by L298. Padding from $g_1$ to $g_2$
also takes (3) to (3), including at the level itself.

At an interior infimum $c$ a witness exists. The positive-gap
ranks for $R\operatorname{Hom}(E,T_zG_gE)$ are finite in every
degree. Indeed use [L310 §3](ratioderivative.md) with the smooth
time shift $g$ instead of $k\psi$. On small boxes over a fixed
smooth model its normalized momentum changes by the bounded
$\nabla g$, and on generic fibers it is still just a translated
constructible complex. The comparison to one such model works
on the limit itself. Use the same argument with $g=0$.

For $z_n\downarrow c$ strictly, $z_n<A$, the level complex
at $c$ is the homotopy inverse limit at $z_n$, by the open-ray
argument of [L305 §4](sidemin.md). Finite rank implies stabilization
of the images in each fixed group and removes the derived
inverse limit term. The affine spaces of witnesses at $z_n$
also have stabilizing images at each earlier stage, since the
images from the next stage lie in a finite-dimensional space.
They are nonempty by upward closure. Take a compatible sequence
as in [L235 §2](attain.md). The resulting class satisfies (3)
by the same inverse limit calculation for $g=0$.

This class is **not** in the image from strictly smaller shifts.
If it were, the preimage at a smaller positive shift would
already have to be a witness. Indeed its padded image in the
self-Hom maps to the nonzero structural class at $c$, and
the self-Hom in degree zero at the smaller shift is spanned
by the structural map, by L312 §2. The same argument applies
after pushing a witness to any ordered test at the same level.

## 4. Locating the endpoint while retaining input time

Here is a direct form of the local argument for this ordinary
category. Write $X=\mathbb R^2$ for the round displacement plane.
Let $F=E_0$ be the compact round strip, and let $H$ be positive
with every nonzero covector having $\tau>0$ and with bounded
normalized spatial momenta. We do not require $H$ compact in
time. Form the complex
$$
 \mathcal D(H)=\operatorname{cofib}\left(
    \mathop{\rm colim}_{\epsilon\downarrow0}
         R\operatorname{Hom}(F,T_{-\epsilon}H)
              \longrightarrow R\operatorname{Hom}(F,H)\right).
$$
This is naturally the global sections of a sheaf on
$X\times\mathbb R_t$ supported at points where $F,H$ have
a common positive covector with that base point.

Indeed on $(x,t,r)$ put $p(x,t,r)=(x,t)$ and
$q(x,t,r)=(x,t+r)$. Define
$$
           W=R\mathcal Hom(p^*F,q^!H),\qquad
           Z(H)=\big(R\Gamma_{\{r\ge0\}}W\big)|_{r=0},
$$
using the local support functor before restriction. The level
at shift $-\epsilon$ is the complex of global sections of $W$
with support $r\ge\epsilon$ by the half-line adjunction in
L298 §6. The projection to $r$ is proper on the support of $W$
because $(x,t)$ lies in the compact support of $F$. Taking
the cofiber and using proper base change gives
$$
                    \mathcal D(H)\simeq R\Gamma(Z(H)).            \tag{4}
$$
In detail, on the line the cofiber for a fixed $\epsilon>0$
is sections on $(-\infty,\epsilon)$ with support in $[0,\epsilon)$.
One may restrict the open interval to $(-\epsilon,\epsilon)$
by excision. The filtered colimit is the stalk at zero of
local sections with support $r\ge0$. Local support in the
inverse image of this half-line commutes with direct image
by the open complement triangle. All these descriptions
commute with maps of $H$.

At a point of the support of $Z(H)$ one must have $dr$ in
the microsupport of $W$ at $r=0$ by the local test and
closedness. The two inputs to the internal Hom have covectors
of the forms $(\xi,\tau,0)$ and $(\xi',\tau',\tau')$.
They cannot coincide except at zero, so D Proposition 2.4(ii)
bounds the result by their difference. To give $dr$ requires
$\tau'=\tau=1$ and $\xi'=\xi$. This proves the assertion.
Consequently if the projected match sets in $(x,t)$ for two
targets are disjoint then **any** morphism of the targets
induces zero on (4). Indeed the map of the sheaves $Z$ between
disjoint closed supports is zero.

## 5. The inverse chart removes the constant parts

Use the limiting inverse equivalence $\mathcal R$ of L298 §§3–4,
so $\mathcal R E\simeq F$. Let $\Psi$ be the spatial phase
space change from that proof, taking the closed reduced support
of $F$ to that of $E$. For $0<c<A$ put
$$
                        H_g=\mathcal R T_c G_g E.
$$
We claim that a common positive covector of $F,H_g$ at
$(x,t)$, normalized to spatial momentum $\xi$, must have
$$
               \Psi(x,\xi)=(u,p),\qquad u\in K                  \tag{5}
$$
under the alternatives of §1 with $g,K$ in place of $g_i,K_i$.

For any input $Y$ of compact closed reduced support with only
strictly positive time component on nonzero covectors and
bounded normalized momenta, the closed reduced support of
$\mathcal R Y$ is contained in the inverse image of that of
$Y$ under $\Psi$. The full strict sign still holds. This is the
inverse telescope argument of L298 §4. Use the smooth inverse
kernels acting on the **fixed** $Y$, then the shifted homotopy
colimit, with a common compact bound by uniform convergence
of the inverse maps. Time support need not be uniform or
bounded. The assertion applies to $T_cG_g E$ by the time
diffeomorphism, and to cones of arrows between such inputs
by the triangle estimate.

Consequently at a match $(u,p)$ lies in the closed reduced
support of $E$, and so does $(u,p-\nabla g(u))$. This excludes
the second alternative of §1 by L298 §4. For the first, suppose
$g$ equals $a\in\{0,A\}$ on a neighborhood of $u$. There is a
comparison between $G_gE$ and $T_{-a}E$ whose cone vanishes
there. For $a=0$ use padding to $E$. For $a=A$ one may use
$G_{\max(g,A)}E$ as a common source, padding to both targets.
To avoid a nonsmooth maximum, on a smaller constant neighborhood
take a smooth common majorant equal to $A$ there. For example
use a smooth cutoff supported in the constant neighborhood
to interpolate from $A$ there to a global upper bound on the
compact spatial support elsewhere. Both arrows are isomorphisms
on the smaller neighborhood.

After $T_c$ and $\mathcal R$ each comparison cone has closed
reduced support missing $(x,\xi)$ by the preceding estimate.
Thus a match would require the same covector, including its time,
on $F$ and on $T_{c-a}F$. This is impossible. Over $x\ne0$ a
given spatial momentum of the round object has only one time.
At zero the only times are $0,A$. The shift $c-a$ is neither
zero nor $\pm A$. This proves (5).

Finally a fixed $(x,t)$ on the round object with $x\ne0$
determines the normalized momentum uniquely by L298 §2,
including the common zero momentum at radius two. At $x=0$
every possible momentum corresponds to a diagonal pair and
hence to $u=0$ under $\Psi$. Thus a common base point $(x,t)$
of two match sets in §4 would give the **same** $u$ in (5)
for both, impossible for disjoint $K_1,K_2$.

## 6. Strict comparison

If the two ordered levels were equal to $c\in(0,A)$, take
the attained class of §3 for $g_1$ and push it to $g_2$ by
padding. Apply $\mathcal R$ to both slots. This preserves the
level groups and maps since it is a translation-linear
equivalence. Both classes have nonzero images in degree zero
of their respective cofibers in §4 by the nonlifting assertion
of §3 and exactness of filtered colimits. One image maps to the
other by naturality. This contradicts the disjointness proved
in §5 and the vanishing in §4, proving (2).

The proof uses the actual time coordinate of the round strip.
Projecting both sheets to the spatial base alone would not
separate their different momenta there. Strict decrease does
not assert a positive derivative almost everywhere or a square
on the curve.
