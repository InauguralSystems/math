# Crowded circles near every small scale

Status: Proof draft

## 1. A square criterion with gaps between the tested annuli

Suppose a Jordan curve $\Gamma$ is locally a continuous graph in
some frame except at a finite set of tips. At each such $p$ assume
that, on every fixed annulus after dilation about $p$, the curve
approaches a line through the center. More precisely for each scale
$r$ choose a line $\ell_r$ through $0$ such that for every fixed
$0<b<B<\infty$,
$$
 \sup_{z\in\Gamma,\ b\le |z-p|/r\le B}
     \operatorname{dist}((z-p)/r,\ell_r)\ \longrightarrow\ 0.    \tag{1}
$$
In particular an ordinary tangent line suffices. No lower bound
on coverage of the line is needed. The two arms can approach the
same half-line.

For each tip put $m(s)=\#\{z\in\Gamma:|z-p|=s\}$, allowing infinity.
Use a local clock at $p$ and put
$$
 D(t)=\max\left(t,\sup_{z\in\Gamma,\ |z-p|\le t}
          \ \max_{x\in\Gamma[p,z]} |x-p|\right)
$$
for small $t$, using the arc between the two clocks in this local
interval. By continuity of the inverse, $D(t)\to0$.

**Criterion.** It suffices for a positive square that at **each**
tip there exist a fixed $\delta>0$, scales $s_j\downarrow0$, and
a finite bound on the visits $m(s)$ for $s_j\le s\le(1+\delta)s_j$
uniform in $j$. No bounds are required in the intervening annuli.
In fact the bound can grow, provided
$$
 D(2(1+\delta)s_j)^2
            \sup_{s_j\le s\le(1+\delta)s_j}m(s)\longrightarrow0.  \tag{2}
$$
The scales, widths and bounds may differ between tips. In particular
if $D(t)=O(t)$ it is enough to have $o(s_j^{-2})$ visits on the
chosen annuli.

We will show that under square exclusion there is a tip such that
for **every sufficiently small** $r$ some radius $\rho=\rho(r)$ has
$$
       \rho/r\longrightarrow1,\qquad
       m(\rho)\,D(2r)^2\ \ge\ \frac{\tau}{16\pi},              \tag{3}
$$
with $\tau>0$ from [L217](tipcircle.md). This rules out (2) by
choosing $r=(1+\delta/2)s_j$. The hypothesis here differs from
[L37](fibres.md), which uses visit bounds throughout a neighborhood
and allows arbitrary arm directions.

## 2. A finite set of radial ratios

We give the argument also for a pair of rays or logarithmic spirals.
Identify the plane with $\mathbb C$. For fixed real $\omega,\Delta$
take
$$
 M=\{0\}\cup\{e^{i\theta}P(s):s>0,\ \theta\in\{0,\Delta\}\},
 \qquad P(s)=s\exp(i\omega\log s).
$$
Replace $\ell_r$ in (1) by a rotation of $M$, again allowed to depend
on $r$. At each tip its own pair of parameters is allowed. Exclude
the following coincidences, with angles read modulo $2\pi$.
$$
 \pi/2\notin\{0,\Delta,-\Delta\},\qquad
 \pm\pi/4-\omega\log\sqrt2\notin\{0,\Delta,-\Delta\}.            \tag{4}
$$
In the second condition require both signs. A line has
$\omega=0,\Delta=\pi$ and satisfies (4).

Let $\mathcal R$ consist of $1$ and the ratios
$|X|/|Q|,|Y|/|Q|,|Z|/|Q|$ for triples on $M$ with
$Z-Y=i(Y-X)$ and $Q=X+Z-Y\ne0$. Constant triples are allowed.
Then $\mathcal R$ is a finite subset of $(0,\infty)$. In the line
case it is just $\{1\}$.

First, in a nonzero configuration no vertex can be zero. If $Y=0$
then $X,Z$ have equal radius and differ by a quarter turn. The
same is true when $Q=0$. If $X=0$ then $Z=(1+i)Y$. If $Z=0$ then
$X=(1-i)Y$. Each alternative contradicts (4). Since $M$ is closed
and invariant under multiplication by $P(t)$, normalize by the
largest radius among the four corners using that similarity.
Compactness now bounds every radius below by a positive constant
in this normalization.

For $\omega=0$, fix the ray of each old corner and solve the
homogeneous two real equations on three radii. Two of the three
directions coincide, while the corresponding complex coefficients
$i,-(1+i),1$ are pairwise real-linearly independent. Thus for
each assignment there is at most one solution up to positive
scale among strictly positive radii.

For $\omega\ne0$ normalize $|Y|=1$ by the similarity. For each
choice of the three arms, $Z=e^{i\theta}P(s)$ varies over a fixed
compact positive range of $s$, and $X=(1-i)Y+iZ$. This never
vanishes even for arbitrary $s>0$ by (4). Membership of $X$ in
its assigned arm is the vanishing of the real analytic function
$$
  \left|X/|X|-\exp(i(\theta_X+\omega\log |X|))\right|^2 .
