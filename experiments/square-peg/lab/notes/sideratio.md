# The global action lies between two tests on circles

Status: Proof draft

## 1. A sharper bound and a diameter limit

Let $\Gamma$ be a null-trace Jordan curve of diameter $D$, enclosed
area $A$ and minimum hull width $m$. Write $B$ for the lifetime
of [L298](chordtime.md), now independent of the smooth chart
approximation by [L308](sidecharts.md). For $k>0$ consider the
test of [L307](sideextension.md) with the time shear given by
$k\psi(u)=k|u|^2/2$ in place of $\psi$. Denote its limiting
extension level by $\lambda(k)$. Thus $\lambda(1)$ is exactly
the same directed square action as in L307–308.

For every $k>0$,
$$
 \boxed{\displaystyle
 \max_{0\le s\le D}\min\{B(s),ks^2/2\}
       \le \lambda(k)\le
 \min_{0\le s\le D}\{B(s)+ks^2/2\}.}                            \tag{1}
$$
In particular
$$
 \boxed{\displaystyle
  \frac{(\sqrt{m^2+2kA}-m)^2}{2k}\le\lambda(k)<A .}              \tag{2}
$$
The function is nondecreasing and $D^2/2$-Lipschitz, and
$$
     \lim_{k\downarrow0}\lambda(k)/k=D^2/2,\qquad
     \lim_{k\to\infty}\lambda(k)=A .                            \tag{3}
$$
Every smooth or polygonal approximation sequence as in L308
carries, on all sufficiently late curves, positively labeled
rectangles $P,Q,R,S$ with $|QR|=k|PQ|$ and
$$
                   A_j-\delta_j(P,Q)-\delta_j(R,S)
                              \longrightarrow\lambda(k).       \tag{4}
$$
The forward integrals are real as in L307.

The main point is the lower bound in (1). Padding a witness
back to constant translation recovers the **global structural
map**. Its vanishing on a circle already has to be paid for if
the original witness there makes a negative shift.

## 2. There is only one nonzero map after padding

Normalize $A=\pi$ and start with any smooth chart object $E$.
For $0\le c<A$,
$$
                       \operatorname{Hom}^0(E,T_cE)=\mathbf k.   \tag{5}
$$
Indeed the chart is a translation-linear equivalence, so use
the round strip $E_0$ of L298 §2. Both strip sheaves are in
degree zero. Restriction of a morphism to the common nonzero
stalk locus is injective on morphisms, since a morphism of
ordinary sheaves is determined by its stalk maps. On this locus
both restrict to the constant sheaf. The intersection
$$
                   g(|u|)+c\le t<A-g(|u|)
$$
is nonempty and connected, by contracting $u$ to zero at
fixed $t$. The structural map is nonzero at $u=0$, proving (5).
On the smooth model it is still nonzero there by L300 §2.

Write $G_k E=T_{-k\psi(u)}E$. Suppose a witness
$M:E\to T_cG_kE$ exists at $c<A$. Pad it by $k\psi$ as
in L307 §2. The result is nonzero at zero, hence equals
$\tau_{0,c}(E)$ everywhere by (5). On a circle of radius
$s$ with $d=ks^2/2-c>0$, put $U=W_s$. There the witness
is $M_s:U\to T_{-d}U$. Write $N$ for its composite with
the structural map back to $U$. By the global identity,
$$
                       \tau_{0,c}(U)N=\tau_{0,c}(U).
$$
But $N$ is nilpotent by the argument in L307 §3. Explicitly
$N^n$ factors through the translation map from $T_{-nd}U$
to $U$ by naturality, and this vanishes for $nd\ge A$.
Iterating gives $\tau_{0,c}(U)=0$. Thus for every radius one
must have $c\ge ks^2/2$ or $c\ge b(W_s)$. This proves the
lower bound on each smooth model, even when the witness set
is empty by the convention that the threshold is then $A$.

## 3. Passing to limits and changing the ratio

The comparison in L307 §2 works for every $G_k$, since each
commutes with constant translation and the projector. In fact
the bound by interleaving distance is independent of $k$.
This gives a common limit on all smooth approximations by L308.
The upper bound of (1) follows by exactly the same disk extension
as L307 with the new time shift. For both inequalities fix $s$
and pass to the limit, using the lifetimes extended by zero past
the diameters. L303 gives the strict upper bound in (2) for
each fixed $k$ by taking $s$ sufficiently small.

On a smooth model, decreasing $k$ pads the target by a nonnegative
function without changing the central restriction. Conversely
when increasing $k$ by $h>0$, add $hD_j^2/2$ to the level, where
$D_j$ is the model diameter. This suffices since the spatial
support is in $|u|\le D_j$ by L298. Formally use the nonnegative
part of $h(D_j^2/2-\psi)$ for padding. On the closed spatial
support it gives exactly the desired target, and both targets are
extensions from that closed disk. At zero this just increases the
structural shift, and if the new level reaches $A$ the bound is
automatic. This proves the stated monotonicity and Lipschitz
bounds on taking limits.

Now $B(0)=A$, $B(D)=0$, and $B(s)>0$ for $0<s<D$.
For fixed $s$ in the interior, the lower bound of (1) is at
least $ks^2/2$ for sufficiently small $k$. Use $s=D$ in
the upper bound and let the fixed interior length approach
$D$ for the first limit of (3). For fixed small $s>0$ the
lower bound is at least $B(s)$ for all large $k$. Let $s$
decrease to zero for the other limit.

On each late smooth model the threshold is interior by (1)
and strictness at the top. Apply L307 §4 with $k\psi$. Now
the matched momenta satisfy $p_i=p_o+ku$, giving $S=P+iku$
and $R=Q+iku$. The determinant difference is $-k|u|^2$,
again canceling the time shear. This gives (4). The fixed
polygon smoothing argument of L308 §5 is unchanged since at
fixed $k>0$ collapse of one side implies collapse of all four
vertices. Rescaling as in L307 removes normalization.

## 4. The explicit inequality

For a direction $e$ with width $w$ in the $ie$ direction we
have on each smooth model
$$
                              B_j(s)\ge A-sw .                  \tag{6}
$$
Here $w$ is measured on that model. Indeed restrict first to
a single displacement $se$. Compare the line object there to
$J$ at zero along the segment of displacements. Center the
normalized line momentum interval as in L307 §3. By D Proposition
3.9 one gets a round trip on $J$ of cost at most $sw$ plus
arbitrarily small padding. A common time translation at the
other endpoint has no effect on its lifetime. Inserting a
vanishing translation between the two legs bounds the loss
by this cost. The angular lifetime dominates the point lifetime
since restriction preserves the translation maps. This proves
(6) without converting weak comparisons to strong ones.

Take the direction giving $m$ on the limiting curve, so $w\to m$.
Thus $B(s)\ge A-sm$. The positive root of $A-sm=ks^2/2$ is
less than $D$, since $A\le mD$ by a containing box. Substitution
in (1) gives (2).

At $k=1$ this improves the lower bound in L307 except when
$A=4m^2$. Indeed for $A\le4m^2$ the crossing occurs at
$s\ge A/(2m)$, and for $A\ge4m^2$ it occurs at
$s\ge\sqrt A$. In both cases equality requires $A=4m^2$.
For testing a nonnegative proposed action $c$ at $k=1$, the
sharper lower bound is equivalent to
$$
                  c\ge A\quad\text{or}\quad
                     (A-c)^2\le 2m^2 c .                        \tag{7}
$$
Use $c<A$ separately for the strict upper endpoint. The two
limits of (3) concern values of the function. They do not
give a positive derivative at $k=1$ or prevent collapse in
(4).