$$
It is not identically zero. As $s\downarrow0$, $X\to(1-i)Y$,
excluded from $M$ by (4). Thus there are finitely many roots in
the compact range. This proves the assertion about $\mathcal R$.

## 3. Forcing many visits

Under the assumptions of §2 suppose there is no square. Take the
tip selected by L217, with $p$ now the coordinate origin. Set
$c=\min\mathcal R/2$, $C=2\max\mathcal R$ using the ratios for
this tip. We claim that for **every sufficiently small** $r$ there
is $\rho\in[cr,Cr]$ with
$$
 \operatorname{dist}(\rho/r,\mathcal R)\to0,\qquad
             m(\rho)D(Cr)^2\ \ge\ \frac{\tau}{16\pi}.            \tag{5}
$$
This gives (3) on a line.

Take a gap on the circle of radius $r$ joining different arms
and let $a$ be its initial end as in L217. Choose a hit $Q$ in
that gap using (2) of L217. Its three old corners tend to the
tip by square exclusion and compactness. The four radii are
comparable and all ratios of old radii to $r$ have distance tending
to zero from $\mathcal R$. Indeed, divide by the greatest radius
among the four and undo the model rotation at **that** scale. On
a subsequence the limits of all old vertices belong to $M$, using
(1) for nonzero limits and $0\in M$ for zero limits. At least one
vertex has limiting norm one. Section 2 excludes any zero limit
and gives the ratio assertion. This argument also covers triples
collapsing at a nonzero point in normalized coordinates.

The old vertices are therefore in the punctured graph arms, and
their primitive fibers are singletons. By (2) of L217,
$$
          d_A(f(X)+f(Z)-f(Y)-f(a))\ >\ 3\tau/4
$$
eventually. At least one $U\in\{X,Y,Z\}$ satisfies
$d_A(f(U)-f(a))>\tau/4$ by the circle triangle inequality.

Join $a$ to $U$ by a simple reference path $\beta$ using one arc
of each endpoint circle and part of a spiral of the same rate
$\omega$ between the two radii. Use a phase different from both
arms in the rotated model at scale $r$. Choose the spiral in normalized
coordinates and dilate it back by $r$. On the compact normalized
annulus $[c,C]$ this spiral has positive distance from the model
independent of the rotation. Thus by (1) its connecting portion
misses $\Gamma$ for all sufficiently small $r$. For equal radii
just use a single arc of their circle. In either case
$$
           \left|\int_\beta\lambda\right|
              \le (2\pi+|\omega|/4)C^2r^2 ,
$$
since the spiral contributes $(\omega/2)s\,ds$ in radial coordinate
$s$. All intersections with the directed local boundary arc from
$a$ to $U$ occur on the endpoint circles.

If either circle has infinitely many visits take its radius for
$\rho$. Otherwise split the boundary arc at all intersections with
$\beta$, in boundary order. Close each intervening piece by the
subpath of $\beta$ between its ends in reverse. Each closed loop
is simple because that open boundary piece misses all of $\beta$.
The signed areas sum to the primitive increment on the arc minus
the integral on $\beta$, by winding additivity. In detail, the
closing subpaths telescope as oriented paths on the one simple
reference arc, regardless of their order there. The original
boundary increment is computed by the chord formula of L216.
There are at most $m(r)+m(|U|)$ pieces, and all their Jordan
disks lie in the closed disk of radius $D(Cr)$ by convexity.
Consequently
$$
 \frac{\tau}{4}<d_A(f(U)-f(a))
 \le\left|\int_\beta\lambda\right|
       +\pi D(Cr)^2\big(m(r)+m(|U|)\big).
$$
Take $r$ small enough for the integral bound to be below $\tau/8$
and choose the more visited of the two radii. This proves (5).

## 4. How sparse can the heavily visited radii be?

Here is a consequence for the rotated models of §2. Use
$c,C,\mathcal R$ as in §3. Suppose at each tip there is a sequence
$r_j\downarrow0$ and numbers $k_j$ with $k_j D(2Cr_j)^2\to0$.
Suppose the sets
$$
       \{s\in[c,2C]:m(r_js)>k_j\}
$$
are eventually in every neighborhood of some fixed closed nowhere
dense set $K\subset[c,2C]$. Then there is a square. In particular the
exceptional normalized radii could be confined to shrinking windows
about finitely many fixed numbers. There is no bound on the visits
in the windows themselves.

Indeed otherwise at the tip selected in §3 apply (5) with
$r=t r_j$ for any fixed $1\le t\le2$. The radius it gives has
$m(\rho)>k_j$ eventually, by monotonicity of $D$. Every accumulation
point of $\rho/r_j$ lies in both $K$ and $t\mathcal R$. Thus
$$
                   [1,2]\subset\bigcup_{b\in\mathcal R} b^{-1}K ,
$$
impossible for a finite union of closed nowhere dense sets.

The noncoincidences in (4) exclude configurations with a corner
at the model origin. We have no comparable-radii estimate here if
such configurations occur. Even in the line case there is no
argument that a general pair of arms must admit the annuli of §1.
This is a sufficient condition, conditional like L217 on the
preceding proof drafts.

[Count circle intersections on a polygon](../TIPVISITS.md)
